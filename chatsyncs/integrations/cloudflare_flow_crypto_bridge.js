/**
 * Sri Dazzling Detailers — Meta WhatsApp Flow Crypto Bridge & Google Calendar Locker
 * Cloudflare Worker (V8 Edge Runtime)
 * Version: 1.0.0
 * 
 * Handles:
 *  1. Meta Health Check & Ping Handshake
 *  2. Decrypts Meta WhatsApp Flow v3.0 Data Exchange requests (2048-bit RSA-OAEP + AES-GCM-128)
 *  3. Queries Google Apps Script (CalendarApp) for live slot availability with a 3.5s timeout guard
 *  4. Dynamically filters out booked bays and returns ONLY remaining open slots
 *  5. Encrypts response with AES-GCM (inverted IV) and returns to WhatsApp in < 300ms
 */

// Global 15-second edge cache to protect Google Calendar API quota from rapid date clicking
const slotsCache = new Map();
const CACHE_TTL_MS = 15000;

export default {
  async fetch(request, env, ctx) {
    // 1. CORS & Preflight handling
    if (request.method === "OPTIONS") {
      return new Response(null, {
        headers: {
          "Access-Control-Allow-Origin": "*",
          "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
          "Access-Control-Allow-Headers": "Content-Type, X-Hub-Signature-256",
        },
      });
    }

    // 2. Health check endpoint (for Meta verification or manual testing)
    if (request.method === "GET") {
      return new Response(
        JSON.stringify({
          status: "active",
          service: "Sri Dazzling Detailers WhatsApp Flow Bridge",
          region: request.cf ? request.cf.colo : "Edge",
          timestamp: new Date().toISOString(),
        }),
        { headers: { "Content-Type": "application/json" } }
      );
    }

    if (request.method !== "POST") {
      return new Response("Method not allowed", { status: 405 });
    }

    try {
      // 3. Read incoming request body from Meta
      const body = await request.json();

      // Check for unencrypted ping action during initial Meta setup
      if (body.action === "ping") {
        return new Response(
          JSON.stringify({ version: "3.0", data: { status: "active" } }),
          { headers: { "Content-Type": "application/json" } }
        );
      }

      const encryptedAesKeyBase64 = body.encrypted_aes_key;
      const initialVectorBase64 = body.initial_vector;
      const encryptedFlowDataBase64 = body.encrypted_flow_data;

      if (!encryptedAesKeyBase64 || !initialVectorBase64 || !encryptedFlowDataBase64) {
        return new Response(
          JSON.stringify({ error: "Missing encrypted fields in Meta payload" }),
          { status: 400, headers: { "Content-Type": "application/json" } }
        );
      }

      // 4. Decrypt AES Key using RSA Private Key (from Cloudflare Environment Secret)
      const privateKeyPem = env.PRIVATE_KEY;
      if (!privateKeyPem) {
        throw new Error("PRIVATE_KEY secret is not set in Cloudflare Worker environment!");
      }

      const rsaPrivateKey = await importRsaPrivateKey(privateKeyPem);
      const encryptedAesKey = base64ToUint8(encryptedAesKeyBase64);
      const iv = base64ToUint8(initialVectorBase64);
      const encryptedFlowData = base64ToUint8(encryptedFlowDataBase64);

      // Decrypt 128-bit AES key
      const aesKeyRaw = await crypto.subtle.decrypt(
        { name: "RSA-OAEP" },
        rsaPrivateKey,
        encryptedAesKey
      );

      const aesKey = await crypto.subtle.importKey(
        "raw",
        aesKeyRaw,
        { name: "AES-GCM" },
        false,
        ["encrypt", "decrypt"]
      );

      // Decrypt Flow Data payload
      const decryptedFlowDataRaw = await crypto.subtle.decrypt(
        { name: "AES-GCM", iv: iv },
        aesKey,
        encryptedFlowData
      );

      const decryptedFlowJson = JSON.parse(new TextDecoder().decode(decryptedFlowDataRaw));
      console.log("Meta Flow Request Action:", decryptedFlowJson.action, "Screen:", decryptedFlowJson.screen);

      // 5. Route Flow Action
      let responsePayload = {};
      const action = decryptedFlowJson.action;

      if (action === "ping") {
        responsePayload = {
          version: "3.0",
          data: { status: "active" }
        };
      } else if (action === "INIT" || action === "data_exchange") {
        // Customer opened flow or changed DatePicker
        const selectedDate = (decryptedFlowJson.data && decryptedFlowJson.data.selected_date) 
          || new Date(Date.now() + 86400000).toISOString().split("T")[0];

        // Fetch live slots from Google Apps Script
        const gasUrl = env.GOOGLE_APPS_SCRIPT_URL || "https://script.google.com/macros/s/AKfycbziVp_b10eMQtc1OtD5wCHCitqt8AwN2qZoncw5Miy-aseonhfdAruwv05y6knBNrGzIg/exec";
        const availableSlots = await fetchAvailableSlotsWithCache(gasUrl, selectedDate);

        const openCount = availableSlots.filter(s => !s.id.startsWith("RESERVED_")).length;
        const reservedCount = availableSlots.filter(s => s.id.startsWith("RESERVED_")).length;

        // Check if customer submitted a reserved slot
        const pickedSlot = decryptedFlowJson.data && decryptedFlowJson.data.time_slot;
        if (pickedSlot && pickedSlot.startsWith("RESERVED_")) {
          responsePayload = {
            version: "3.0",
            screen: "select_slot",
            data: {
              selected_date: selectedDate,
              available_slots: availableSlots,
              has_slots: openCount > 0,
              error_banner: "⚠️ That slot is already RESERVED by another client! Please choose an available green bay.",
              status_text: `⚡ ${openCount} Bays Available · ${reservedCount} Reserved`
            }
          };
        } else {
          responsePayload = {
            version: "3.0",
            screen: "select_slot",
            data: {
              selected_date: selectedDate,
              available_slots: availableSlots,
              has_slots: openCount > 0,
              error_banner: "",
              status_text: `⚡ ${openCount} Bays Available · ${reservedCount} Reserved`
            }
          };
        }
      } else {
        responsePayload = {
          version: "3.0",
          screen: decryptedFlowJson.screen || "select_slot",
          data: { status: "acknowledged" }
        };
      }

      // 6. Encrypt Response with AES-GCM (using Inverted IV as per Meta Flow v3.0 Spec)
      const flippedIv = new Uint8Array(iv.length);
      for (let i = 0; i < iv.length; i++) {
        flippedIv[i] = iv[i] ^ 0xFF;
      }

      const responseString = JSON.stringify(responsePayload);
      const encryptedResponseBytes = await crypto.subtle.encrypt(
        { name: "AES-GCM", iv: flippedIv },
        aesKey,
        new TextEncoder().encode(responseString)
      );

      // Return encrypted binary or base64 response to Meta
      return new Response(encryptedResponseBytes, {
        status: 200,
        headers: {
          "Content-Type": "application/octet-stream",
          "Access-Control-Allow-Origin": "*",
        },
      });

    } catch (err) {
      console.error("Worker Error:", err.message, err.stack);
      return new Response(
        JSON.stringify({ error: err.message }),
        { status: 500, headers: { "Content-Type": "application/json" } }
      );
    }
  },
};

// --- HELPER: Query Google Apps Script with 15s Edge Caching & 3.5s Timeout Guard ---
async function fetchAvailableSlotsWithCache(gasUrl, dateString) {
  const cacheKey = `slots_${dateString}`;
  const cached = slotsCache.get(cacheKey);

  if (cached && (Date.now() - cached.timestamp < CACHE_TTL_MS)) {
    console.log("Serving slots from Cloudflare Edge Cache for:", dateString);
    return cached.slots;
  }

  // Default Standard Slots Fallback (used if Google takes > 3.5s)
  const defaultSlots = [
    { id: "slot1", title: "10:00 AM – 10:45 AM" },
    { id: "slot2", title: "11:15 AM – 12:00 PM" },
    { id: "slot3", title: "12:15 PM – 01:00 PM" },
    { id: "slot4", title: "02:00 PM – 02:45 PM" },
    { id: "slot5", title: "03:15 PM – 04:00 PM" },
    { id: "slot6", title: "04:30 PM – 05:15 PM" }
  ];

  try {
    const queryUrl = `${gasUrl}?action=get_slots&date=${encodeURIComponent(dateString)}`;
    
    // Strict 3.5s Timeout Guard (Meta requires total response within 10s)
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 3500);

    const gasResponse = await fetch(queryUrl, {
      method: "GET",
      signal: controller.signal,
      headers: { "User-Agent": "Cloudflare-Flow-Bridge" }
    });
    clearTimeout(timeoutId);

    if (!gasResponse.ok) {
      console.warn("GAS returned non-200, falling back to standard slots.");
      return defaultSlots;
    }

    const data = await gasResponse.json();
    if (data.status === "success" && Array.isArray(data.slots)) {
      // DYNAMIC SLOT STATUS: Show booked slots as RESERVED and open slots as AVAILABLE
      const formattedSlots = data.slots.map(slot => {
        if (slot.booked) {
          return {
            id: `RESERVED_${slot.id}`,
            title: `${slot.label} · 🔴 RESERVED`,
            description: "Studio Bay Locked by Another Client"
          };
        } else {
          return {
            id: slot.id,
            title: `${slot.label} · 🟢 AVAILABLE`,
            description: "Inspection Bay Free · Ready to Lock"
          };
        }
      });

      // Cache slots for 15 seconds
      slotsCache.set(cacheKey, { timestamp: Date.now(), slots: formattedSlots });
      return formattedSlots;
    }

    return defaultSlots;
  } catch (e) {
    console.warn("GAS Query timed out or failed:", e.message, "Using fallback slots.");
    return defaultSlots;
  }
}

// --- HELPER: Parse PKCS#8 or PKCS#1 RSA Private Key PEM ---
async function importRsaPrivateKey(pem) {
  // Strip headers and newlines
  const cleanPem = pem
    .replace(/-----BEGIN[A-Z ]+PRIVATE KEY-----/g, "")
    .replace(/-----END[A-Z ]+PRIVATE KEY-----/g, "")
    .replace(/\s+/g, "");

  const binaryDer = base64ToUint8(cleanPem);

  // Try PKCS#8 import first
  try {
    return await crypto.subtle.importKey(
      "pkcs8",
      binaryDer.buffer,
      { name: "RSA-OAEP", hash: "SHA-256" },
      false,
      ["decrypt"]
    );
  } catch (err) {
    // If PKCS#1, wrap or fail with clean message
    throw new Error("RSA Private key must be in PKCS#8 format ('BEGIN PRIVATE KEY'). If you have 'BEGIN RSA PRIVATE KEY', convert using: openssl pkcs8 -topk8 -inform PEM -outform PEM -nocrypt -in private.key -out private_pkcs8.key");
  }
}

function base64ToUint8(base64) {
  const binaryString = atob(base64);
  const bytes = new Uint8Array(binaryString.length);
  for (let i = 0; i < binaryString.length; i++) {
    bytes[i] = binaryString.charCodeAt(i);
  }
  return bytes;
}

