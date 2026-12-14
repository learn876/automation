# Modular Flows Deployment & Setup Guide

This guide contains the exact steps to deploy the production-grade, intent-first WhatsApp sales engine on ChatSyncs for the Karmanghat detailing studio.

---

## 1. What Has Been Built & Validated

All 7 modular flows have been generated and validated with **Fan-In = 1**, strict **917893686581** whitelist guards, and **10-second smart delays**:

| File | Flow Title | Triggers | Key Function |
|---|---|---|---|
| [`0_welcome.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/0_welcome.txt) | **0. Welcome Concierge** | `hi, hello, hey, start, menu, namaste` | 10s Smart Delay + Typing Indicator. Universal 1–6 Numbered Menu. Sanitized greeting (no `#FIRST_NAME#` bugs). |
| [`1_ppf.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/1_ppf.txt) | **1. PPF Specialist** | `1, ppf, tpu, paint protection film, wrap, stone chip` | Pure PPF pricing (₹49,999–₹69,999) + 5-yr warranty. Zero Ceramic noise. Buttons: `[Book Inspection]` `[Talk to Manager]`. |
| [`2_ceramic.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/2_ceramic.txt) | **2. Ceramic Specialist** | `2, ceramic, graphene, 9h, 10h, coating, mirror shine` | Pure 9H Ceramic & 10H Graphene (₹11,999–₹24,999). Zero PPF noise. Buttons: `[Book Coating Slot]` `[Talk to Manager]`. |
| [`3_bodyshop.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/3_bodyshop.txt) | **3. Bodyshop & PDR** | `3, dent, paint, scratch, accidental, repaint, bumper, pdr` | Paintless Dent Removal from ₹3,000 saving factory paint. Buttons: `[Send Dent Photos]` `[Talk to Manager]`. |
| [`4_interior.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/4_interior.txt) | **4. Interior Spa** | `4, interior, steam, seat cleaning, deep clean` | Deep steam extraction & anti-bacterial disinfection from ₹1,999. Buttons: `[Book Interior Spa]` `[Talk to Manager]`. |
| [`5_bikes.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/5_bikes.txt) | **5. Superbike Armor** | `5, bike, bullet, classic 350, superbike, z900, ktm` | ₹4,500 tank film & full bike wraps. Buttons: `[Book Bike Armor]` `[Talk to Manager]`. |
| [`6_washes.txt`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/modular/6_washes.txt) | **6. Foam Wash & GPS** | `6, wash, foam wash, 499, location, address, karmanghat` | ₹499 Snow Foam Wash & ₹4,000 10-Wash Pass. Studio GPS map link & hotlines. Buttons: `[Reserve Wash Slot]` `[Get Studio GPS Pin]`. |

---

## 2. Step-by-Step Deployment in ChatSyncs UI

### Step 1: Connect Google Calendar (Zero Middleware)
1. In ChatSyncs left sidebar, click **Connect Account**.
2. Under **Available Connections**, click **Connect Google**.
3. Click **Sign in with Google** and choose **`parivaarkart@gmail.com`**.
4. Check all permission boxes (**Calendar**, **Sheets**, **Contacts**, **Drive**), then click **Continue**.
5. Once connected, open **Integrations ➔ Google Calendar** (left sidebar):
   - Click **Create New Calendar**.
   - Calendar Summary: `Sri Dazzling Studio Inspection Bay`.
   - Timezone: `Asia/Kolkata` (GMT +05:30).
   - Click **Save**.

### Step 2: Delete Old Monolithic Flow
1. Go to **Chatbot Manager ➔ Automation ➔ Keyword Replies**.
2. Find the old flow `Sri Dazzling - Master Consultative Flow` (or Flow ID `2198687`).
3. Click the **Trash / Delete** icon to remove it (avoiding keyword collisions).

### Step 3: Import the 7 Modular Flows
1. On the same **Keyword Replies** screen, click **Import Flow Data** (or the import button).
2. Import each of the 7 `.txt` files from:  
   `chatsyncs/flows/modular/`
   * `0_welcome.txt`
   * `1_ppf.txt`
   * `2_ceramic.txt`
   * `3_bodyshop.txt`
   * `4_interior.txt`
   * `5_bikes.txt`
   * `6_washes.txt`
3. After importing, all 7 flows will appear active in your Keyword Replies list.

### Step 4: Update AI Agent System Prompt & Response Mode
1. Go to **Chatbot Manager ➔ AI ➔ Agents**.
2. Click **Edit** (pencil icon) on **`Detailing studio agent`**.
3. Copy the updated content from [`CHATSYNCS_SYSTEM_PROMPT.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/knowledge/CHATSYNCS_SYSTEM_PROMPT.md) and paste it into the **System Prompt** box.
4. Click **Save Changes**.
5. Switch to the **AI Configuration** tab:
   - In **Active Agents**, select **`Detailing studio agent`**.
   - Under **AI Response Mode**, toggle **`AI as a Fallback Only`** to **ON** (Green).
   - Ensure `AI Agent for All Queries` is **OFF** (Gray).
   - Click **Save Settings** at the bottom.

---

## 3. How to Test & Verify (From +91 78936 86581)

1. **Test 1 — Multi-Message Pacing & Greeting:**
   - Send: `"Hi"` [Enter]
   - Notice: WhatsApp displays the typing indicator. The bot waits 10 seconds before replying.
   - Reply received: Sanitized greeting (no `#FIRST_NAME#`) with the 1–6 numbered service menu.
2. **Test 2 — Direct Micro-Flow Trigger:**
   - Send: `"1"` or `"I want PPF"`
   - Reply received: Pure PPF pricing (₹49,999–₹69,999), 5-year warranty, zero Ceramic noise.
   - Tap button `[Book Inspection]` ➔ Receives Priority Pass `#VIP-INSPECTION-KGH#`.
3. **Test 3 — Whitelist Security Guard:**
   - Send a message from ANY phone number other than `+91 78936 86581`.
   - Result: 100% complete silence. The Condition block silently drops non-testers, and the AI agent triggers `##skip_reply##`. Zero token burn.
4. **Test 4 — AI Fallback & Knowledge Retrieval:**
   - Send an objection: *"Why should I spend 50k on PPF when I can repaint?"*
   - Result: AI Fallback answers in <40 words strictly from the Knowledge Base.

