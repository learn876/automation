# ChatSyncs Native Automotive Sales & Booking Architecture
**Studio Benchmark:** the Karmanghat detailing studio (Opp. Shubham Prestige, Karmanghat, Hyderabad)  
**Channel:** WhatsApp Business Platform (ChatSyncs API + Meta Cloud API)  
**Status:** Unified Native Architecture & Model B Consultative Standard  
**Master Specification:** [`docs/architecture/MODEL_B_CONSULTATIVE_FLOW_SPECIFICATION.md`](MODEL_B_CONSULTATIVE_FLOW_SPECIFICATION.md)  

---

## 1. Architectural Overview & Migration

```text
┌─────────────────────────────────────────────────────────┐
│              INBOUND LEAD ACQUISITION                   │
│   • Meta Instagram Comments ("Cost?", "Location?")      │
│   • Direct WhatsApp Inbound ("Creta PPF cost entha?")   │
│   • Google Maps & Website Click-to-WhatsApp CTAs        │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│               CHATSYNCS WHATSAPP PLATFORM               │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │ AI Agent "Siri" (OmniDimension System Prompt)     │  │
│  │   • Gender-Neutral Greeting: "Namaste Sir/Ma'am!" │  │
│  │     (Turn 1 ONLY, strictly 0x thereafter)         │  │
│  │   • Trilingual Mirroring (Tenglish / Hinglish)    │  │
│  │   • 35–45 Word Cap (One-Breath Rule)              │  │
│  │   • Saad Sells Immediate Price-First Opener       │  │
│  │   • Hormozi 3A Local Advisory Objection Handling  │  │
│  └─────────────────────────┬─────────────────────────┘  │
│                            │                            │
│  ┌─────────────────────────▼─────────────────────────┐  │
│  │ Model B Flow Builder & Interactive UX             │  │
│  │   • Free-Text Node 21: car_model capture (79549)  │  │
│  │   • Model B Upfront Demystifier Image Card        │  │
│  │   • 3-CTA Buttons: [Full TPU PPF],                │  │
│  │     [Hybrid Front + Cera], [Explore Other Tiers]  │  │
│  │   • Node 220 Damage Photo Triage (PDR / Paint)    │  │
│  │   • Isolated 10-Car-Wash VIP Pass Track (₹4,000)  │  │
│  │   • 12-Service Unbroken PPF Convergence DAG       │  │
│  └─────────────────────────┬─────────────────────────┘  │
│                            │                            │
│  ┌─────────────────────────▼─────────────────────────┐  │
│  │ Native ChatSyncs CRM & Subscriber Manager         │  │
│  │   • Pipeline: "PPF pipeline" (Stage: Inspection)  │  │
│  │   • Custom Fields (car_model, service_selected)   │  │
│  │   • Tags / Labels (ppf_hot_lead, NEEDS_PDR_AUDIT) │  │
│  └─────────────────────────┬─────────────────────────┘  │
└────────────────────────────┼────────────────────────────┘
                             │
            ┌────────────────┴────────────────┐
            ▼                                 ▼
┌─────────────────────────┐       ┌─────────────────────────┐
│  GOOGLE CLOUD OAUTH     │       │ WHATSAPP / MANAGER ALERT│
│  • Google Calendar      │       │ • ChatSyncs Shared Inbox│
│    (Drop-off event)     │       │   (##assign_human_role##│
│  • Google Sheets        │       │ • WhatsApp / Webhook    │
│    (Real-time audit log)│       │   Studio Manager Alert  │
│  • Google Contacts      │       │   (+91 90305 63413)     │
└─────────────────────────┘       └─────────────────────────┘
```

---

## 2. Core Architectural Decisions

### A. Telegram Deprecation
* **Status**: Fully removed from active runtime.
* **Reasoning**: Detailing customers in Telangana/Andhra Pradesh convert exclusively over **WhatsApp**. Splitting infrastructure across Telegram introduced unnecessary bot polling, duplicated logic, and zero regional business adoption.
* **Archive**: Historical code backed up to `docs/archive/telegram-customer-bot.json`.

### B. ChatSyncs Native CRM
* **Status**: Replaces standalone local SQLite database tables.
* **Features**:
  * **Pipelines & Stages**: Active `"PPF pipeline"` with `"Inspection"` and deal close tracking.
  * **Custom Fields**: Captures `vehicle_model`, `service_selected`, `booking_date`, `booking_time`, and `paint_condition`.
  * **Subscriber Profile**: Automatically links repeat customer WhatsApp numbers with past services and notes (`add_subscriber_note`).

### C. Google Calendar & Sheets Integration
* **Status**: Handled via ChatSyncs' native Google OAuth integration (`learn/chatsyncs-integrations/how-to-connect-google-to-chatsyncs`).
* **Permissions Granted**:
  * Google Calendar: creates studio drop-off calendar appointments.
  * Google Sheets: appends live booking rows with full customer details for daily technician execution.
  * Google Contacts: synchronizes subscriber phone numbers into studio contacts.

### D. WhatsApp-Only Human Escalations & Studio Manager Webhooks
* When a customer requests a manager, reports an angry complaint, or submits damage photos in Node 220:
  1. Siri emits `##assign_human_role##: 1` in ChatSyncs to transfer the live chat to human agents in the **ChatSyncs Shared Inbox**.
  2. For damage triage, ChatSyncs applies the tag `NEEDS_PDR_AUDIT` and sends an automated webhook alert directly to the Studio Manager Hotline: `+91 90305 63413` / `+91 96666 65968`.
  3. The conversational flow continues qualification uninterrupted in WhatsApp without stalling for the manager.

### E. Model B: Stage 2 Upfront Demystifier Standard
* **Mechanism**: When a customer inquires about 9H Ceramic (₹11,999) or 10H Graphene (₹14,999), the bot provides transparent pricing immediately, then proactively demystifies physical protection:
  *"Most car owners ask us: 'Will Ceramic coating stop scratches and stone chips?' Would you like a quick 30-second breakdown of Ceramic vs. Graphene vs. TPU PPF before choosing?"*
* **Visual Comparison Card**: Delivers an image comparison table comparing 9H Ceramic (₹11,999), 10H Graphene (₹14,999), Full TPU PPF (₹49,999+), and Hybrid Front PPF + Ceramic (₹32,000) with 3 interactive WhatsApp CTA buttons:
  - `[Full TPU PPF]` (12 chars $\le 20$)
  - `[Hybrid Front + Cera]` (19 chars $\le 20$)
  - `[Explore Other Tiers]` (19 chars $\le 20$)
* **Eliminates Buyer Remorse**: Replaces Model A's reactive post-choice ambush (Node 83) with upfront education, boosting conversion into TPU PPF.

### F. Free-Text Car Model Capture (`car_model`)
* **Node Component**: Implemented via Rete.js v1.4.x `User Input Flow Single` (Node 21).
* **Database Binding**: Saves customer's exact input string (e.g. `Creta N-Line`, `Thar Roxx`, `Seltos`, `BMW 3-Series`) into CustomField ID `79549` (`car_model`).
* **Socket Wiring Invariant**: Connects exiting wire via `userInputFlowSingleOutputFinalReply` to prevent ChatSyncs canvas modal warning traps.

### G. Consultative Copy Invariants & Studio Advisory Posture
* **Gender-Neutral Greeting**: Respectful greeting *"Namaste Sir/Ma'am! 🙏"* is delivered in the opening turn ONLY, and strictly ZERO times thereafter to avoid robotic honorific fatigue.
* **Price Resistance Dignity**: Replaced stigmatizing buttons (`[Too High Budget]`) with `[Explore Other Tiers]` (19 chars), initiating a graceful 5-Step Value Ladder downsell.
* **Studio Advisory Tone**: Replaced aggressive sales claims (*"highway drivers immediately wrap"*) with authoritative preservation guidance (*"Our recommendation: once the panel is restored, we advise protecting high-impact zones with self-healing TPU PPF so you never have to repaint again"*).
* **Damage Photo Node 220 Triage**: Pre-triage buttons `[Dent (Paint Intact)]` (19 chars) vs `[Paint Chipped]` (13 chars). Note: `[Smooth Dent (No Crack)]` violates Meta's 20-character ceiling at 22 chars and is strictly remediated.
* **Isolated Car Wash VIP Pass Track**: Clean focus on the 10-Car-Wash VIP Pass (₹4,000, saves ₹990) without premature high-ticket PPF pitching.
* **12-Service Unbroken PPF DAG**: All 12 studio services have fully connected branches guiding toward Full TPU PPF (see `docs/architecture/MODEL_B_CONSULTATIVE_FLOW_SPECIFICATION.md`).

---

## 3. In-Chat Sales Flow Integration

1. **Inbound Trigger & Greeting**: Customer types *"Creta PPF cost entha bro"* or asks about detailing services. Siri opens with *"Namaste Sir/Ma'am! 🙏"* (Turn 1 only).
2. **Immediate Price Opener**: Siri quotes transparent pricing (₹54,999–₹59,999 for Mid-SUV PPF, or ₹11,999 for Ceramic) followed by 1 diagnostic question (driving pattern / vehicle model).
3. **Stage 2 Capture & Model B Demystifier**:
   - For Ceramic/Graphene: Siri deploys Model B Upfront Demystifier with the visual comparison table image card and 3 CTA buttons (`[Full TPU PPF]`, `[Hybrid Front + Cera]`, `[Explore Other Tiers]`).
   - For PPF: Node 21 captures exact vehicle model string into `car_model` (ID `79549`).
   - For Scratches/Dents: Node 220 triage directs to `[Dent (Paint Intact)]` or `[Paint Chipped]`, tags `NEEDS_PDR_AUDIT`, alerts manager, and continues in-chat qualification.
   - For Wash: Node 50 offers ₹499 wash and isolated 10-Car-Wash VIP Pass (₹4,000) with ₹0 courtesy paint health check.
4. **Authoritative Studio Advisory**: Siri resolves objections via factory paint physics (90–110µ original clear coat vs >160µ repainted Spinny penalty; 600–900 TDS borewell mineral defense; 43°C TPU sunlight self-healing).
5. **Drop-Off Scheduling**:
   - Paces customer into morning (10:00 AM) or afternoon (02:30 PM) studio bay inspection slots.
   - Issues 100% native WhatsApp booking pass `#VIP-INSPECTION-KGH`.
   - Google Apps Script locker webhook records reservation in Google Calendar and Google Sheets.
6. **Closing**: Delivers Karmanghat studio address, landmark (Opp. Shubham Prestige), and direct Google Maps GPS pin. Detailed flow diagrams and node schemas are maintained in [`docs/architecture/MODEL_B_CONSULTATIVE_FLOW_SPECIFICATION.md`](MODEL_B_CONSULTATIVE_FLOW_SPECIFICATION.md).

