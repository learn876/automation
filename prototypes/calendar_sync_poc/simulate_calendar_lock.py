"""
Sri Dazzling Detailers (Karmanghat, Hyderabad)
Calendar Synchronization & Atomic Mutex Bay Locker Simulation
---------------------------------------------------------------
Proof-of-Concept Prototype for Milestone 3 (Requirement R3).

Features Demonstrated:
1. Dynamic 16-slot generation for dates in a 7-14 day rolling window (09:00 AM – 05:00 PM).
2. 45-minute intra-day lead time buffer filtering for same-day bookings.
3. Mock Google Calendar storage modeling CalendarApp.getDefaultCalendar().
4. Atomic concurrency locking simulating Google Apps Script LockService.getScriptLock()
   with intra-lock collision verification.
5. High-concurrency stress test: 10 simultaneous threads attempting to book the
   exact same slot at the exact same millisecond (proves zero double bookings).
6. Multi-slot concurrent booking: Simultaneous non-conflicting reservations succeed.
7. Verification CLI and self-tests.
"""

import sys
import time
import json
import threading
from datetime import datetime, date, timedelta, time as dtime
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple, Any


# ==============================================================================
# 1. CONSTANTS & DOMAIN CONFIGURATION
# ==============================================================================

STUDIO_NAME = "Sri Dazzling Detailers"
STUDIO_LOCATION = "Beside Orange Estella & Madhavaram Serenity, Karmanghat, Hyderabad - 500079"
OPERATING_START_HOUR = 9   # 09:00 AM
OPERATING_END_HOUR = 17   # 05:00 PM (8 hours = 480 mins = 16 30-min slots)
SLOT_DURATION_MINUTES = 30
SAME_DAY_LEAD_TIME_MINUTES = 45
MAX_ROLLING_DAYS = 14
MUTEX_TIMEOUT_SECONDS = 10.0


# ==============================================================================
# 2. CALENDAR EVENT & STORAGE MODEL (MOCK GOOGLE CALENDAR)
# ==============================================================================

@dataclass
class CalendarEvent:
    id: str
    title: str
    start_time: datetime
    end_time: datetime
    description: str = ""
    location: str = STUDIO_LOCATION
    created_at: datetime = field(default_factory=datetime.now)

    def overlaps_with(self, start: datetime, end: datetime) -> bool:
        """
        Standard half-open interval overlap check:
        [start, end) intersects [self.start_time, self.end_time)
        iff start < self.end_time AND end > self.start_time
        """
        return start < self.end_time and end > self.start_time


class MockGoogleCalendar:
    """
    Simulates Google Calendar (CalendarApp.getDefaultCalendar()).
    Maintains persistent event state across queries.
    """
    def __init__(self):
        self._events: List[CalendarEvent] = []
        self._counter = 1
        self._internal_lock = threading.Lock()

    def get_events(self, start_time: datetime, end_time: datetime) -> List[CalendarEvent]:
        """
        Retrieves all events overlapping [start_time, end_time).
        """
        with self._internal_lock:
            return [
                ev for ev in self._events
                if ev.overlaps_with(start_time, end_time)
            ]

    def create_event(self, title: str, start_time: datetime, end_time: datetime,
                     description: str = "", location: str = STUDIO_LOCATION) -> CalendarEvent:
        """
        Creates an event in the calendar.
        """
        with self._internal_lock:
            event_id = f"gcal_ev_{self._counter:06d}_{int(time.time()*1000)}"
            self._counter += 1
            event = CalendarEvent(
                id=event_id,
                title=title,
                start_time=start_time,
                end_time=end_time,
                description=description,
                location=location
            )
            self._events.append(event)
            return event

    def count_events(self) -> int:
        with self._internal_lock:
            return len(self._events)

    def clear(self):
        with self._internal_lock:
            self._events.clear()
            self._counter = 1


# ==============================================================================
# 3. ATOMIC LOCK SERVICE (SIMULATING GAS LockService.getScriptLock())
# ==============================================================================

class GASScriptLock:
    """
    Emulates Google Apps Script LockService.getScriptLock().
    Provides a mutual-exclusion lock with timeout support.
    """
    def __init__(self):
        self._mutex = threading.Lock()
        self._acquired = False

    def try_lock(self, timeout_seconds: float = MUTEX_TIMEOUT_SECONDS) -> bool:
        """
        Attempts to acquire the lock within the specified timeout.
        """
        self._acquired = self._mutex.acquire(timeout=timeout_seconds)
        return self._acquired

    def release_lock(self):
        """
        Releases the lock if acquired.
        """
        if self._acquired:
            self._acquired = False
            try:
                self._mutex.release()
            except RuntimeError:
                pass

    def __enter__(self):
        if not self.try_lock(MUTEX_TIMEOUT_SECONDS):
            raise TimeoutError("Failed to acquire script lock within timeout")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.release_lock()


# ==============================================================================
# 4. BAY LOCKER ENGINE (SYNCHRONIZATION & SLOT GENERATION)
# ==============================================================================

class BayLockerEngine:
    """
    Core engine managing slot generation, calendar synchronization,
    and atomic mutex booking.
    """
    def __init__(self, calendar: Optional[MockGoogleCalendar] = None):
        self.calendar = calendar or MockGoogleCalendar()
        self.script_lock = GASScriptLock()

    @staticmethod
    def _format_time_12h(h: int, m: int) -> str:
        """Formats 24h hour and minute to 12h AM/PM string."""
        period = "AM" if h < 12 else "PM"
        display_h = h % 12
        if display_h == 0:
            display_h = 12
        return f"{display_h:02d}:{m:02d} {period}"

    def get_16_slots_for_date(self, target_date: date,
                              current_datetime: Optional[datetime] = None) -> Dict[str, Any]:
        """
        Generates 16 30-minute slots (09:00 AM – 05:00 PM) for the given date.
        Filters expired slots (45-min buffer for today) and checks calendar overlaps.
        """
        now = current_datetime or datetime.now()
        today = now.date()

        # Enforce rolling window [today, today + 14 days]
        max_date = today + timedelta(days=MAX_ROLLING_DAYS)
        if target_date < today:
            return {
                "status": "error",
                "code": "DATE_IN_PAST",
                "message": f"Requested date {target_date.isoformat()} is in the past."
            }
        if target_date > max_date:
            return {
                "status": "error",
                "code": "OUT_OF_WINDOW",
                "message": f"Requested date {target_date.isoformat()} exceeds the {MAX_ROLLING_DAYS}-day rolling window."
            }

        # Query calendar for entire day window (08:30 to 17:30 to cover edge buffers)
        day_query_start = datetime.combine(target_date, dtime(8, 30))
        day_query_end = datetime.combine(target_date, dtime(17, 30))
        existing_events = self.calendar.get_events(day_query_start, day_query_end)

        is_today = (target_date == today)
        lead_time_threshold = now + timedelta(minutes=SAME_DAY_LEAD_TIME_MINUTES)

        slots = []
        slot_index = 1

        for h in range(OPERATING_START_HOUR, OPERATING_END_HOUR):
            for m in (0, 30):
                slot_start = datetime.combine(target_date, dtime(h, m))
                end_h = h + 1 if m == 30 else h
                end_m = 0 if m == 30 else 30
                slot_end = datetime.combine(target_date, dtime(end_h, end_m))

                slot_id = f"slot_{slot_index:02d}_{h:02d}{m:02d}"
                label = f"{self._format_time_12h(h, m)} – {self._format_time_12h(end_h, end_m)}"

                # Check 1: Has slot passed or within 45-min lead time (for today)?
                is_expired = is_today and (slot_start < lead_time_threshold)

                # Check 2: Calendar collision
                is_booked = is_expired or any(
                    ev.overlaps_with(slot_start, slot_end)
                    for ev in existing_events
                )

                # Determine time block partition (for Interactive List fallback)
                if h < 12:
                    block = "morning"    # 6 slots (09:00 - 12:00)
                elif h < 14:
                    block = "midday"     # 4 slots (12:00 - 14:00)
                else:
                    block = "afternoon"  # 6 slots (14:00 - 17:00)

                slots.append({
                    "id": slot_id,
                    "slotIndex": slot_index,
                    "label": label,
                    "booked": is_booked,
                    "expired": is_expired,
                    "block": block,
                    "startTime": slot_start.isoformat(),
                    "endTime": slot_end.isoformat(),
                    "title": f"{label} · {'🔴 RESERVED' if is_booked else '🟢 AVAILABLE'}",
                    "description": "Studio Bay Locked" if is_booked else "Inspection Bay Free · Ready to Lock"
                })

                slot_index += 1

        available_count = sum(1 for s in slots if not s["booked"])
        reserved_count = sum(1 for s in slots if s["booked"])

        return {
            "status": "success",
            "date": target_date.isoformat(),
            "slots": slots,
            "total_slots": len(slots),
            "available_count": available_count,
            "reserved_count": reserved_count,
            "status_text": f"⚡ {available_count} Bays Available · {reserved_count} Reserved (09:00 AM – 05:00 PM)"
        }

    def confirm_slot_booking(self, booking_data: Dict[str, Any],
                             simulate_latency_ms: int = 10) -> Dict[str, Any]:
        """
        Executes atomic slot reservation protected by GASScriptLock mutex.
        Performs intra-lock collision check before creating Google Calendar event.
        """
        has_lock = False
        try:
            # 1. Acquire mutex lock with timeout guard
            has_lock = self.script_lock.try_lock(MUTEX_TIMEOUT_SECONDS)
            if not has_lock:
                return {
                    "status": "busy",
                    "code": "MUTEX_TIMEOUT",
                    "message": "High booking volume at Sri Dazzling Detailers. Please retry in 5 seconds."
                }

            # Optional latency injection to simulate real I/O inside critical section
            if simulate_latency_ms > 0:
                time.sleep(simulate_latency_ms / 1000.0)

            # 2. Parse timestamps
            start_time = datetime.fromisoformat(booking_data["startTime"])
            end_time = datetime.fromisoformat(booking_data["endTime"])

            # 3. Intra-Lock Collision Verification (Atomic Double-Booking Guard)
            # Must re-check calendar events inside the lock!
            overlapping_events = self.calendar.get_events(start_time, end_time)
            if len(overlapping_events) > 0:
                return {
                    "status": "conflict",
                    "code": "SLOT_ALREADY_RESERVED",
                    "message": "⚠️ This bay inspection slot was just locked by another customer. Please select another available time."
                }

            # 4. Generate Studio Passcode (e.g. SD-BAY-0900)
            slot_label = booking_data.get("slotLabel", "")
            digits = "".join(ch for ch in slot_label if ch.isdigit())[:4]
            pass_code = f"SD-BAY-{digits or start_time.strftime('%H%M')}"

            # 5. Build Calendar Event Metadata
            phone = booking_data.get("phone", "WhatsApp Verified Client")
            vehicle = booking_data.get("vehicle", "Vehicle")
            service = booking_data.get("service", "Detailing & PPF")
            tier = booking_data.get("tier", "Certified Studio Treatment")
            upsell = booking_data.get("upsell", "None")

            title = f"🚗 {vehicle} - {service} ({phone})"
            desc = (
                f"STUDIO RESERVATION PASS\n\n"
                f"• Studio Passcode: {pass_code}\n"
                f"• Primary Service: {service} ({tier})\n"
                f"• Add-on Treatment: {upsell}\n"
                f"• Vehicle: {vehicle}\n"
                f"• Contact: {phone}\n"
                f"• Bay Slot: {slot_label}\n\n"
                f"Studio: {STUDIO_NAME} (Independent Detailing Studio)\n"
                f"Location: {STUDIO_LOCATION}\n"
                f"Hotlines: +91 90305 63413 / +91 96666 65968"
            )

            # 6. Commit Event to Google Calendar
            event = self.calendar.create_event(
                title=title,
                start_time=start_time,
                end_time=end_time,
                description=desc,
                location=STUDIO_LOCATION
            )

            formatted_date = start_time.strftime("%a, %b %d, %Y")

            return {
                "status": "success",
                "eventId": event.id,
                "passCode": pass_code,
                "slotLabel": slot_label,
                "dateFormatted": formatted_date,
                "startTime": start_time.isoformat(),
                "endTime": end_time.isoformat()
            }

        except Exception as ex:
            return {
                "status": "error",
                "code": "EXECUTION_EXCEPTION",
                "message": str(ex)
            }
        finally:
            if has_lock:
                self.script_lock.release_lock()


# ==============================================================================
# 5. TEST SUITE & CONCURRENCY VERIFICATION
# ==============================================================================

def run_tests() -> bool:
    """
    Runs comprehensive unit tests and high-concurrency simulation scenarios.
    Returns True if all tests pass, False otherwise.
    """
    print("=" * 78)
    print("SRI DAZZLING DETAILERS — CALENDAR SYNC & ATOMIC CONCURRENCY TEST SUITE")
    print("=" * 78)

    all_passed = True
    cal = MockGoogleCalendar()
    engine = BayLockerEngine(calendar=cal)

    # --------------------------------------------------------------------------
    # TEST 1: Exactly 16 Daily Slots Generated (09:00 AM – 05:00 PM, 30 min each)
    # --------------------------------------------------------------------------
    print("\n[TEST 1] Verifying 16 Daily 30-Minute Slots Generation...")
    tomorrow = date.today() + timedelta(days=1)
    res = engine.get_16_slots_for_date(tomorrow)

    assert res["status"] == "success", f"Expected success, got {res}"
    assert res["total_slots"] == 16, f"Expected 16 slots, got {res['total_slots']}"
    slots = res["slots"]
    assert len(slots) == 16, f"Expected 16 slot items, got {len(slots)}"

    # Check slot IDs and duration
    expected_blocks = {"morning": 6, "midday": 4, "afternoon": 6}
    actual_blocks = {"morning": 0, "midday": 0, "afternoon": 0}

    for idx, s in enumerate(slots, start=1):
        assert s["slotIndex"] == idx, f"Slot index mismatch at {idx}"
        actual_blocks[s["block"]] += 1
        st = datetime.fromisoformat(s["startTime"])
        et = datetime.fromisoformat(s["endTime"])
        diff_mins = (et - st).total_seconds() / 60
        assert diff_mins == 30, f"Expected 30-min slot, got {diff_mins} mins at {s['id']}"

    assert actual_blocks == expected_blocks, f"Block mismatch: {actual_blocks} vs {expected_blocks}"
    assert slots[0]["id"] == "slot_01_0900", f"First slot ID wrong: {slots[0]['id']}"
    assert slots[-1]["id"] == "slot_16_1630", f"Last slot ID wrong: {slots[-1]['id']}"
    assert res["available_count"] == 16, f"Expected 16 available slots initially, got {res['available_count']}"
    print("  -> PASSED: Exactly 16 slots generated, 30m each, partitioned: Morning(6), Midday(4), Afternoon(6).")

    # --------------------------------------------------------------------------
    # TEST 2: Intra-Day 45-Minute Lead Time Buffer Filtering
    # --------------------------------------------------------------------------
    print("\n[TEST 2] Verifying 45-Minute Lead Time Buffer for Same-Day Bookings...")
    # Simulate current time at 10:15 AM today
    simulated_now = datetime.combine(date.today(), dtime(10, 15))
    res_today = engine.get_16_slots_for_date(date.today(), current_datetime=simulated_now)

    # Lead time threshold = 10:15 + 45 min = 11:00 AM
    # Slots starting before 11:00 AM must be expired (slots 1, 2, 3, 4: 09:00, 09:30, 10:00, 10:30)
    for s in res_today["slots"]:
        st = datetime.fromisoformat(s["startTime"])
        if st < datetime.combine(date.today(), dtime(11, 0)):
            assert s["expired"] is True, f"Slot {s['id']} should be expired at {simulated_now}"
            assert s["booked"] is True, f"Slot {s['id']} should be booked/disabled"
        else:
            assert s["expired"] is False, f"Slot {s['id']} should NOT be expired"
            assert s["booked"] is False, f"Slot {s['id']} should be open"

    assert res_today["available_count"] == 12, f"Expected 12 available slots, got {res_today['available_count']}"
    assert res_today["reserved_count"] == 4, f"Expected 4 expired/reserved slots, got {res_today['reserved_count']}"
    print(f"  -> PASSED: Slots before 11:00 AM expired; 12 slots remaining open (Lead-time buffer enforced).")

    # --------------------------------------------------------------------------
    # TEST 3: Rolling Window Boundary Validation (Past dates & > 14 days)
    # --------------------------------------------------------------------------
    print("\n[TEST 3] Verifying Rolling Window Boundary Checks [Today .. Today + 14 Days]...")
    yesterday = date.today() - timedelta(days=1)
    day_15 = date.today() + timedelta(days=15)
    day_7 = date.today() + timedelta(days=7)
    day_14 = date.today() + timedelta(days=14)

    res_past = engine.get_16_slots_for_date(yesterday)
    assert res_past["status"] == "error" and res_past["code"] == "DATE_IN_PAST"

    res_future = engine.get_16_slots_for_date(day_15)
    assert res_future["status"] == "error" and res_future["code"] == "OUT_OF_WINDOW"

    res_d7 = engine.get_16_slots_for_date(day_7)
    assert res_d7["status"] == "success"

    res_d14 = engine.get_16_slots_for_date(day_14)
    assert res_d14["status"] == "success"
    print("  -> PASSED: Past dates and > 14 day queries rejected; valid window queries accepted.")

    # --------------------------------------------------------------------------
    # TEST 4: Calendar Event Overlap Detection in Slot Availability
    # --------------------------------------------------------------------------
    print("\n[TEST 4] Verifying Real-Time Calendar Overlap Detection...")
    cal.clear()
    target_d = date.today() + timedelta(days=2)
    # Pre-populate an event on Google Calendar: 11:30 AM to 12:00 PM (slot 6)
    slot6_start = datetime.combine(target_d, dtime(11, 30))
    slot6_end = datetime.combine(target_d, dtime(12, 0))
    cal.create_event("🚗 Fortuner Audit", slot6_start, slot6_end)

    res_cal = engine.get_16_slots_for_date(target_d)
    slot6 = next(s for s in res_cal["slots"] if s["id"] == "slot_06_1130")
    assert slot6["booked"] is True, "Slot 6 must be booked"
    assert "🔴 RESERVED" in slot6["title"], "Slot 6 title must show RESERVED badge"

    slot5 = next(s for s in res_cal["slots"] if s["id"] == "slot_05_1100")
    assert slot5["booked"] is False, "Slot 5 must remain available"
    assert "🟢 AVAILABLE" in slot5["title"], "Slot 5 title must show AVAILABLE badge"
    print("  -> PASSED: Google Calendar existing events correctly render as 🔴 RESERVED.")

    # --------------------------------------------------------------------------
    # TEST 5: HIGH-CONCURRENCY RACE CONDITION TEST (10 SIMULTANEOUS THREADS)
    # 10 threads attempt to book the EXACT SAME slot at the EXACT SAME millisecond
    # Proves: EXACTLY ONE succeeds, other 9 get conflict error, ZERO double bookings!
    # --------------------------------------------------------------------------
    print("\n[TEST 5] HIGH-CONCURRENCY STRESS TEST: 10 Simultaneous Threads on 1 Slot...")
    cal.clear()
    stress_date = date.today() + timedelta(days=3)
    stress_slot_start = datetime.combine(stress_date, dtime(14, 0))  # 02:00 PM
    stress_slot_end = datetime.combine(stress_date, dtime(14, 30))    # 02:30 PM
    stress_slot_label = "02:00 PM – 02:30 PM"

    num_threads = 10
    barrier = threading.Barrier(num_threads)
    results: List[Dict[str, Any]] = []
    results_lock = threading.Lock()

    def worker_attempt_booking(client_idx: int):
        payload = {
            "phone": f"+91 90000 000{client_idx:02d}",
            "vehicle": f"Vehicle_{client_idx}",
            "service": "Paint Protection PPF",
            "tier": "5-Year TPU",
            "upsell": "Front Bumper Armor",
            "slotLabel": stress_slot_label,
            "startTime": stress_slot_start.isoformat(),
            "endTime": stress_slot_end.isoformat()
        }
        # Wait for all threads to be ready, then release simultaneously!
        barrier.wait()
        # Fire booking
        res = engine.confirm_slot_booking(payload, simulate_latency_ms=15)
        with results_lock:
            results.append((client_idx, res))

    threads = [
        threading.Thread(target=worker_attempt_booking, args=(i,))
        for i in range(num_threads)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # Analyze results
    successes = [r for idx, r in results if r.get("status") == "success"]
    conflicts = [r for idx, r in results if r.get("status") == "conflict"]
    errors = [r for idx, r in results if r.get("status") not in ("success", "conflict")]

    print(f"  Concurrent Threads Dispatched: {num_threads}")
    print(f"  Success Responses: {len(successes)}")
    print(f"  Conflict Responses (SLOT_ALREADY_RESERVED): {len(conflicts)}")
    print(f"  Other Errors: {len(errors)}")
    print(f"  Total Events in Google Calendar: {cal.count_events()}")

    assert len(successes) == 1, f"CRITICAL CONCURRENCY FAILURE: Expected 1 success, got {len(successes)}"
    assert len(conflicts) == 9, f"CRITICAL CONCURRENCY FAILURE: Expected 9 conflicts, got {len(conflicts)}"
    assert len(errors) == 0, f"Unexpected errors: {errors}"
    assert cal.count_events() == 1, f"CRITICAL DOUBLE-BOOKING: Expected 1 event, got {cal.count_events()}"

    winner_passcode = successes[0]["passCode"]
    print(f"  -> PASSED: EXACTLY ONE thread acquired mutex ({winner_passcode}).")
    print(f"  -> PROVEN: All 9 other competing threads received 'SLOT_ALREADY_RESERVED'.")
    print(f"  -> ZERO DOUBLE BOOKINGS ON GOOGLE CALENDAR.")

    # --------------------------------------------------------------------------
    # TEST 6: MULTI-SLOT CONCURRENT BOOKINGS (8 Threads booking 8 Distinct Slots)
    # Proves: Non-conflicting simultaneous reservations all succeed.
    # --------------------------------------------------------------------------
    print("\n[TEST 6] Concurrent Non-Conflicting Bookings (8 Threads on 8 Distinct Slots)...")
    cal.clear()
    multi_date = date.today() + timedelta(days=4)
    multi_slots = engine.get_16_slots_for_date(multi_date)["slots"][:8]
    num_multi = len(multi_slots)
    barrier_multi = threading.Barrier(num_multi)
    multi_results: List[Dict[str, Any]] = []
    multi_lock = threading.Lock()

    def worker_multi(slot_info: Dict[str, Any], idx: int):
        payload = {
            "phone": f"+91 91111 111{idx:02d}",
            "vehicle": f"Car_{idx}",
            "service": "Ceramic Coating",
            "tier": "Standard",
            "upsell": "Glass Coating",
            "slotLabel": slot_info["label"],
            "startTime": slot_info["startTime"],
            "endTime": slot_info["endTime"]
        }
        barrier_multi.wait()
        res = engine.confirm_slot_booking(payload, simulate_latency_ms=10)
        with multi_lock:
            multi_results.append(res)

    threads_multi = [
        threading.Thread(target=worker_multi, args=(multi_slots[i], i))
        for i in range(num_multi)
    ]
    for t in threads_multi:
        t.start()
    for t in threads_multi:
        t.join()

    multi_successes = [r for r in multi_results if r.get("status") == "success"]
    assert len(multi_successes) == 8, f"Expected 8 successes, got {len(multi_successes)}"
    assert cal.count_events() == 8, f"Expected 8 calendar events, got {cal.count_events()}"
    print(f"  -> PASSED: All 8 concurrent distinct slot reservations succeeded without collision.")

    # --------------------------------------------------------------------------
    # TEST 7: Sequential Booking and Immediate Re-query Slot Invalidation
    # --------------------------------------------------------------------------
    print("\n[TEST 7] Verifying Immediate Slot Invalidation After Booking...")
    cal.clear()
    seq_date = date.today() + timedelta(days=5)
    seq_slots_initial = engine.get_16_slots_for_date(seq_date)["slots"]
    target_slot = seq_slots_initial[2]  # slot 3 (10:00 - 10:30)

    # Book slot 3
    book_res = engine.confirm_slot_booking({
        "phone": "+91 99999 88888",
        "vehicle": "Creta",
        "service": "Foam Wash",
        "tier": "Pro",
        "slotLabel": target_slot["label"],
        "startTime": target_slot["startTime"],
        "endTime": target_slot["endTime"]
    })
    assert book_res["status"] == "success"

    # Re-query
    seq_slots_after = engine.get_16_slots_for_date(seq_date)["slots"]
    re_queried_slot3 = next(s for s in seq_slots_after if s["id"] == target_slot["id"])
    assert re_queried_slot3["booked"] is True, "Booked slot must now be marked booked"
    assert "🔴 RESERVED" in re_queried_slot3["title"]

    # Attempt to book again
    second_attempt = engine.confirm_slot_booking({
        "phone": "+91 77777 66666",
        "vehicle": "Seltos",
        "service": "Foam Wash",
        "tier": "Pro",
        "slotLabel": target_slot["label"],
        "startTime": target_slot["startTime"],
        "endTime": target_slot["endTime"]
    })
    assert second_attempt["status"] == "conflict"
    assert second_attempt["code"] == "SLOT_ALREADY_RESERVED"
    print("  -> PASSED: Re-query immediately reflects 🔴 RESERVED; subsequent bookings blocked.")

    print("\n" + "=" * 78)
    print("ALL TESTS PASSED SUCCESSFULLY (Exit Code 0). ZERO DOUBLE BOOKINGS VERIFIED.")
    print("=" * 78)
    return True


# ==============================================================================
# 6. CLI INTERACTIVE DEMO & ENTRYPOINT
# ==============================================================================

def main():
    """CLI execution entrypoint."""
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        print("Running Sri Dazzling Detailers Calendar Bay Locker Interactive Demo:")
        engine = BayLockerEngine()
        demo_date = date.today() + timedelta(days=1)
        print(f"\nGenerating 16 Slots for Tomorrow ({demo_date.isoformat()}):")
        result = engine.get_16_slots_for_date(demo_date)
        print(f"Status: {result['status_text']}")
        print("\nSlots generated:")
        for s in result["slots"]:
            print(f"  [{s['id']}] {s['label']:22s} | Block: {s['block']:9s} | {s['title']}")
        return

    success = run_tests()
    if not success:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
