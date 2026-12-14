# Master Project Context & Knowledge Base

> **Primary Source-of-Truth Context File**  
> *Load this file at the start of any new session to immediately inherit the full operational, architectural, and psychological context of this project.*

---

## 1. Executive Summary & Core Mission

This repository contains the autonomous conversational sales, lead qualification, and appointment-booking engine for an independent automotive detailing studio (Sri Dazzling Detailers) located in **Karmanghat, Hyderabad**.

```text
Studio Address:   Beside Orange Estella & Madhavaram Serenity, 
                  Opposite Shubham Prestige, Karmanghat, Hyderabad, Telangana – 500079
Hotline Numbers:  +91 90305 63413 | +91 96666 65968
AI Concierge:     "Siri" (Gender-neutral AI studio concierge)
Active Channel:   WhatsApp Business API (ChatSyncs Platform + Meta Cloud API)
Operating Hours:  Studio Open: 09:00 AM – 08:00 PM Daily (Mon–Sun)
Booking Slots:    Drop-off Slots: 09:30 AM – 05:30 PM Daily (Last drop-off: 5:30 PM)
```

### The Non-Negotiable Core Mandate: 100% In-Chat Closing
* **The Operational Reality**: Technicians in Karmanghat are master craftsmen, not aggressive sales closers. If a customer walks in for a ₹499 wash and technicians try to upsell a ₹55,000 PPF or ₹2,500 interior detail, the customer feels ambushed and distrustful.
* **The Solution**: **100% of discovery, vehicle sizing, scoping, objection reframing, and time-slot booking happen inside WhatsApp before the vehicle ever enters the gate.** The physical studio bay is strictly for white-glove check-in, digital paint depth gauge inspection, and executing the pre-agreed job card.

---

## 2. Channel & Platform Scope

* **ACTIVE**: **WhatsApp Business Platform** (orchestrated natively through **ChatSyncs** and Meta Cloud API) + Web Chat.
* **DEPRECATED & REMOVED**:
  * **Voice Telephony**: Paused. Focus is 100% conversational chat.
  * **Telegram Customer Bot**: Deprecated and deleted from active stack (archived at `docs/archive/telegram-customer-bot.json`). Regional customers in Telangana convert almost exclusively via WhatsApp.
  * **Standalone SQLite / External DBs**: Replaced by **ChatSyncs Native CRM** and **Google Sheets/Calendar**.

---

## 3. The Conversational Sales Framework (Hormozi & Saad Sells)

Standard automotive chatbots fail due to **"The Data-Dump Trap"** (blasting 300-word walls of technical specs when a prospect asks for price, resulting in 80%+ drop-off). Our engine adheres strictly to **The 4 Golden Rules**:

### Rule 1: The "One-Breath Rule" (Strict 35–45 Word Cap)
* Mobile text longer than 45 words looks like homework on a smartphone screen and triggers ghosting.
* **Every automated chat bubble is strictly capped at 35–45 words (2–3 short lines).**

### Rule 2: Progressive Reveal (Value on Demand)
* State the primary customer outcome in one sentence; unlock technical specifications only through micro-choices or customer confirmation.

### Rule 3: The Immediate Price-First Opener (Saad Sells)
* Never dodge pricing. When an inbound prospect asks *"PPF cost entha andi?"*:
  1. **Sentence 1**: Acknowledge vehicle & state verified price bracket immediately.
  2. **Sentence 2**: Ask **ONE diagnostic driver question** to keep conversational control.
  * *Example:* *"Namaste! Creta full body self-healing TPU PPF starts at ₹54,999 to ₹59,999 with 5-year warranty. Is your Creta a brand-new delivery, or daily driven on ORR/highways?"*

### Rule 4: Single-Question Discovery (Zero Interrogation)
* Never ask 2 or 3 questions at once. Ask **exactly one** question that the customer can answer in 2 to 4 words.

---

## 4. Empirical Hyderabad Market Intelligence & Objection Counters

Grounded in **1,348 forum discussions** (r/hyderabad, r/CarsIndia, r/indianbikes), **1,916 YouTube comments**, and **151 studio Instagram posts**:

```mermaid
flowchart TD
    A[Inbound Customer Inquiry] --> B{Customer Objection?}
    B -->|Repaint Fallacy| C["Spinny/Cars24 >160 Micron Penalty<br/>(Loses ₹1.5L-₹2L resale value)"]
    B -->|Ram Koti Cheap Shops| D["PVC Signboard Plastic vs Genuine TPU<br/>(Yellows in 90 days under 42°C heat)"]
    B -->|Bike PPF Too Pricey| E["Pivot to ₹4,000 Tank-Only PPF<br/>(Stops zipper & key scratches)"]
    B -->|Borewell Scaling| F["Acid-Free Mineral Decontamination<br/>(Neutralizes TDS 600-900 water scale)"]
    B -->|Removal Fear| G["Heat-Release PSA Adhesive<br/>(Peels cleanly with steam, zero glue)"]
```

1. **The "Repaint Fallacy"**:
   * *Customer Argument:* *"Why spend ₹55k on PPF? After 4 years I can repaint the whole car for ₹40k."*
   * *In-Chat Counter:* Spinny, Cars24, and Truebil evaluate cars using digital paint gauges. Factory paint is 90–110 microns. Repainted panels measure >160 microns and are flagged as accident/structural damage, wiping ₹1.5L–₹2L off resale value. PPF protects 100% original factory paint.
2. **The "Ram Koti / Cheap Shop ₹3,000" Dilemma**:
   * *Customer Argument:* *"In Ram Koti they do PPF for ₹20,000 / bike for ₹3,000."*
   * *In-Chat Counter:* Koti budget shops apply PVC signboard plastic wrap. Under 42°C Hyderabad summer heat, PVC turns yellow and cracks into the clear coat in 90 days. The studio uses genuine Aliphatic TPU that self-heals in sunlight.
3. **The Two-Wheeler / Bike Breakthrough**:
   * *Customer Argument:* *"For ₹18,000 full bike PPF, I can buy brand new factory panels!"*
   * *In-Chat Pivot:* Offer the **₹4,000–₹4,500 Fuel Tank Only TPU PPF** (Royal Enfield Classic 350, Hunter, KTM Duke 390, GT 650) to protect against jacket zippers, belt buckles, and keys.
4. **Borewell Water & Mineral Calcification**:
   * Hyderabad apartment borewell water (TDS 600–900 ppm) etches clear coats within 30 days. Prep includes acid-free chemical mineral scale decontamination.
5. **Film Removal Reassurance**:
   * Aliphatic TPU with breathable pressure-sensitive adhesive (PSA) releases cleanly with steam after 5–10 years with zero clear coat peeling and zero glue residue.

---

## 5. Trilingual Language Lock & Voice Rules

The engine dynamically mirrors the customer's language using the first meaningful turn:

* **Tenglish (Telugu in Latin script)**: Polite, respectful everyday Telugu-English understood in Telangana and Andhra (e.g. *"Creta PPF cost entha andi?", "Kal drop-off slot chudana sir?"*). Always use respectful honorifics (*sir, andi, garu*); never use casual slang (*bro, dude, macha*).
* **Hinglish (Hindi in Latin script)**: Respectful `aap` register with natural English service loanwords (e.g. *"Creta full body PPF ₹54,999 se start hoti hai"*).
* **Indian English**: Warm, professional, concise Indian English.
* **Strict Script Rules**:
  * Mirror Latin for Latin; native Telugu/Devanagari for native script.
  * **BANNED SCRIPTS**: Kannada, Tamil, Malayalam, Gujarati, Bengali.
  * **Zero Language Leaks**: No Tanglish closings (*"Inkemaina help kavala?"*) in Hindi/English conversations; no Hindi fillers (*"ji"*, *"achha"*) in Telugu conversations.

---

## 6. Verified Studio Service Catalog & Pricing Table

> **HARD RULE**: Prices are fixed and transparent. Never negotiate, invent discounts, or promise refunds.

| Service | Segment / Scope | Verified Price |
|---|---|---|
| **Foam Car Wash & Deep Vacuum** | Single snow foam wash | **₹499** |
| **10-Car-Wash Maintenance Pass** | 10-wash package pass (saves ₹990) | **₹4,000** (₹400/wash) |
| **Ceramic Coating (9H/10H Quartz)** | Paint correction + quartz layer | **starts at ₹11,999 – ₹12,999** |
| **Graphene Coating (10H)** | High heat dissipation + mineral defense | **starts at ₹14,999** |
| **Car PPF (Full TPU Armor)** | Hatchback / Compact Sedan | **₹49,999 – ₹54,999** |
| **Car PPF (Full TPU Armor)** | Mid SUV / Compact SUV (Creta, Seltos) | **₹54,999 – ₹59,999** |
| **Car PPF (Full TPU Armor)** | Full-Size SUV / Luxury (Fortuner, BMW, Thar) | **₹59,999 – ₹69,999** |
| **Bike Fuel Tank TPU PPF** | High-impact tank wrap (RE, KTM, Duke) | **₹4,000 – ₹4,500** |
| **Bike Full Body PPF / Ceramic** | Superbike / Commuter full wrap | **starts at ₹12,000 – ₹18,000** |
| **Interior Steam Detailing** | Hot steam extraction & AC ozone sanitization | **starts at ₹1,999** |
| **Denting & Painting / Transformation** | Booth-baked OEM color-match per panel | **₹3,000 – ₹6,000 per panel** |

* **NOT Offered**: Home pickup/drop (must bring car to Karmanghat studio), mechanical engine/gearbox repairs, tyre sales, illegal window tinting.

---

## 7. Technical Infrastructure & ChatSyncs Integration

```text
Meta Instagram Comments ──┐
Direct WhatsApp Inbound  ──┼─► ChatSyncs Platform (WhatsApp API)
Website WhatsApp CTA     ──┘         │
                                     ├── AI Agent Prompt (chatsyncs/knowledge/CHATSYNCS_SYSTEM_PROMPT.md)
                                     ├── ChatSyncs Master Funnel (chatsyncs/flows/chatsyncs_master_consultative_funnel.json)
                                     ├── Native CRM (Pipeline: "PPF pipeline", Stage: "Inspection")
                                     ├── Custom Fields (vehicle_model, booking_slot, phone)
                                     ├── Google OAuth (Google Calendar 30-min slots + Sheets log)
                                     └── WhatsApp Shared Inbox Escalation (##assign_human_role##: 1)
```

### Connected ChatSyncs Environment
* **WhatsApp Number**: `+91 78936 86581`
* **Phone Number ID**: `1370965722767532`
* **Native CRM**: Pipeline `"PPF pipeline"` (ID: `5358`), Stage `"Inspection"` (ID: `32139`).
* **In-Chat Prompt Action Tags**:
  * `##save_custom_field##: vehicle_model`
  * `##save_custom_field##: service_selected`
  * `##save_custom_field##: booking_date`
  * `##save_custom_field##: booking_time`
  * `##add_label##: ppf_hot_lead`
  * `##assign_human_role##: 1` *(Hands off to live studio manager in ChatSyncs Shared Inbox)*
* **Escalations**: WhatsApp-only! Siri routes the chat to the shared inbox and dispatches an alert template to studio manager hotlines (`+91 90305 63413` / `+91 96666 65968`).

---

## 8. Key File Directory & Repository Map

| File Path | Description |
|---|---|
| [`PROJECT_CONTEXT.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/PROJECT_CONTEXT.md) | **This file** — Complete project orientation, studio facts, pricing, and operational guide. |
| [`chatsyncs/FLOW_IMPROVEMENT_LOG.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/FLOW_IMPROVEMENT_LOG.md) | **Living Status Log** — Latest test run feedback (`IMP-01`–`IMP-12`) and design preferences. |
| [`chatsyncs/flows/chatsyncs_master_consultative_funnel.json`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/chatsyncs_master_consultative_funnel.json) | Canonical 176-node consultative sales funnel for WhatsApp (`.txt` mirror used by build/audit scripts). |
| [`chatsyncs/flows/flow_contract.json`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/flows/flow_contract.json) | Custom field integer IDs (`79548`–`79552`, `79399`), allowed values, and webhook contract. |
| [`chatsyncs/knowledge/CHATSYNCS_SYSTEM_PROMPT.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/knowledge/CHATSYNCS_SYSTEM_PROMPT.md) | Master system prompt & staging whitelist for the ChatSyncs WhatsApp AI Agent. |
| [`chatsyncs/knowledge/SRI_DAZZLING_KNOWLEDGE_BASE.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/knowledge/SRI_DAZZLING_KNOWLEDGE_BASE.md) | Official studio knowledge source (PPF microns, warranties, coatings, foam wash tiers). |
| [`chatsyncs/knowledge/SALES_ENGINE_GUARDRAILS.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/knowledge/SALES_ENGINE_GUARDRAILS.md) | Tone, turnaround conditionality, and 12-objection taxonomy enforced by eval scripts. |
| [`chatsyncs/integrations/meta_comment_to_whatsapp_n8n.json`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/integrations/meta_comment_to_whatsapp_n8n.json) | Webhook bridge converting Instagram post/reel comments (*"Cost anna?", "Location?"*) into WhatsApp leads. |
| [`chatsyncs/integrations/cloudflare_flow_crypto_bridge.js`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/integrations/cloudflare_flow_crypto_bridge.js) | Cloudflare Worker decrypting Meta WhatsApp Flow Data Exchange payloads. |
| [`chatsyncs/integrations/google_apps_script_bay_locker.js`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/chatsyncs/integrations/google_apps_script_bay_locker.js) | Google Apps Script Calendar slot checker and reservation locker. |
| [`docs/architecture/CHATSYNCS_AUTOMATION_ARCHITECTURE.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/docs/architecture/CHATSYNCS_AUTOMATION_ARCHITECTURE.md) | Architecture guide for the single-channel WhatsApp + ChatSyncs CRM & Calendar setup. |
| [`prototypes/whatsapp_flows/chatsyncs_master_flow_simulator.html`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/prototypes/whatsapp_flows/chatsyncs_master_flow_simulator.html) | Local interactive WhatsApp simulator for testing the 176-node master funnel. |
| [`research/whatsapp_conversational_sales_playbook.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/research/whatsapp_conversational_sales_playbook.md) | Deep research synthesis of chat sales masterclasses (One-Breath Rule, anti-data-dumping). |
| [`research/phase1_sales_and_money_psychology_playbook.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/research/phase1_sales_and_money_psychology_playbook.md) | High-ticket sales psychology (Hormozi, Saad Sells, Dan Ariely, Rory Sutherland, Morgan Housel). |
| [`research/phase2a_regional_social_1000_report.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/research/phase2a_regional_social_1000_report.md) | Empirical analysis of 1,348 posts across r/hyderabad, r/CarsIndia, r/indianbikes. |
| [`research/phase2b_youtube_regional_report.md`](file:///c:/Users/SHAIK%20ATIF/Voice%20agent%20-%20Text/research/phase2b_youtube_regional_report.md) | Analysis of 1,916 comments on Telugu automotive YouTube channels (Repaint fallacy, Ram Koti). |

---

## 9. Guidelines for Future Sessions

When starting a conversation or task on this project:
1. **Never invent studio facts, hours, or prices**: Only use facts from Section 6.
2. **Never exceed the 35–45 word cap per chat message**: Test message lengths to guarantee mobile readability.
3. **Never reintroduce Telegram or voice rules**: The project is firmly WhatsApp & ChatSyncs text messaging.
4. **Follow the Language Lock**: If a user tests or prompts in Tenglish, respond in natural Latin Tenglish; if Hinglish, respond in Latin Hinglish; if English, respond in Indian English.
5. **Always preserve ChatSyncs native prompt action tags** (`##save_custom_field##`, `##add_label##`, `##assign_human_role##`).

