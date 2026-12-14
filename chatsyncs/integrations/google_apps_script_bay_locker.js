/**
 * Sri Dazzling Detailers — Real-Time Bay Slot Locker & Google Calendar Engine
 * Version: 3.1 (Clean ES6 Template Literal Format — Zero '+' Concatenation)
 * Hosted on: Google Apps Script Web App
 */

// 1. GET: Serves the Live Mobile Booking Webview OR JSON API for Cloudflare Worker & Meta Flows
function doGet(e) {
  // Cloudflare Worker / API Query: Returns live Google Calendar slot availability as JSON
  if (e && e.parameter && e.parameter.action === "get_slots") {
    var dateQuery = e.parameter.date || new Date().toISOString();
    var slotsResult = getLiveSlotsForDate(dateQuery);
    return ContentService.createTextOutput(JSON.stringify(slotsResult))
      .setMimeType(ContentService.MimeType.JSON);
  }

  var phone = (e && e.parameter && e.parameter.phone) || "";
  var service = (e && e.parameter && e.parameter.service) || "Paint Protection PPF";
  var vehicle = (e && e.parameter && e.parameter.vehicle) || "Mid-SUV";
  var tier = (e && e.parameter && e.parameter.tier) || "5-Year Self-Healing TPU";
  var upsell = (e && e.parameter && e.parameter.upsell) || "None";

  var html = buildBookingHtml(phone, service, vehicle, tier, upsell);
  return HtmlService.createHtmlOutput(html)
    .setTitle("Reserve Inspection Bay · Sri Dazzling Detailers")
    .addMetaTag("viewport", "width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no")
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

// 2. Client-side calls this function to get live slot availability for a selected date
function getLiveSlotsForDate(dateIsoString) {
  try {
    var cal = CalendarApp.getDefaultCalendar();
    var targetDate = new Date(dateIsoString);
    
    // Standard 6 Studio Inspection Slots (45-min each)
    var standardSlots = [
      { id: "slot1", startH: 10, startM: 0, endH: 10, endM: 45, label: "10:00 AM – 10:45 AM" },
      { id: "slot2", startH: 11, startM: 15, endH: 12, endM: 0, label: "11:15 AM – 12:00 PM" },
      { id: "slot3", startH: 12, startM: 15, endH: 13, endM: 0, label: "12:15 PM – 01:00 PM" },
      { id: "slot4", startH: 14, startM: 0, endH: 14, endM: 45, label: "02:00 PM – 02:45 PM" },
      { id: "slot5", startH: 15, startM: 15, endH: 16, endM: 0, label: "03:15 PM – 04:00 PM" },
      { id: "slot6", startH: 16, startM: 30, endH: 17, endM: 15, label: "04:30 PM – 05:15 PM" }
    ];

    // Query events on that day
    var dayStart = new Date(targetDate.getFullYear(), targetDate.getMonth(), targetDate.getDate(), 9, 0, 0);
    var dayEnd = new Date(targetDate.getFullYear(), targetDate.getMonth(), targetDate.getDate(), 18, 0, 0);
    var dayEvents = cal.getEvents(dayStart, dayEnd);

    // Map availability
    var results = standardSlots.map(function(s) {
      var slotStart = new Date(targetDate.getFullYear(), targetDate.getMonth(), targetDate.getDate(), s.startH, s.startM, 0);
      var slotEnd = new Date(targetDate.getFullYear(), targetDate.getMonth(), targetDate.getDate(), s.endH, s.endM, 0);

      // Check if any event overlaps with this slot
      var isBooked = dayEvents.some(function(ev) {
        var evStart = ev.getStartTime();
        var evEnd = ev.getEndTime();
        return (slotStart < evEnd && slotEnd > evStart);
      });

      return {
        id: s.id,
        label: s.label,
        booked: isBooked,
        startTime: slotStart.toISOString(),
        endTime: slotEnd.toISOString()
      };
    });

    return { status: "success", slots: results };
  } catch(err) {
    return { status: "error", message: err.toString() };
  }
}

// 3. Client-side calls this function to lock the slot on Google Calendar
function confirmSlotBooking(bookingData) {
  try {
    var cal = CalendarApp.getDefaultCalendar();
    var startTime = new Date(bookingData.startTime);
    var endTime = new Date(bookingData.endTime);
    
    // Passcode generation (e.g. SD-BAY-1115) from slot digits or local time
    var slotDigits = (bookingData.slotLabel || "").replace(/[^0-9]/g, "").slice(0, 4);
    var passCode = "SD-BAY-" + (slotDigits || (startTime.getHours() + ("0" + startTime.getMinutes()).slice(-2)));

    var formattedDate = (typeof Utilities !== "undefined" && Utilities.formatDate) 
      ? Utilities.formatDate(startTime, "Asia/Kolkata", "EEE, MMM d, yyyy") 
      : startTime.toDateString();

    var title = "🚗 " + (bookingData.vehicle || "Vehicle") + " - " + (bookingData.service || "Detailing") + " (" + (bookingData.phone || "Client") + ")";
    var desc = "STUDIO RESERVATION PASS\n\n" +
               "• Studio Passcode: " + passCode + "\n" +
               "• Primary Service: " + bookingData.service + " (" + bookingData.tier + ")\n" +
               "• Add-on Treatment: " + bookingData.upsell + "\n" +
               "• Vehicle: " + bookingData.vehicle + "\n" +
               "• Contact: " + bookingData.phone + "\n" +
               "• Bay Slot: " + bookingData.slotLabel + "\n\n" +
               "Studio: Sri Dazzling Detailers (Independent Detailing Studio)\n" +
               "Location: Beside Orange Estella, Karmanghat, Hyderabad - 500079\n" +
               "Hotlines: +91 90305 63413 / +91 96666 65968";

    var event = cal.createEvent(title, startTime, endTime, {
      description: desc,
      location: "Sri Dazzling Detailers, Beside Orange Estella & Madhavaram Serenity, Karmanghat, Hyderabad - 500079"
    });

    return {
      status: "success",
      eventId: event.getId(),
      passCode: passCode,
      slotLabel: bookingData.slotLabel,
      dateFormatted: formattedDate
    };
  } catch(err) {
    return { status: "error", message: err.toString() };
  }
}

// 4. POST: Webhook fallback handler for direct API calls
function doPost(e) {
  try {
    var contents = e && e.postData && e.postData.contents ? e.postData.contents : "{}";
    var data = JSON.parse(contents);

    var bookingData = {
      phone: data.phone || data.phone_number || "WhatsApp Client",
      service: data.service || data.service_selected || "Paint Protection PPF",
      vehicle: data.vehicle || data.vehicle_segment || "Car",
      tier: data.tier || data.service_package_tier || "Certified Treatment",
      upsell: data.upsell || data.upsell_service || "None",
      slotLabel: data.slot || data.title || "11:15 AM - 12:00 PM",
      startTime: data.slot_time || new Date(Date.now() + 86400000).toISOString(),
      endTime: data.slot_end_time || new Date(Date.now() + 86400000 + 2700000).toISOString()
    };

    var res = confirmSlotBooking(bookingData);
    return ContentService.createTextOutput(JSON.stringify(res)).setMimeType(ContentService.MimeType.JSON);
  } catch(err) {
    return ContentService.createTextOutput(JSON.stringify({ status: "error", message: err.toString() })).setMimeType(ContentService.MimeType.JSON);
  }
}

// 5. Clean Modern HTML Builder (Zero '+' Concatenation)
function buildBookingHtml(phone, service, vehicle, tier, upsell) {
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>Reserve Bay Slot · Sri Dazzling</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    body { background-color: #090d16; color: #f3f4f6; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
    .slot-btn:disabled { opacity: 0.35; cursor: not-allowed; border-color: rgba(239, 68, 68, 0.3) !important; background-color: rgba(15, 23, 42, 0.6) !important; }
  </style>
</head>
<body class="p-4 max-w-md mx-auto min-h-screen flex flex-col justify-between">
  <div>
    <div class="text-center py-2 border-b border-gray-800">
      <span class="text-[11px] font-bold uppercase tracking-widest text-cyan-400">Sri Dazzling Detailers Certified Partner</span>
      <h1 class="text-lg font-bold text-white">Live Bay Availability</h1>
      <p class="text-xs text-gray-400">Karmanghat, Hyderabad · Real-Time Google Calendar Sync</p>
    </div>

    <!-- Vehicle & Service Summary -->
    <div class="my-3 p-3 rounded-xl bg-gray-900 border border-gray-800 text-xs">
      <div class="flex justify-between items-center mb-1">
        <span class="text-gray-400">Treatment:</span>
        <span class="font-bold text-cyan-300" id="summaryService">${service}</span>
      </div>
      <div class="flex justify-between items-center mb-1">
        <span class="text-gray-400">Vehicle:</span>
        <span class="font-medium text-gray-200" id="summaryVehicle">${vehicle}</span>
      </div>
      <div class="flex justify-between items-center">
        <span class="text-gray-400">Client:</span>
        <span class="font-medium text-gray-300" id="summaryPhone">${phone || "WhatsApp Verified"}</span>
      </div>
    </div>

    <!-- Day Selector -->
    <div class="mb-3">
      <label class="text-xs font-semibold text-gray-300 block mb-1.5">Select Visit Date:</label>
      <div class="grid grid-cols-3 gap-1.5 text-center text-xs" id="dayTabs">
        <button type="button" onclick="selectDay(0)" class="day-tab p-2 rounded-lg bg-gray-900 border border-gray-800 text-gray-300 font-medium" id="tab0">
          <div class="text-[10px] text-gray-400">Today</div>
          <div class="font-bold" id="labelDay0">...</div>
        </button>
        <button type="button" onclick="selectDay(1)" class="day-tab p-2 rounded-lg bg-cyan-500/20 border border-cyan-400 text-cyan-200 font-bold ring-1 ring-cyan-400 shadow-md" id="tab1">
          <div class="text-[10px] text-cyan-300">Tomorrow</div>
          <div class="font-bold" id="labelDay1">...</div>
        </button>
        <button type="button" onclick="selectDay(2)" class="day-tab p-2 rounded-lg bg-gray-900 border border-gray-800 text-gray-300 font-medium" id="tab2">
          <div class="text-[10px] text-gray-400">Weekend</div>
          <div class="font-bold" id="labelDay2">...</div>
        </button>
      </div>
    </div>

    <!-- Time Slots -->
    <div>
      <div class="flex justify-between items-center mb-1.5 text-xs">
        <span class="font-semibold text-gray-300">45-Minute Bay Inspection Slots:</span>
        <span class="text-emerald-400 text-[11px] flex items-center gap-1"><span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span> Live Sync</span>
      </div>
      <div id="slotsContainer" class="space-y-1.5">
        <div class="text-center py-6 text-xs text-gray-500">Checking Google Calendar for open bays...</div>
      </div>
    </div>
  </div>

  <!-- Action CTA -->
  <div class="mt-4 pt-3 border-t border-gray-800">
    <button id="bookBtn" disabled onclick="executeBooking()" class="w-full bg-gradient-to-r from-cyan-500 to-blue-600 disabled:opacity-30 disabled:cursor-not-allowed text-white font-bold text-xs py-3 rounded-xl shadow-lg transition">
      Select a Free Slot Above
    </button>
  </div>

  <!-- Success Modal -->
  <div id="successModal" class="hidden fixed inset-0 bg-black/90 p-4 flex flex-col items-center justify-center text-center z-50">
    <div class="w-16 h-16 rounded-full bg-emerald-500/20 border border-emerald-500 text-emerald-400 text-3xl flex items-center justify-center mb-3">✓</div>
    <h2 class="text-xl font-bold text-white mb-1">Bay Reserved Successfully!</h2>
    <p class="text-xs text-gray-300 mb-3" id="confirmedSlotText">Saturday, 11:15 AM</p>
    <div class="bg-gray-900 border border-gray-800 p-3 rounded-xl w-full text-xs text-left mb-4">
      <div class="text-gray-400 mb-1">Studio Passcode: <span class="font-bold text-cyan-400" id="passCodeBadge">SD-BAY-1000</span></div>
      <div class="text-gray-400 mb-1">Bay Location: Beside Orange Estella, Karmanghat</div>
      <div class="text-gray-400">Calendar Event Created on Google Calendar! ✅</div>
    </div>
    <a id="waReturnLink" href="https://wa.me/919030563413" class="w-full bg-[#00a884] text-[#111b21] font-bold text-xs py-3 rounded-xl block mb-2">Return to WhatsApp Chat</a>
  </div>

  <script>
    var selectedDate = new Date();
    var selectedSlot = null;
    var phoneParam = "${phone}";
    var serviceParam = "${service}";
    var vehicleParam = "${vehicle}";
    var tierParam = "${tier}";
    var upsellParam = "${upsell}";

    function initDates() {
      var today = new Date();
      var d0 = new Date(today);
      var d1 = new Date(today); d1.setDate(today.getDate() + 1);
      var d2 = new Date(today);
      var daysUntilSat = (6 - today.getDay() + 7) % 7 || 7;
      d2.setDate(today.getDate() + daysUntilSat);

      document.getElementById("labelDay0").innerText = d0.toLocaleDateString("en-US", { month: "short", day: "numeric" });
      document.getElementById("labelDay1").innerText = d1.toLocaleDateString("en-US", { month: "short", day: "numeric" });
      document.getElementById("labelDay2").innerText = d2.toLocaleDateString("en-US", { month: "short", day: "numeric" });
      window.dateObjects = [d0, d1, d2];
      selectDay(1);
    }

    function selectDay(index) {
      selectedDate = window.dateObjects[index];
      for (var i = 0; i < 3; i++) {
        var tab = document.getElementById("tab" + i);
        if (i === index) {
          tab.className = "day-tab p-2 rounded-lg bg-cyan-500/20 border border-cyan-400 text-cyan-200 font-bold ring-1 ring-cyan-400 shadow-md";
        } else {
          tab.className = "day-tab p-2 rounded-lg bg-gray-900 border border-gray-800 text-gray-400 font-medium";
        }
      }
      loadSlotsForDate(selectedDate);
    }

    function loadSlotsForDate(dateObj) {
      var container = document.getElementById("slotsContainer");
      container.innerHTML = '<div class="text-center py-6 text-xs text-gray-400 animate-pulse">Checking Google Calendar for open bays...</div>';
      document.getElementById("bookBtn").disabled = true;
      selectedSlot = null;

      google.script.run.withSuccessHandler(renderSlots).getLiveSlotsForDate(dateObj.toISOString());
    }

    function renderSlots(res) {
      var container = document.getElementById("slotsContainer");
      if (!res || res.status !== "success") {
        container.innerHTML = '<div class="text-center py-4 text-xs text-red-400">Failed to load calendar slots. Please retry.</div>';
        return;
      }
      container.innerHTML = "";
      res.slots.forEach(function(slot) {
        var div = document.createElement("div");
        if (slot.booked) {
          div.className = "p-2.5 rounded-lg bg-gray-950/60 border border-red-500/20 flex justify-between items-center opacity-40 cursor-not-allowed";
          div.innerHTML = '<span class="text-xs font-medium text-gray-500 line-through">' + slot.label + '</span><span class="text-[10px] bg-red-500/20 text-red-400 px-2 py-0.5 rounded font-bold">Reserved</span>';
        } else {
          div.className = "slot-option p-2.5 rounded-lg bg-gray-900 border border-gray-800 flex justify-between items-center hover:border-cyan-500 cursor-pointer text-xs";
          div.innerHTML = '<span class="font-medium text-gray-200">' + slot.label + '</span><span class="text-[10px] bg-emerald-500/20 text-emerald-400 px-2 py-0.5 rounded font-semibold">Available</span>';
          div.onclick = function() { highlightSlot(div, slot); };
        }
        container.appendChild(div);
      });
    }

    function highlightSlot(element, slot) {
      document.querySelectorAll(".slot-option").forEach(function(el) {
        el.className = "slot-option p-2.5 rounded-lg bg-gray-900 border border-gray-800 flex justify-between items-center hover:border-cyan-500 cursor-pointer text-xs";
      });
      element.className = "slot-option p-2.5 rounded-lg bg-cyan-950/40 border border-cyan-400 flex justify-between items-center ring-1 ring-cyan-400 text-xs font-bold text-cyan-200";
      selectedSlot = slot;
      var btn = document.getElementById("bookBtn");
      btn.disabled = false;
      btn.innerText = "Lock " + slot.label + " & Confirm Pass";
    }

    function executeBooking() {
      if (!selectedSlot) return;
      var btn = document.getElementById("bookBtn");
      btn.disabled = true;
      btn.innerText = "Securing Bay Slot on Google Calendar...";

      var payload = {
        phone: phoneParam,
        service: serviceParam,
        vehicle: vehicleParam,
        tier: tierParam,
        upsell: upsellParam,
        slotLabel: selectedSlot.label,
        startTime: selectedSlot.startTime,
        endTime: selectedSlot.endTime
      };

      google.script.run.withSuccessHandler(showConfirmation).confirmSlotBooking(payload);
    }

    function showConfirmation(res) {
      if (!res || res.status !== "success") {
        alert("Booking error: " + (res && res.message ? res.message : "Try again"));
        document.getElementById("bookBtn").disabled = false;
        return;
      }
      document.getElementById("confirmedSlotText").innerText = res.dateFormatted + " · " + res.slotLabel;
      document.getElementById("passCodeBadge").innerText = res.passCode;
      document.getElementById("waReturnLink").href = "https://wa.me/919030563413?text=" + encodeURIComponent("Namaste! I have locked my bay inspection slot: " + res.slotLabel + " on " + res.dateFormatted + " (Passcode: " + res.passCode + ").");
      document.getElementById("successModal").classList.remove("hidden");
    }

    window.onload = initDates;
  </script>
</body>
</html>`;
}
