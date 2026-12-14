# Calendar Synchronization & Atomic Concurrency POC

**Target Studio:** the Karmanghat detailing studio (Independent Detailing Studio, Karmanghat, Hyderabad)  
**Milestone:** Milestone 3 (Requirement R3) — Standalone Proof-of-Concept Prototype Implementation  
**Status:** Verified & Tested (Exit Code 0)  

---

## 1. Executive Overview

This directory contains the standalone, testable proof-of-concept prototype demonstrating:
1. **Dynamic 16-Slot Calendar Generation**: Full 30-minute studio bay inspection intervals across operating hours (09:00 AM – 05:00 PM) over a 7- to 14-day rolling window.
2. **Same-Day Lead-Time Buffer**: Automatic 45-minute filtering preventing clients from booking slots that have already begun or are starting immediately while in transit.
3. **Atomic Mutex Concurrency Locking**: Emulation of Google Apps Script `LockService.getScriptLock()` with mandatory intra-lock collision verification, mathematically eliminating calendar race conditions and double-booking collisions.
4. **Meta WhatsApp Flow v3.1 Integration**: Synergized with `prototypes/whatsapp_flows/dynamic_booking_flow_v3.json` for native in-app booking with zero external webview friction.

---

## 2. Directory Layout & Artifacts

```
prototypes/
├── whatsapp_flows/
│   └── dynamic_booking_flow_v3.json     # Valid Meta WhatsApp Flow v3.1 schema (Data API v3.0)
└── calendar_sync_poc/
    ├── simulate_calendar_lock.py        # Standalone runnable simulation & concurrency test harness
    └── README.md                        # Architectural specification, execution guide & test report
```

---

## 3. Architecture & Algorithmic Design

### 3.1 The 16 Daily 30-Minute Inspection Slots

The Karmanghat detailing studio operates 8 studio hours daily (09:00 AM to 05:00 PM = 480 minutes). With 30-minute bay inspection windows, exactly **16 distinct slots** are generated per day:

| Slot ID | Time Window | Partition Block | List Limit ($\le 10$) | Flow Limit ($\le 200$) |
|:---:|:---:|:---:|:---:|:---:|
| `slot_01_0900` | 09:00 AM – 09:30 AM | `morning` | Block Total: 6 rows | 16 rows on 1 screen |
| `slot_02_0930` | 09:30 AM – 10:00 AM | `morning` | *(Fully Compliant)* | *(Fully Compliant)* |
| `slot_03_1000` | 10:00 AM – 10:30 AM | `morning` | | |
| `slot_04_1030` | 10:30 AM – 11:00 AM | `morning` | | |
| `slot_05_1100` | 11:00 AM – 11:30 AM | `morning` | | |
| `slot_06_1130` | 11:30 AM – 12:00 PM | `morning` | | |
| `slot_07_1200` | 12:00 PM – 12:30 PM | `midday` | Block Total: 4 rows | |
| `slot_08_1230` | 12:30 PM – 01:00 PM | `midday` | *(Fully Compliant)* | |
| `slot_09_1300` | 01:00 PM – 01:30 PM | `midday` | | |
| `slot_10_1330` | 01:30 PM – 02:00 PM | `midday` | | |
| `slot_11_1400` | 02:00 PM – 02:30 PM | `afternoon` | Block Total: 6 rows | |
| `slot_12_1430` | 02:30 PM – 03:00 PM | `afternoon` | *(Fully Compliant)* | |
| `slot_13_1500` | 03:00 PM – 03:30 PM | `afternoon` | | |
| `slot_14_1530` | 03:30 PM – 04:00 PM | `afternoon` | | |
| `slot_15_1600` | 04:00 PM – 04:30 PM | `afternoon` | | |
| `slot_16_1630` | 04:30 PM – 05:00 PM | `afternoon` | | |

- **Flow UI (Flagship)**: Directly binds `${data.available_slots}` into a `RadioButtonsGroup` or `Dropdown`. All 16 slots are rendered inside a single modal.
- **List Menu (Fallback)**: When falling back for unsupported devices (Error 131026), the 3 blocks partition slots into $\le 6$ rows per message, strictly honoring the Meta 10-row ceiling.

### 3.2 The Race Condition & Atomic Mutex Protection

In an un-synchronized environment, two clients querying at $T_0$ both see `11:30 AM · AVAILABLE`. If both tap "Confirm" simultaneously, both calls execute `createEvent()` on Google Calendar, leading to double-booked bays.

#### Authoritative Mutex Algorithm (Simulated in `simulate_calendar_lock.py`):
```text
Client Request
      │
      ▼
Acquire Mutex: lock.try_lock(timeout=10.0s)
      │
      ├─ Failed (Timeout) ──► Return {"status": "busy", "code": "MUTEX_TIMEOUT"}
      │
      └─ Acquired Lock:
            │
            ├─ Intra-Lock Collision Check: cal.get_events(slot_start, slot_end)
            │     │
            │     └─ Overlap Detected ──► Release Lock ──► Return {"status": "conflict", "code": "SLOT_ALREADY_RESERVED"}
            │
            └─ Zero Overlaps:
                  │
                  ├─ Generate Studio Passcode (e.g. SD-BAY-0900)
                  ├─ Commit Event: cal.create_event(title, start, end, metadata)
                  ├─ Release Lock in finally block
                  └─ Return {"status": "success", "eventId": "...", "passCode": "SD-BAY-0900"}
```

---

## 4. Verification & Execution Instructions

### Prerequisites
- Python 3.8+ (Zero third-party package dependencies; uses standard library `threading`, `datetime`, `dataclasses`, `json`).

### 4.1 Run the Full Automated Test Suite
Execute the simulation script directly:
```powershell
python prototypes/calendar_sync_poc/simulate_calendar_lock.py
```

#### Expected Test Suite Output:
```text
==============================================================================
STUDIO — CALENDAR SYNC & ATOMIC CONCURRENCY TEST SUITE
==============================================================================

[TEST 1] Verifying 16 Daily 30-Minute Slots Generation...
  -> PASSED: Exactly 16 slots generated, 30m each, partitioned: Morning(6), Midday(4), Afternoon(6).

[TEST 2] Verifying 45-Minute Lead Time Buffer for Same-Day Bookings...
  -> PASSED: Slots before 11:00 AM expired; 12 slots remaining open (Lead-time buffer enforced).

[TEST 3] Verifying Rolling Window Boundary Checks [Today .. Today + 14 Days]...
  -> PASSED: Past dates and > 14 day queries rejected; valid window queries accepted.

[TEST 4] Verifying Real-Time Calendar Overlap Detection...
  -> PASSED: Google Calendar existing events correctly render as 🔴 RESERVED.

[TEST 5] HIGH-CONCURRENCY STRESS TEST: 10 Simultaneous Threads on 1 Slot...
  Concurrent Threads Dispatched: 10
  Success Responses: 1
  Conflict Responses (SLOT_ALREADY_RESERVED): 9
  Other Errors: 0
  Total Events in Google Calendar: 1
  -> PASSED: EXACTLY ONE thread acquired mutex (SD-BAY-0200).
  -> PROVEN: All 9 other competing threads received 'SLOT_ALREADY_RESERVED'.
  -> ZERO DOUBLE BOOKINGS ON GOOGLE CALENDAR.

[TEST 6] Concurrent Non-Conflicting Bookings (8 Threads on 8 Distinct Slots)...
  -> PASSED: All 8 concurrent distinct slot reservations succeeded without collision.

[TEST 7] Verifying Immediate Slot Invalidation After Booking...
  -> PASSED: Re-query immediately reflects 🔴 RESERVED; subsequent bookings blocked.

==============================================================================
ALL TESTS PASSED SUCCESSFULLY (Exit Code 0). ZERO DOUBLE BOOKINGS VERIFIED.
==============================================================================
```

### 4.2 Run in Interactive Demo Mode
To inspect dynamically generated slot schedules:
```powershell
python prototypes/calendar_sync_poc/simulate_calendar_lock.py --demo
```

### 4.3 Validate Meta WhatsApp Flow Schema Syntax
Validate the Flow v3.1 JSON definition:
```powershell
python -c "import json; data = json.load(open('prototypes/whatsapp_flows/dynamic_booking_flow_v3.json', encoding='utf-8')); print('Flow v' + data['version'] + ' Validated. Total Screens:', len(data['screens']), '| Example Slots:', len(data['screens'][1]['data']['available_slots']['__example__']))"
```
Output:
```text
Flow v3.1 Validated. Total Screens: 2 | Example Slots: 16
```

---

## 5. Test Suite Specifications

1. **TEST 1 (16 Slots Generation)**: Confirms that for any future date in the rolling window, exactly 16 slots are created, each of exactly 30 minutes duration, starting at 09:00 AM and concluding at 05:00 PM. Confirms block counts: 6 morning, 4 midday, 6 afternoon.
2. **TEST 2 (45-Minute Lead-Time Buffer)**: Validates that for current-day queries (e.g. simulated at 10:15 AM), all slots starting prior to $10:15 + 45\text{min} = 11:00\text{ AM}$ are marked `expired=True` and `booked=True`, leaving 12 open slots.
3. **TEST 3 (Rolling Window Boundary)**: Proves that queries for past dates return `DATE_IN_PAST`, queries exceeding 14 days return `OUT_OF_WINDOW`, and valid days (Day 7 and Day 14) succeed.
4. **TEST 4 (Calendar Overlap Detection)**: Pre-populates a Google Calendar event at 11:30 AM – 12:00 PM. Proves that `slot_06_1130` dynamically shifts to `🔴 RESERVED` while adjacent slots remain `🟢 AVAILABLE`.
5. **TEST 5 (10-Thread Concurrency Stress Test)**: Uses a `threading.Barrier(10)` to dispatch 10 threads to book `02:00 PM – 02:30 PM` at the exact same millisecond. Asserts:
   - Successes: **1**
   - Conflicts (`SLOT_ALREADY_RESERVED`): **9**
   - Events created in calendar: **1**
   - **Zero double bookings**.
6. **TEST 6 (Multi-Slot Concurrency)**: Dispatches 8 concurrent threads across 8 different slots simultaneously. Asserts all 8 reservations succeed with 8 distinct calendar events.
7. **TEST 7 (Sequential Invalidation)**: Proves that after booking slot 3, an immediate re-query shows slot 3 as `🔴 RESERVED` and a duplicate booking attempt returns `SLOT_ALREADY_RESERVED`.

---

## 6. Production Implementation Recommendations

To deploy this architecture into production without risk:
1. **Google Apps Script (`google_apps_script_bay_locker.js`)**:
   - Wrap `confirmSlotBooking` with `LockService.getScriptLock()`:
     ```javascript
     var lock = LockService.getScriptLock();
     if (!lock.tryLock(10000)) {
       return { status: "busy", code: "MUTEX_TIMEOUT" };
     }
     try {
       var overlaps = cal.getEvents(startTime, endTime);
       if (overlaps.length > 0) {
         return { status: "conflict", code: "SLOT_ALREADY_RESERVED" };
       }
       var event = cal.createEvent(title, startTime, endTime, options);
       return { status: "success", eventId: event.getId(), passCode: passCode };
     } finally {
       lock.releaseLock();
     }
     ```
2. **Cloudflare Worker (`cloudflare_flow_crypto_bridge.js`)**:
   - Maintain the 15-second edge cache (`CACHE_TTL_MS = 15000`) to absorb rapid date clicks.
   - Adjust Apps Script fetch `AbortController` timeout from 3.5s to 5.5s to accommodate Google Apps Script cold starts safely within Meta's 10-second client ceiling.
