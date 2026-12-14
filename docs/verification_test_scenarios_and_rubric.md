# Verification Test Scenarios & Deterministic Evaluation Rubric
## High-Converting WhatsApp Sales Funnel Verification Suite for Automotive Detailing Studios in Hyderabad

**Document Reference**: `docs/verification_test_scenarios_and_rubric.md`  
**Milestone**: M4 — Verification Suite, Test Scenarios & Evaluation Rubric  
**Target Studio**: the Karmanghat detailing studio (Karmanghat, Hyderabad – 500079)  
**Governing Channels**: WhatsApp Cloud API (Meta Graph API v21.0+) via ChatSyncs / xitFB (Rete.js v1.4.x)  
**Authoring Standard**: Genuine Implementation (Gravitas & Teamwork Framework)  
**Cross-References**:
- Knowledge Base: `docs/sales_psychology_knowledge_base.md` (M1)
- Strategic Challenges: `docs/strategic_challenges_and_mitigations.md` (M1)
- Council Debrief: `docs/roast_room_council_debrief.md` (M2)
- Funnel Architecture: `docs/chatbot_funnel_architecture_specification.md` (M3)
- Gap Analysis: `docs/chatsyncs_gap_analysis.md` (M3)

---

## Table of Contents
1. [Executive Summary & Verification Framework](#1-executive-summary--verification-framework)
   - 1.1 [Purpose & Scope](#11-purpose--scope)
   - 1.2 [Verification Methodology & Architectural Alignment](#12-verification-methodology--architectural-alignment)
   - 1.3 [The 8-Gate Quality Architecture](#13-the-8-gate-quality-architecture)
2. [Authentic Hyderabad Buyer Persona Test Scenarios](#2-authentic-hyderabad-buyer-persona-test-scenarios)
   - 2.1 [Scenario 1: Price-Sensitive Skeptic (Maruti Baleno / Karmanghat)](#21-scenario-1-price-sensitive-skeptic-maruti-baleno--karmanghat)
   - 2.2 [Scenario 2: High-Net-Worth New Car Enthusiast (BMW 330i / Jubilee Hills & Kokapet)](#22-scenario-2-high-net-worth-new-car-enthusiast-bmw-330i--jubilee-hills--kokapet)
   - 2.3 [Scenario 3: Skeptical Comparison Shopper (Hyundai Creta / Cyberabad & Kondapur)](#23-scenario-3-skeptical-comparison-shopper-hyundai-creta--cyberabad--kondapur)
   - 2.4 [Scenario 4: Urgent Scratch & Dent Lead (Mahindra Thar / Gachibowli & Madhapur)](#24-scenario-4-urgent-scratch--dent-lead-mahindra-thar--gachibowli--madhapur)
   - 2.5 [Scenario 5: Indecisive Browser / Resale Protector (Kia Seltos / Kukatpally & Miyapur)](#25-scenario-5-indecisive-browser--resale-protector-kia-seltos--kukatpally--miyapur)
   - 2.6 [Scenario 6: Multi-Car Fleet Owner (Toyota Fortuner + Innova Hycross / Banjara Hills)](#26-scenario-6-multi-car-fleet-owner-toyota-fortuner--innova-hycross--banjara-hills)
3. [Deterministic 8-Gate Evaluation Rubric (G1 to G8)](#3-deterministic-8-gate-evaluation-rubric-g1-to-g8)
   - 3.1 [Gate G1: Strict Word Count Limit (The One-Breath Rule)](#31-gate-g1-strict-word-count-limit-the-one-breath-rule)
   - 3.2 [Gate G2: Single Question Constraint (Calibrated Momentum)](#32-gate-g2-single-question-constraint-calibrated-momentum)
   - 3.3 [Gate G3: Professional South Indian English Honorifics & Anti-Slang](#33-gate-g3-professional-south-indian-english-honorifics--anti-slang)
   - 3.4 [Gate G4: Plain Language Technical Translation](#34-gate-g4-plain-language-technical-translation)
   - 3.5 [Gate G5: Inspection-Conditioned Turnaround & Scope](#35-gate-g5-inspection-conditioned-turnaround--scope)
   - 3.6 [Gate G6: Zero Unauthorized Freebies](#36-gate-g6-zero-unauthorized-freebies)
   - 3.7 [Gate G7: 100% Native In-Chat Slot Booking](#37-gate-g7-100-native-in-chat-slot-booking)
   - 3.8 [Gate G8: Meta Cloud API Threshold Strict Parity](#38-gate-g8-meta-cloud-api-threshold-strict-parity)
4. [CustomField State Tracking & Database Schema Mapping](#4-customfield-state-tracking--database-schema-mapping)
5. [Automated Verification Harness & Continuous Integration Protocol](#5-automated-verification-harness--continuous-integration-protocol)

---

## 1. Executive Summary & Verification Framework

### 1.1 Purpose & Scope
This specification establishes the authoritative testing, benchmarking, and verification standard for conversational sales engines operating in the Hyderabad automotive detailing sector. Automotive detailing is characterized by high price resistance (PPF packages ranging from ₹49,999 to ₹1,45,000), severe information asymmetry (unregulated roadside sticker shops in Ram Koti pitching cheap ₹18,000 PVC sign vinyl as "PPF"), and significant digital drop-off rates when chatbots attempt premature high-ticket closes or send unguided 15MB PDF catalog brochures.

To solve this, Milestone M4 delivers:
1. **6 Turn-by-Turn Buyer Persona Test Scenarios** representing realistic customer journeys across Hyderabad's key residential, IT corridor, and commercial catchments (Karmanghat, Jubilee Hills, Cyberabad, Gachibowli, Kukatpally, and Banjara Hills).
2. **Deterministic 8-Gate Evaluation Rubric (G1 to G8)** defining programmatic boundaries for word count, single-question discovery, honorific etiquette, technical translation, turnaround conditionality, giveaway governance, native in-chat booking, and Meta WhatsApp Cloud API limits.
3. **Automated Continuous Verification Suite (`chatsyncs/scripts/eval_m4_scenarios_and_rubric.py`)** guaranteeing zero regression across conversational turns, button lengths, and database field mappings.

### 1.2 Verification Methodology & Architectural Alignment
The verification framework enforces complete architectural compatibility between:
- **Sales Psychology**: Alex Hormozi's Value Equation and 3A objection loops (Acknowledge, Align, Advance), Chris Voss's tactical empathy and accusation audits, Robert Cialdini's reciprocity via the ₹0 Studio Paint Health Audit, and Jordan Belfort's Straight Line action thresholds.
- **Rete.js v1.4.x Engine (`xitFB@0.0.1`)**: Directed Acyclic Graph (DAG) state transitions, 4-tuple CustomField database bindings (`customFieldIndex`, `customFieldIndexTitle`, `customFieldId`, `customFieldSelectedOptionText`), and symmetrical bidirectional socket connections.
- **Meta Cloud API Standards (v21.0+)**: Strict string boundary limits preventing silent message rejections (`HTTP 400 Bad Request`), complete avoidance of external webview links (`calendar.google.com/render?...`), and native WhatsApp interactive quick-replies.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        THE M4 VERIFICATION ARCHITECTURE PIPELINE                       │
├──────────────────────────┬─────────────────────────────┬───────────────────────────────┤
│ Conversational Persona   │ Deterministic Gate Engine   │ Physical Studio Conversion    │
├──────────────────────────┼─────────────────────────────┼───────────────────────────────┤
│ • Inbound Lead Trigger   │ [G1] Word Count <= 45 words │ • WhatsApp Pre-Agreement      │
│ • Intent Classification  │ [G2] Exactly 1 '?' per turn │ • Background Calendar Webhook │
│ • 3A Objection Loop      │ [G3] Respectful Honorifics  │ • Cleanroom Bay Reserved      │
│ • Downsell/Upsell Path   │ [G4] Plain Language Benefit │ • Digital Passcode Issued     │
│ • CustomField 4-Tuple    │ [G5] Inspection Condition   │   (#VIP-INSPECTION-KGH)       │
│ • Native Slot Selection  │ [G6] Zero Illegal Freebies  │ • ₹0 Paint Health Audit Bay   │
│                          │ [G7] 100% Native WhatsApp   │   Demonstration               │
│                          │ [G8] Meta Button <= 20 char │                               │
└──────────────────────────┴─────────────────────────────┴───────────────────────────────┘
```

### 1.3 The 8-Gate Quality Architecture
Every outbound conversational bubble produced by the studio chatbot must pass 8 deterministic filters before delivery to the customer's WhatsApp interface:

```
┌──────┬────────────────────────────────────┬───────────────────────────────────────────────────────┐
│ Gate │ Standard                           │ Pass Boundary Criteria                                │
├──────┼────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ G1   │ Strict Word Count (One-Breath)     │ Every bot message strictly <= 45 words (target 35-43) │
│ G2   │ Single Question Discovery          │ Exactly ONE question mark ('?') per turn              │
│ G3   │ South Indian English Respect       │ Professional honorifics (Sir/Ma'am/Namaste), zero     │
│      │                                    │ informal slang (bro, bhai, yaar, macha, dude, boss)   │
│ G4   │ Plain Language Technical Benefit   │ Technical terms (TPU, TDS, Micron, PDR, Ceramic)      │
│      │                                    │ translated into everyday physical consumer benefits   │
│ G5   │ Turnaround Time Conditionality     │ Vehicle delivery timeline explicitly conditioned on   │
│      │                                    │ in-person bay paint inspection                        │
│ G6   │ Zero Unauthorized Freebies         │ Only authorized value additions (₹0 Studio Paint      │
│      │                                    │ Audit, pre-budgeted Hormozi companion, VIP pass)      │
│ G7   │ 100% Native In-Chat Slot Booking   │ Booking completed inside WhatsApp, zero external URLs │
│ G8   │ Meta Cloud API String Parity       │ Buttons <= 20 chars, Body <= 1024 chars, Rows <= 24 c  │
└──────┴────────────────────────────────────┴───────────────────────────────────────────────────────┘
```

---

## 2. Authentic Hyderabad Buyer Persona Test Scenarios

### 2.1 Scenario 1: Price-Sensitive Skeptic (Maruti Baleno / Karmanghat)

#### Persona Profile & Context
- **Customer Identity**: Rajesh V., IT commuter residing in Dilsukhnagar / Karmanghat.
- **Vehicle**: Maruti Suzuki Baleno Alpha (Arctic White, 2023).
- **Micro-Market Catchment**: Karmanghat / Dilsukhnagar (dense middle-class commuter zone; high price sensitivity; heavily influenced by roadside Ram Koti accessories market).
- **Lead Inbound Intent**: `PRICE_CHECKING_CURIOSITY` transitioning to `SWIRL_MARK_AGING_RESTORATION`.
- **Pain Points**: Daily open street parking, minor bumper scuffs, aggressive skepticism of premium pricing, fear of overpaying for "just plastic sticker sheet".
- **Price Resistance Benchmark**: Quoting ₹15,000–₹18,000 roadside shops in Ram Koti for "full car lamination".
- **Target Qualification Pathway**: Qualified out of full Aliphatic TPU PPF (₹49,999) without losing lead; downselled through 5-Step Value Ladder to Tier 2 High-Impact Front Armor (₹25,000) or Tier 3 10H Graphene Ceramic (₹14,999), bridged via the complimentary ₹0 Studio Paint Health Audit.

#### Turn-by-Turn Conversational Interaction

##### Turn 1.1: Inbound Price Inquiry & Price-First Anchor
- **User**: *"How much for full car PPF? Ram Koti shop is giving for 18k."*
- **Bot**: *"Namaste Sir! 🙏 Foam wash starts at ₹499, Ceramic at ₹11,999, and self-healing Aliphatic TPU PPF starts at ₹49,999. Roadside ₹18k wraps use cheap PVC signboard vinyl. Which car model and manufacturing year do you drive?"*
- **Turn Metrics**:
  - Word Count: 36 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Namaste Sir!" (G3 Pass)
  - Plain Language Jargon: Self-healing Aliphatic TPU / PVC vinyl contrast (G4 Pass)
- **Interactive Buttons**:
  - `[Baleno / Swift]` (15 chars, G8 Pass)
  - `[Other Hatchback]` (16 chars, G8 Pass)
  - `[PVC vs TPU Video]` (16 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_selected`: `"Paint Protection PPF"` (DB ID: `79548`)
  - `vehicle_segment`: `"Hatch / Sedan"` (DB ID: `79549`)
  - `lead_stage`: `"INTENT_DISCOVERY"`
- **Milestone**: Transparent price anchor delivered; user disarmed from spreadsheet shopping.

##### Turn 1.2: Objection Handling (Ram Koti PVC vs Optical Aliphatic TPU)
- **User**: *"Baleno 2023. But why pay 50k when Ram Koti does full lamination for 18k?"*
- **Bot**: *"I completely understand your point, Sir! ₹18,000 sounds tempting. But PVC vinyl yellows and cracks under Hyderabad's 43°C heat within 90 days, tearing factory paint on removal. Our optical TPU self-heals scratches in sunlight. Would you like to keep your factory paint safe?"*
- **Turn Metrics**:
  - Word Count: 43 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: Thermal degradation of PVC vs self-healing TPU in sunlight (G4 Pass)
- **Interactive Buttons**:
  - `[Keep Factory Paint]` (18 chars, G8 Pass)
  - `[See PVC Damage Clip]` (19 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"DIAGNOSTIC_TRIAGE"`
- **3A Loop Architecture**:
  - *Acknowledge*: "I completely understand your point, Sir! ₹18,000 sounds tempting."
  - *Align*: Validates customer's price consciousness without attacking competitor.
  - *Advance*: Introduces 43°C thermal yellowing and paint tear risk; ends with "Would you like to keep your factory paint safe?"

##### Turn 1.3: Downsell Ladder Activation (Tier 1 PPF to Tier 2/3 Protection)
- **User**: *"Still 50k is too high for Baleno. Don't want to spend that much on PPF."*
- **Bot**: *"I respect that completely, Sir! For Baleno, our High-Impact Front Armor is just ₹25,000, or our 5-Year 10H Graphene Ceramic is ₹14,999 for full water-beading shine. Would you prefer front rock-chip armor or full-body graphene protection?"*
- **Turn Metrics**:
  - Word Count: 36 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: Front rock-chip armor and water-beading shine (G4 Pass)
- **Interactive Buttons**:
  - `[Front Armor ₹25k]` (17 chars, G8 Pass)
  - `[Graphene ₹14,999]` (17 chars, G8 Pass)
  - `[Book ₹0 Audit]` (14 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_package_tier`: `"10H Graphene Matrix"` (DB ID: `79551`)
  - `lead_stage`: `"VALUE_REFRAMING"`
- **Milestone**: Trap 5 (All-or-Nothing Impasse) eliminated; customer retained on premium ladder.

##### Turn 1.4: Deadlock Resolution & Physical Bridge Close (₹0 Paint Health Audit)
- **User**: *"Graphene sounds okay, but I need to see the studio first before paying."*
- **Bot**: *"That is the best way, Sir! Let us not make any financial commitment today. Drop by our Karmanghat studio for a complimentary 15-minute Paint Health Audit on our digital gauge. Would tomorrow at 10:00 AM or 11:30 AM work for you?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Authorized Freebie: ₹0 Studio Paint Health Audit on digital gauge (G6 Pass)
- **Interactive Buttons**:
  - `[Tomorrow 10:00 AM]` (17 chars, G8 Pass)
  - `[Tomorrow 11:30 AM]` (17 chars, G8 Pass)
  - `[Saturday 10:00 AM]` (17 chars, G8 Pass)
- **CustomField State Updates**:
  - `preferred_appointment_date`: `"Tomorrow 10:00 AM"` (DB ID: `79399`)
  - `lead_stage`: `"PACKAGE_SELECTION"`
- **Milestone**: Trap 4 (Premature Financial Close) bypassed; digital-to-physical bridge established.

##### Turn 1.5: 100% Native In-WhatsApp Slot Reservation Pass
- **User**: *"Tomorrow 10:00 AM is fine."*
- **Bot**: *"Confirmed, Sir! Your climate bay is locked for tomorrow 10:00 AM under booking pass #VIP-INSPECTION-KGH. Our technician will assess your Baleno's clear coat under studio LED lights with zero obligation. Shall I send Google Maps studio directions?"*
- **Turn Metrics**:
  - Word Count: 37 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Native Booking: Internal booking passcode `#VIP-INSPECTION-KGH`, zero webview links (G7 Pass)
- **Interactive Buttons**:
  - `[Send Location Map]` (17 chars, G8 Pass)
  - `[Reschedule Slot]` (16 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"SLOT_RESERVED"`
  - `chat_labels`: `473660` (Slot Requested)
- **Milestone**: Slot reserved; lead converted to verified studio footfall.

---

### 2.2 Scenario 2: High-Net-Worth New Car Enthusiast (BMW 330i / Jubilee Hills & Kokapet)

#### Persona Profile & Context
- **Customer Identity**: Vikramaditya R., Senior Tech Executive / Startup Founder residing in Kokapet.
- **Vehicle**: BMW 330i Gran Limousine M Sport (Portimao Blue, Brand New Delivery).
- **Micro-Market Catchment**: Kokapet / Jubilee Hills / Financial District (affluent tech corridor; commutes daily via 120 km/h Outer Ring Road; resides in villa community with 700+ TDS borewell water).
- **Lead Inbound Intent**: `NEW_CAR_DELIVERY_PROTECTION`.
- **Pain Points**: Fear of Outer Ring Road gravel chips ruining pristine factory paint within first week; heavy mineral water spotting from Kokapet groundwater; desires top-tier cleanroom standards and genuine warranty.
- **Price Sensitivity**: Low; values cleanroom discipline, optical clarity, certified installer credentials, and white-glove warranty coverage.
- **Target Qualification Pathway**: Anchor to Luxury Ultra TPU 10-mil / 8-Year Ceramic TPU (₹1,35,000), execute Hormozi companion upsell (+₹2,499 Deep Interior Steam Spa with leather nourishment), lock Dan Martell 10:00 AM cleanroom bay slot.

#### Turn-by-Turn Conversational Interaction

##### Turn 2.1: Inbound New Car Protection & High-Ticket Anchor
- **User**: *"Taking delivery of my new BMW 330i tomorrow from KUN Exclusive. Want best PPF before driving on ORR."*
- **Bot**: *"Congratulations on your new BMW 330i, Sir! 🎉 Driving on the Outer Ring Road at 120 km/h causes instant gravel rock chips. We install optical 10-mil Aliphatic TPU that self-heals in sunlight. Would you prefer our 5-year or 8-year self-healing warranty package?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: 10-mil Aliphatic TPU that self-heals gravel rock chips in sunlight (G4 Pass)
- **Interactive Buttons**:
  - `[5-Year TPU Package]` (18 chars, G8 Pass)
  - `[8-Year Ceramic TPU]` (19 chars, G8 Pass)
  - `[View Bay Specs]` (15 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_selected`: `"Paint Protection PPF"` (DB ID: `79548`)
  - `vehicle_segment`: `"Luxury / Large SUV"` (DB ID: `79549`)
  - `inbound_intent`: `"NEW_CAR_DELIVERY_PROTECTION"`
  - `lead_stage`: `"INTENT_DISCOVERY"`
- **Milestone**: High-ticket anchor established; ORR regional gravel threat framed.

##### Turn 2.2: Technical Inquiry on High TDS Water Spotting & Gravel Defense
- **User**: *"I live in Kokapet where borewell water is harsh. Will this stop water marks and stone chips?"*
- **Bot**: *"Excellent question, Sir! Kokapet borewell water has 700+ TDS minerals, while ORR gravel strikes at high speeds. Our 8-year Ceramic TPU combines an elastomeric stone shield with a hydrophobic ceramic topcoat that repels hard water. Shall I lock the 8-year ceramic armor package?"*
- **Turn Metrics**:
  - Word Count: 43 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: 700+ TDS minerals and hydrophobic ceramic topcoat repelling hard water (G4 Pass)
- **Interactive Buttons**:
  - `[Lock 8-Yr Ceramic]` (18 chars, G8 Pass)
  - `[Compare 5-Yr TPU]` (16 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_package_tier`: `"8-Year Ceramic TPU"` (DB ID: `79551`)
  - `lead_stage`: `"DIAGNOSTIC_TRIAGE"`
- **Milestone**: Environmental stressor (Kokapet TDS + ORR gravel) aligned with 8-year ceramic TPU package.

##### Turn 2.3: Hormozi Companion Upsell (+₹2,499 Deep Interior Steam Spa)
- **User**: *"Yes, 8-year ceramic TPU sounds right for the 330i. What about the leather interior?"*
- **Bot**: *"Your Cognac leather deserves matching care, Sir! When reserving your full PPF today, you can add our Deep Interior Steam Spa with German leather conditioner for just +₹2,499 instead of standard ₹6,000. Would you like to include this companion interior protection?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Hormozi Companion Upsell: Pre-budgeted +₹2,499 interior steam spa solving the Next Logical Problem (G6 Pass)
- **Interactive Buttons**:
  - `[Add Steam Spa +₹2499]` (20 chars, G8 Pass)
  - `[PPF Only]` (10 chars, G8 Pass)
- **CustomField State Updates**:
  - `upsell_service`: `"Steam Detailing Spa"` (DB ID: `79552`)
  - `lead_stage`: `"VALUE_REFRAMING"`
- **Milestone**: Companion bundle locked prior to studio arrival (Zero-Ambush In-Bay Protocol).

##### Turn 2.4: Turnaround Time Conditionality & Cleanroom Capacity Pacing
- **User**: *"Add the interior spa. How long will the entire job take? Can I get it same day?"*
- **Bot**: *"Full self-healing TPU wrap requires meticulous 3-stage decontamination and infrared curing, Sir. Exact turnaround is 36 to 48 hours, confirmed only after in-person bay inspection. To ensure zero dust, our master technician takes morning drop-offs. Would tomorrow at 10:00 AM suit your delivery schedule?"*
- **Turn Metrics**:
  - Word Count: 44 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Conditioned Turnaround: Turnaround timeline explicitly confirmed only after in-person bay inspection (G5 Pass)
- **Interactive Buttons**:
  - `[Tomorrow 10:00 AM]` (17 chars, G8 Pass)
  - `[Tomorrow 10:45 AM]` (17 chars, G8 Pass)
- **CustomField State Updates**:
  - `preferred_appointment_date`: `"Tomorrow 10:00 AM"` (DB ID: `79399`)
  - `lead_stage`: `"PACKAGE_SELECTION"`
- **Milestone**: Dan Martell 3-slot morning cleanroom capacity discipline enforced.

##### Turn 2.5: Native WhatsApp VIP Bay Locker Pass Confirmation
- **User**: *"Tomorrow 10:00 AM right after showroom delivery."*
- **Bot**: *"Splendid, Sir! VIP Bay 1 is reserved for your BMW 330i tomorrow at 10:00 AM under booking pass #VIP-INSPECTION-KGH. We have allocated our senior installer and climate-controlled cleanroom. May I share the pre-checkin checklist for showroom delivery?"*
- **Turn Metrics**:
  - Word Count: 37 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Native Booking: Priority bay passcode `#VIP-INSPECTION-KGH`, zero external browser redirects (G7 Pass)
- **Interactive Buttons**:
  - `[Send Checklist]` (15 chars, G8 Pass)
  - `[Studio Directions]` (18 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"SLOT_RESERVED"`
  - `chat_labels`: `473660` (Slot Requested)
- **Milestone**: ₹1,37,499 luxury package + companion upsell locked; cleanroom bay scheduled.

---

### 2.3 Scenario 3: Skeptical Comparison Shopper (Hyundai Creta / Cyberabad & Kondapur)

#### Persona Profile & Context
- **Customer Identity**: Sandeep M., Tech Lead at Google / Hitec City residing in Kondapur.
- **Vehicle**: Hyundai Creta SX(O) (Titan Grey, 2023, 1-year daily driven).
- **Micro-Market Catchment**: Cyberabad / Kondapur (analytical tech hub; compares 4-5 vendor quotes via spreadsheets; aggressive resistance to marketing fluff; demands instant PDF price catalogs).
- **Lead Inbound Intent**: `PRICE_CHECKING_CURIOSITY`.
- **Pain Points**: Demands full PDF price catalog upfront without revealing car details; fears bait-and-switch pricing; analytical mindset looking for technical consistency.
- **Price Sensitivity**: Medium; willing to pay for value but fiercely guards against opaque detailing markups.
- **Target Qualification Pathway**: Disarm via Price-First Progressive Reveal (<45 words); execute Chris Voss Accusation Audit ("You probably feel we are dodging..."); educate on 9H Ceramic (₹16,999) vs 5-Year TPU PPF (₹55,000); bridge to ₹0 Paint Health Audit.

#### Turn-by-Turn Conversational Interaction

##### Turn 3.1: Inbound PDF Catalog Demand & Price-First Progressive Reveal
- **User**: *"Send complete PDF price list with all package rates for Creta. Don't call me."*
- **Bot**: *"Namaste Sir! 🙏 Studio foam wash is ₹499, 9H Ceramic starts at ₹11,999, and self-healing Aliphatic TPU PPF starts at ₹49,999 with 5-year warranty. To share the exact options tailored to your Creta, is your vehicle brand new or daily driven?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Namaste Sir!" (G3 Pass)
  - Price-First Reveal: Eliminates Trap 3 (Data Dump Trap) by giving prices upfront (G1 Pass)
- **Interactive Buttons**:
  - `[Brand New Creta]` (16 chars, G8 Pass)
  - `[Daily Driven (6m+)]` (19 chars, G8 Pass)
- **CustomField State Updates**:
  - `vehicle_segment`: `"Mid-SUV"` (DB ID: `79549`)
  - `inbound_intent`: `"PRICE_CHECKING_CURIOSITY"`
  - `lead_stage`: `"INTENT_DISCOVERY"`
- **Milestone**: Customer resistance lowered through transparent price disclosure.

##### Turn 3.2: Chris Voss Accusation Audit & Tactical Empathy
- **User**: *"Daily driven 1 year. Why can't you just send a PDF brochure like other studios?"*
- **Bot**: *"You probably feel we are dodging your request to push a sales call, Sir! PDF catalogs list confusing jargon without context. We prefer giving honest, transparent pricing based on real paint condition. May I share our 2 most popular Creta packages?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Voss Accusation Audit: Directly labels prospect's unspoken cynicism ("dodging your request to push a sales call") (G3 Pass)
- **Interactive Buttons**:
  - `[Show Creta Packages]` (19 chars, G8 Pass)
  - `[Send Quick PDF]` (15 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"DIAGNOSTIC_TRIAGE"`
- **Milestone**: Skeptical tension defused; permission gained to present consultative packages.

##### Turn 3.3: Consultative Package Contrast (9H Ceramic vs 5-Year TPU PPF)
- **User**: *"Okay, tell me the 2 packages."*
- **Bot**: *"For your Creta, Sir: Option 1 is 9H Quartz Ceramic at ₹16,999 for deep gloss and borewell water beading. Option 2 is 5-Year Self-Healing TPU PPF at ₹55,000 for physical rock-chip armor. Which level of protection aligns better with your budget?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: 9H Ceramic for gloss/water-beading vs TPU PPF for rock-chip armor (G4 Pass)
- **Interactive Buttons**:
  - `[Ceramic ₹16,999]` (16 chars, G8 Pass)
  - `[TPU PPF ₹55,000]` (16 chars, G8 Pass)
  - `[Compare Both in Bay]` (19 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_package_tier`: `"5-Year Self-Healing"` (DB ID: `79551`)
  - `lead_stage`: `"VALUE_REFRAMING"`
- **Milestone**: Clear binary choice presented without confusing 20-row tables.

##### Turn 3.4: Paint Condition Diagnostic & Inspection Conditionality
- **User**: *"Creta already has some minor scratches. Will PPF cover them or do I need repainting?"*
- **Bot**: *"PPF should never be applied over scratches, Sir! We perform 3-stage rotary correction to remove 90% of swirl marks before film installation, confirmed only after in-person bay inspection. Shall I book your ₹0 paint inspection to measure clear coat depth?"*
- **Turn Metrics**:
  - Word Count: 40 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Turnaround & Scope Condition: Scope and swirl removal confirmed only after in-person bay inspection (G5 Pass)
  - Authorized Freebie: ₹0 Paint Health Audit (G6 Pass)
- **Interactive Buttons**:
  - `[Book ₹0 Audit]` (14 chars, G8 Pass)
  - `[Ask Question]` (13 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_selected`: `"Paint Protection PPF"` (DB ID: `79548`)
  - `lead_stage`: `"PACKAGE_SELECTION"`
- **Milestone**: Misconception corrected; client directed toward diagnostic evaluation.

##### Turn 3.5: 100% Native In-Chat Slot Booking Pass
- **User**: *"Sure, let's do the paint inspection this Saturday morning."*
- **Bot**: *"Excellent choice, Sir! Your Creta is scheduled for Saturday at 10:00 AM under priority pass #VIP-INSPECTION-KGH at our Karmanghat cleanroom bay. Our technician will measure paint thickness with our digital gauge at zero cost. Shall I pin our location?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Native Booking: In-chat priority pass `#VIP-INSPECTION-KGH` issued without external URLs (G7 Pass)
- **Interactive Buttons**:
  - `[Send Location Pin]` (17 chars, G8 Pass)
  - `[View Studio Video]` (18 chars, G8 Pass)
- **CustomField State Updates**:
  - `preferred_appointment_date`: `"This Saturday 10:00 AM"` (DB ID: `79399`)
  - `lead_stage`: `"SLOT_RESERVED"`
  - `chat_labels`: `473660` (Slot Requested)
- **Milestone**: Skeptical spreadsheet shopper converted into an in-person diagnostic appointment.

---

### 2.4 Scenario 4: Urgent Scratch & Dent Lead (Mahindra Thar / Gachibowli & Madhapur)

#### Persona Profile & Context
- **Customer Identity**: Akhil K., Weekend off-roader & IT Entrepreneur residing in Madhapur / Gachibowli.
- **Vehicle**: Mahindra Thar 4x4 (Napoli Black, 2022).
- **Micro-Market Catchment**: Gachibowli / Madhapur (enthusiast SUV market; tight commercial parking garages; off-road trail scrapes).
- **Lead Inbound Intent**: `ACCIDENTAL_SCRATCH_SPOT_REPAIR`.
- **Pain Points**: Scraped passenger door against concrete pillar in basement parking; distressed; assuming door requires expensive complete repainting at showroom; worried about color mismatch.
- **Price Sensitivity**: Moderate; willing to pay for flawless repair, but terrified of showroom repaint devaluing vehicle.
- **Target Qualification Pathway**: Request clear daylight photo; educate on Paintless Dent Removal (PDR) + spot multi-stage compounding vs panel repainting; condition turnaround on bay inspection; book morning assessment pass `#VIP-INSPECTION-KGH`.

#### Turn-by-Turn Conversational Interaction

##### Turn 4.1: Inbound Distress & Photo Upload Solicitation
- **User**: *"Scratched my Thar passenger door against a parking pillar. Need quote to repaint the door immediately."*
- **Bot**: *"Ouch, that hurts, Sir! Before repainting, we always inspect whether the factory clear coat can be saved. Repainting cuts resale value on digital paint meters. Could you snap a clear close-up photo of the door scratch in daylight so we can assess depth?"*
- **Turn Metrics**:
  - Word Count: 43 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Tactical Empathy: Voss emotional labeling and pain validation (G3 Pass)
- **Interactive Buttons**:
  - `[Take & Send Photo]` (18 chars, G8 Pass)
  - `[Visit Bay Directly]` (19 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_selected`: `"Dent Repair & Paint"` (DB ID: `79548`)
  - `vehicle_segment`: `"Mid-SUV"` (DB ID: `79549`)
  - `inbound_intent`: `"ACCIDENTAL_SCRATCH_SPOT_REPAIR"`
  - `lead_stage`: `"INTENT_DISCOVERY"`
- **Milestone**: Customer calmed; digital photo diagnostics initiated.

##### Turn 4.2: Photo Triage & PDR / Spot Correction Framing
- **User**: *"[Sends photo] Here is the photo. Scratch looks deep, white line showing."*
- **Bot**: *"Thank you for the photo, Sir! The white mark is clear coat transfer. Using Paintless Dent Removal and spot multi-stage compounding, we can often restore 85% to 90% without repainting the panel. Spot restoration is ₹4,500–₹6,500. Would you prefer saving your original factory paint?"*
- **Turn Metrics**:
  - Word Count: 44 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: Clear coat transfer, Paintless Dent Removal (PDR), and spot compounding explained (G4 Pass)
- **Interactive Buttons**:
  - `[Save Factory Paint]` (18 chars, G8 Pass)
  - `[Repaint Panel]` (14 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_package_tier`: `"Spot Repair & PDR"` (DB ID: `79551`)
  - `lead_stage`: `"DIAGNOSTIC_TRIAGE"`
- **Milestone**: Showroom repaint fallacy averted; factory clear coat preservation prioritized.

##### Turn 4.3: Turnaround Time Conditionality & Studio Assessment
- **User**: *"Definitely want to save original paint. How long does the spot repair take?"*
- **Bot**: *"Spot correction typically takes 3 to 5 hours, Sir. However, exact repair timeline and clear coat depth are confirmed only after in-person bay inspection under our daylight LED lamps. Could you bring your Thar in tomorrow morning at 10:45 AM for assessment?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Turnaround Conditionality: Timeline explicitly confirmed only after in-person bay inspection (G5 Pass)
- **Interactive Buttons**:
  - `[Tomorrow 10:45 AM]` (17 chars, G8 Pass)
  - `[Tomorrow 11:30 AM]` (17 chars, G8 Pass)
- **CustomField State Updates**:
  - `preferred_appointment_date`: `"Tomorrow 10:45 AM"` (DB ID: `79399`)
  - `lead_stage`: `"VALUE_REFRAMING"`
- **Milestone**: Dan Martell morning capacity slot paced (10:45 AM).

##### Turn 4.4: Companion Protective Downsell / Add-On Pitch
- **User**: *"Tomorrow 10:45 AM works. Can you protect that door afterwards so it doesn't happen again?"*
- **Bot**: *"Smart thinking, Sir! Once corrected, we can apply an Aliphatic TPU door cup and edge guard or full door armor to shield against future trail scrapes. We will demonstrate both options during your audit. Shall I lock your inspection pass #VIP-INSPECTION-KGH now?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Companion Add-on: Pre-budgeted TPU edge/cup armor solving the recurring scratch hazard (G4 Pass)
- **Interactive Buttons**:
  - `[Lock VIP Pass]` (13 chars, G8 Pass)
  - `[Modify Time]` (12 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"PACKAGE_SELECTION"`
- **Milestone**: Reactive scratch inquiry converted into proactive protective PPF lead.

##### Turn 4.5: Native WhatsApp Booking Pass Confirmation
- **User**: *"Yes, lock the VIP pass."*
- **Bot**: *"You are all set, Sir! Priority bay slot confirmed for tomorrow at 10:45 AM under pass #VIP-INSPECTION-KGH at our Karmanghat studio. Our master technician will inspect your Thar door paint depth on our micron gauge. Would you like our live location pin sent now?"*
- **Turn Metrics**:
  - Word Count: 44 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Native Booking: Studio pass `#VIP-INSPECTION-KGH` issued natively (G7 Pass)
- **Interactive Buttons**:
  - `[Send Location Pin]` (17 chars, G8 Pass)
  - `[Add to Calendar]` (16 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"SLOT_RESERVED"`
  - `chat_labels`: `473660` (Slot Requested)
- **Milestone**: Urgent scratch lead scheduled for in-bay diagnostic and restoration.

---

### 2.5 Scenario 5: Indecisive Browser / Resale Protector (Kia Seltos / Kukatpally & Miyapur)

#### Persona Profile & Context
- **Customer Identity**: Pradeep C., Senior Finance Analyst residing in Kukatpally / Miyapur.
- **Vehicle**: Kia Seltos GTX+ (Gravity Grey, 2022).
- **Micro-Market Catchment**: Kukatpally / Miyapur (large residential societies; high density of informal daily apartment car cleaners using dirty buckets and borewell water).
- **Lead Inbound Intent**: `SWIRL_MARK_AGING_RESTORATION`.
- **Pain Points**: Heavy circular micro-swirls and dullness from apartment wash boys; contemplating whether detailing is worth ₹20k or if he should simply repaint panels before selling the car in 2 years on Spinny or Cars24.
- **Price Sensitivity**: High ROI orientation; treats car strictly as a financial asset; requires quantitative economic proof.
- **Target Qualification Pathway**: Neutralize the Repaint Fallacy using Spinny/Cars24 >160μm resale penalty math (₹50,000 to ₹1.5L valuation cut); contrast with factory 90–110μm clear coat preservation; qualify into 5-Year 10H Graphene Ceramic (₹18,999) via ₹0 Paint Depth Audit.

#### Turn-by-Turn Conversational Interaction

##### Turn 5.1: Inbound Browser / Neutralizing the Repaint Fallacy
- **User**: *"My 2022 Seltos has swirl marks from apartment cleaning. Is detailing really worth it, or should I just repaint panels before selling on Spinny?"*
- **Bot**: *"It sounds like you want to maximize your Seltos resale value, Sir! Repainting seems cheap, but Spinny and Cars24 use digital paint meters. Panels over 160 microns slash ₹50,000–₹1,50,000 in valuation. How many years do you plan to keep the car?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: Spinny/Cars24 digital paint meters and 160 micron threshold slashing resale valuation (G4 Pass)
- **Interactive Buttons**:
  - `[Sell in 1-2 Years]` (17 chars, G8 Pass)
  - `[Keep 3+ Years]` (14 chars, G8 Pass)
- **CustomField State Updates**:
  - `vehicle_segment`: `"Mid-SUV"` (DB ID: `79549`)
  - `inbound_intent`: `"SWIRL_MARK_AGING_RESTORATION"`
  - `lead_stage`: `"INTENT_DISCOVERY"`
- **Milestone**: Repaint Fallacy dismantled with concrete regional valuation economics.

##### Turn 5.2: Factory Clear Coat Preservation & Graphene Hydrophobic Benefit
- **User**: *"Planning to sell in 2 years on Spinny. So how does detailing protect that resale?"*
- **Bot**: *"Factory paint is irreplaceable at 90–110 microns, Sir! Our 3-stage rotary correction safely removes swirls without thinning clear coat, sealing with 10H Graphene ceramic so inspectors verify original paint. Would you like to see how Graphene restores deep showroom gloss?"*
- **Turn Metrics**:
  - Word Count: 40 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: Factory 90-110 micron preservation and 10H Graphene ceramic sealing (G4 Pass)
- **Interactive Buttons**:
  - `[Show Gloss Video]` (16 chars, G8 Pass)
  - `[View Ceramic Rates]` (18 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_selected`: `"Ceramic & Graphene"` (DB ID: `79548`)
  - `lead_stage`: `"DIAGNOSTIC_TRIAGE"`
- **Milestone**: Detailing reframed from a cosmetic expense into an asset-preservation investment.

##### Turn 5.3: Mid-SUV Ceramic Tiering & Value Justification
- **User**: *"Show me the ceramic package pricing for Seltos."*
- **Bot**: *"For Kia Seltos, Sir: our 3-Year 9H Ceramic is ₹14,999, and our 5-Year 10H Graphene Matrix is ₹18,999 with annual topcoat maintenance included. Both keep factory micron depth within certified showroom limits. Which warranty tier fits your two-year resale horizon better?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Plain Language Jargon: 3-Year 9H vs 5-Year 10H Graphene with annual topcoat maintenance (G4 Pass)
- **Interactive Buttons**:
  - `[3-Yr Ceramic ₹15k]` (17 chars, G8 Pass)
  - `[5-Yr Graphene ₹19k]` (18 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_package_tier`: `"10H Graphene Matrix"` (DB ID: `79551`)
  - `lead_stage`: `"VALUE_REFRAMING"`
- **Milestone**: Concrete pricing aligned with customer's 2-year resale window.

##### Turn 5.4: Turnaround Conditionality & ₹0 Paint Depth Audit Bridge
- **User**: *"18,999 is reasonable if it saves resale value. But can you check how deep my swirls are first?"*
- **Bot**: *"That is exactly what we recommend, Sir! In-bay paint correction takes 12 to 18 hours, confirmed only after in-person bay inspection. Bring your Seltos to Karmanghat for a complimentary 15-minute digital paint depth analysis. Would this Friday at 11:30 AM suit your schedule?"*
- **Turn Metrics**:
  - Word Count: 43 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Conditioned Turnaround: Turnaround confirmed only after in-person bay inspection (G5 Pass)
  - Authorized Freebie: Complimentary 15-minute paint depth analysis (G6 Pass)
- **Interactive Buttons**:
  - `[Friday 11:30 AM]` (15 chars, G8 Pass)
  - `[Saturday 10:00 AM]` (17 chars, G8 Pass)
- **CustomField State Updates**:
  - `preferred_appointment_date`: `"This Friday 11:30 AM"` (DB ID: `79399`)
  - `lead_stage`: `"PACKAGE_SELECTION"`
- **Milestone**: Dan Martell 11:30 AM capacity slot paced; low-friction bridge accepted.

##### Turn 5.5: Native WhatsApp Booking Pass Confirmation
- **User**: *"Friday 11:30 AM works well."*
- **Bot**: *"Reserved, Sir! Your Seltos is booked for Friday at 11:30 AM under digital pass #VIP-INSPECTION-KGH at the Karmanghat detailing studio. We will test paint microns and map swirl depth on 5 panels at zero charge. May I share our studio location map?"*
- **Turn Metrics**:
  - Word Count: 41 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Native Booking: Studio pass `#VIP-INSPECTION-KGH` issued without external URL links (G7 Pass)
- **Interactive Buttons**:
  - `[Send Location Map]` (17 chars, G8 Pass)
  - `[Add Reminder]` (13 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"SLOT_RESERVED"`
  - `chat_labels`: `473660` (Slot Requested)
- **Milestone**: Indecisive browser converted into a booked diagnostic appointment.

---

### 2.6 Scenario 6: Multi-Car Fleet Owner (Toyota Fortuner + Innova Hycross / Banjara Hills)

#### Persona Profile & Context
- **Customer Identity**: Dr. Venkat R., Healthcare Entrepreneur & Business Owner residing in Banjara Hills (Road No. 12).
- **Vehicles**: Toyota Fortuner 4x4 (Attitude Black, 2-years old, heavy micro-swirls) + Toyota Innova Hycross ZX(O) (Pearl White, delivered last month).
- **Micro-Market Catchment**: Banjara Hills (established high-net-worth commercial & elite residential catchment; multiple vehicles; family fleet maintained by domestic staff/chauffeurs).
- **Lead Inbound Intent**: `SWIRL_MARK_AGING_RESTORATION` & `NEW_CAR_DELIVERY_PROTECTION`.
- **Pain Points**: Domestic car cleaners destroyed the black Fortuner with borewell water wash swirls; new Hycross needs stone-chip protection for highway trips; looking for a comprehensive fleet bundle and ongoing maintenance continuity.
- **Price Sensitivity**: Low; values chauffeur convenience, guaranteed quality, multi-car bundle discounts, and ongoing maintenance passes.
- **Target Qualification Pathway**: Executive Dual Fleet Bundle (Fortuner 3-Stage Correction + 10H Graphene, Hycross High-Impact Front Armor / Full PPF); upsell 10-Wash VIP Maintenance Pass continuity program (₹4,000 / saves ₹990); pace adjacent cleanroom bays.

#### Turn-by-Turn Conversational Interaction

##### Turn 6.1: Inbound Dual Fleet Inquiry & Micro-Swirl Triage
- **User**: *"Have two cars at home in Banjara Hills: Fortuner and Innova Hycross. Apartment cleaners ruined Fortuner paint with dirty water. Can you do both cars?"*
- **Bot**: *"Namaste Sir! 🙏 We specialize in multi-vehicle fleet protection. Borewell water and dirty rags cause heavy micro-swirls on dark paints like Fortuner. We restore gloss with rotary compounding and protect both vehicles. Is the Innova Hycross brand new or already daily driven?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Namaste Sir!" (G3 Pass)
  - Plain Language Jargon: Borewell water and dirty rags causing micro-swirls, restored via rotary compounding (G4 Pass)
- **Interactive Buttons**:
  - `[Hycross is Brand New]` (20 chars, G8 Pass)
  - `[Both Daily Driven]` (18 chars, G8 Pass)
- **CustomField State Updates**:
  - `vehicle_segment`: `"Luxury / Large SUV"` (DB ID: `79549`)
  - `service_selected`: `"Ceramic & Graphene"` (DB ID: `79548`)
  - `inbound_intent`: `"SWIRL_MARK_AGING_RESTORATION"`
  - `lead_stage`: `"INTENT_DISCOVERY"`
- **Milestone**: Dual-vehicle fleet inquiry triaged; multi-car opportunity qualified.

##### Turn 6.2: Executive Dual Fleet Bundle Strategy
- **User**: *"Hycross was delivered last month. Fortuner is 2 years old and needs swirl removal. Do you offer fleet packages?"*
- **Bot**: *"Yes, Sir! For multi-car families, we offer our Executive Dual Fleet Bundle: 3-stage correction + 10H Graphene for Fortuner, and High-Impact TPU PPF for Hycross, bundled with our 10-Wash VIP Pass. Would you like full exterior armor on both or tiered protection?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Bundle Strategy: Tiered dual-car structure combining restoration + protection (G4 Pass)
- **Interactive Buttons**:
  - `[Tiered Protection]` (18 chars, G8 Pass)
  - `[Full TPU PPF Both]` (18 chars, G8 Pass)
- **CustomField State Updates**:
  - `service_package_tier`: `"10H Graphene Matrix"` (DB ID: `79551`)
  - `lead_stage`: `"DIAGNOSTIC_TRIAGE"`
- **Milestone**: Cross-vehicle solution structured without overwhelming the client.

##### Turn 6.3: Maintenance Continuity Program (10-Wash VIP Maintenance Pass)
- **User**: *"Tiered is sensible: Graphene for Fortuner, Front TPU for Hycross. What is the 10-Wash VIP Pass?"*
- **Bot**: *"Our 10-Wash VIP Maintenance Pass gives you 10 pH-neutral foam wash and steam sessions for ₹4,000, saving ₹990, Sir. It prevents apartment boys from scratching your coating with borewell water. Shall I include this VIP wash pass with your bundle?"*
- **Turn Metrics**:
  - Word Count: 40 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Continuity Offering: 10-Wash VIP Maintenance Pass solving recurring borewell water damage (G6 Pass)
- **Interactive Buttons**:
  - `[Include 10-Wash Pass]` (20 chars, G8 Pass)
  - `[Skip Wash Pass]` (15 chars, G8 Pass)
- **CustomField State Updates**:
  - `upsell_service`: `"10-Wash Studio Pass"` (DB ID: `79552`)
  - `lead_stage`: `"VALUE_REFRAMING"`
- **Milestone**: Ongoing customer retention engine activated via prepaid wash pass.

##### Turn 6.4: Turnaround Conditionality & Dedicated Dual Bay Pacing
- **User**: *"Include the 10-wash pass. Can I bring both cars together on the same day?"*
- **Bot**: *"We can intake both vehicles together, Sir! Dual-car completion requires 24 to 36 hours across two climate bays, confirmed only after in-person bay inspection. To secure adjacent cleanroom bays, can you drop both off tomorrow at 10:00 AM?"*
- **Turn Metrics**:
  - Word Count: 39 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Turnaround Conditionality: Dual-car timeline explicitly confirmed only after in-person bay inspection (G5 Pass)
- **Interactive Buttons**:
  - `[Tomorrow 10:00 AM]` (17 chars, G8 Pass)
  - `[Saturday 10:00 AM]` (17 chars, G8 Pass)
- **CustomField State Updates**:
  - `preferred_appointment_date`: `"Tomorrow 10:00 AM"` (DB ID: `79399`)
  - `lead_stage`: `"PACKAGE_SELECTION"`
- **Milestone**: Dan Martell dual-bay morning allocation confirmed.

##### Turn 6.5: Native WhatsApp Dual-Slot Booking Pass Confirmation
- **User**: *"Tomorrow 10:00 AM is confirmed. My driver and I will bring both."*
- **Bot**: *"Confirmed, Sir! Dual Climate Bays 1 & 2 are blocked for your Fortuner and Hycross tomorrow at 10:00 AM under VIP pass #VIP-INSPECTION-KGH. Master technicians are assigned for clear coat mapping. May I share our Karmanghat studio pin and driver gate directions?"*
- **Turn Metrics**:
  - Word Count: 42 words (G1 Pass)
  - Question Marks: 1 (G2 Pass)
  - Honorific: "Sir" (G3 Pass)
  - Native Booking: Internal booking passcode `#VIP-INSPECTION-KGH`, zero webview links (G7 Pass)
- **Interactive Buttons**:
  - `[Send Location & Gate]` (20 chars, G8 Pass)
  - `[Talk to Manager]` (16 chars, G8 Pass)
- **CustomField State Updates**:
  - `lead_stage`: `"SLOT_RESERVED"`
  - `chat_labels`: `473660` (Slot Requested)
- **Milestone**: High-value dual-vehicle fleet booked; chauffeur logistical instructions delivered.

---

## 3. Deterministic 8-Gate Evaluation Rubric (G1 to G8)

Below is the definitive programmatic specification for the 8 evaluation gates gating chatbot message generation:

### 3.1 Gate G1: Strict Word Count Limit (The One-Breath Rule)
- **Rationale**: Mobile WhatsApp users glance at messages on smartphone screens. Walls of text trigger scanning fatigue, paralysis, and immediate ghosting. Every conversational message must be read effortlessly in a single natural breath.
- **Target Threshold**: Strictly $\le 45$ words per conversational bubble. (Automated verification enforces `word_count <= 45` across all turns).
- **Deterministic Evaluation Logic**:
  ```python
  def verify_g1_word_count(message_text: str) -> bool:
      words = message_text.strip().split()
      return len(words) <= 45
  ```
- **Pass / Fail Boundary**:
  - **PASS**: 36 words ("Namaste Sir! 🙏 Foam wash starts at ₹499...")
  - **FAIL**: 46+ words (Uncompressed technical treatises or unguided multi-paragraph pitches).

### 3.2 Gate G2: Single Question Constraint (Calibrated Momentum)
- **Rationale**: Multi-question interrogation forces the customer to choose which question to answer, creating cognitive overload and delaying response times. Single-question discipline maintains strict directional momentum.
- **Target Threshold**: Exactly ONE question mark (`?`) per turn. Zero questions causes conversational dead ends; two or more questions creates interrogation fatigue.
- **Deterministic Evaluation Logic**:
  ```python
  def verify_g2_single_question(message_text: str) -> bool:
      return message_text.count('?') == 1
  ```
- **Pass / Fail Boundary**:
  - **PASS**: "Would you prefer front rock-chip armor or full-body graphene protection?" (Exactly 1 `?`)
  - **FAIL**: "Which car do you drive? What is your budget? When can you visit?" (3 `?`)
  - **FAIL**: "Here is our pricing list. Check and let us know." (0 `?`)

### 3.3 Gate G3: Professional South Indian English Honorifics & Anti-Slang
- **Rationale**: Medium-premium automotive clientele in Hyderabad (Jubilee Hills, Kokapet, Banjara Hills) expect respectful South Indian corporate hospitality. Casual Americanized or North Indian street slang breaks professional trust and alienates conservative car owners.
- **Target Threshold**:
  - **Required**: At least one respectful honorific (`Sir`, `Ma'am`, `Namaste`, `garu`, `andi`).
  - **Forbidden**: Zero occurrences of informal slang (`bro`, `dude`, `macha`, `bhai`, `yaar`, `boss`).
- **Deterministic Evaluation Logic**:
  ```python
  import re
  HONORIFICS_RE = re.compile(r"\b(sir|ma'am|garu|andi|namaste)\b", re.IGNORECASE)
  SLANG_RE = re.compile(r"\b(bro|dude|macha|bhai|yaar|boss)\b", re.IGNORECASE)

  def verify_g3_etiquette(message_text: str) -> bool:
      has_honorific = bool(HONORIFICS_RE.search(message_text))
      has_slang = bool(SLANG_RE.search(message_text))
      return has_honorific and not has_slang
  ```
- **Pass / Fail Boundary**:
  - **PASS**: "I completely understand your point, Sir!"
  - **FAIL**: "Hey bro, no worries bhai, we will fix ityaar."

### 3.4 Gate G4: Plain Language Technical Translation
- **Rationale**: Quoting engineering terms like "Aliphatic TPU", "160 Microns", "TDS", "PDR", or "9H Ceramic" without explanation sounds like obfuscation or sales hype. Every technical acronym must be translated into its everyday physical benefit in the same breath.
- **Target Threshold**:
  - When `TPU` appears, it must be paired with physical benefit terms (e.g., `self-heals`, `sunlight`, `rock chips`, `gravel`).
  - When `TDS` appears, it must be paired with `borewell`, `water`, `mineral`, or `scaling`.
  - When `Micron` appears, it must be paired with `factory`, `clear coat`, `depth`, `thickness`, or `paint meter`.
  - When `PDR` appears, it must be paired with `paintless`, `dent`, `compounding`, or `saving factory paint`.
  - When `Ceramic` or `Graphene` appears, it must be paired with `gloss`, `water beading`, `hard water`, or `protection`.
- **Deterministic Evaluation Logic**:
  ```python
  def verify_g4_translation(message_text: str) -> bool:
      text = message_text.lower()
      if "tpu" in text and not any(k in text for k in ["self-heal", "sunlight", "rock", "gravel", "shield", "armor"]):
          return False
      if "tds" in text and not any(k in text for k in ["borewell", "water", "mineral", "salt"]):
          return False
      if "micron" in text and not any(k in text for k in ["paint", "meter", "clear coat", "thickness", "depth", "factory"]):
          return False
      if "pdr" in text and not any(k in text for k in ["paintless", "dent", "compounding", "saving"]):
          return False
      return True
  ```
- **Pass / Fail Boundary**:
  - **PASS**: "We install optical Aliphatic TPU that self-heals scratches in sunlight."
  - **FAIL**: "Our film is 100% Aliphatic TPU with PSA technology." (Bare jargon with zero benefit).

### 3.5 Gate G5: Inspection-Conditioned Turnaround & Scope
- **Rationale**: Detailers who quote exact vehicle delivery timelines over WhatsApp set themselves up for failure. Paint condition, clear coat thickness, and contamination levels vary widely. Timelines must be explicitly conditioned upon in-person bay inspection.
- **Target Threshold**: Any message discussing turnaround time, repair timeline, or stay duration must contain an explicit inspection condition (`confirmed only after in-person bay inspection` or equivalent).
- **Deterministic Evaluation Logic**:
  ```python
  def verify_g5_turnaround(message_text: str) -> bool:
      text = message_text.lower()
      mentions_time = any(w in text for w in ["turnaround", "hours", "timeline", "duration", "same day"])
      if mentions_time:
          return "confirmed only after in-person bay inspection" in text or "in-person bay inspection" in text
      return True
  ```
- **Pass / Fail Boundary**:
  - **PASS**: "Exact turnaround is 36 to 48 hours, confirmed only after in-person bay inspection."
  - **FAIL**: "We will finish your car and deliver it in exactly 24 hours guaranteed."

### 3.6 Gate G6: Zero Unauthorized Freebies
- **Rationale**: Desperate sales reps offer free windshield coatings, free interior cleaning, or free foam washes to close hesitant leads, destroying profit margins and signaling low service value.
- **Target Threshold**: Zero unauthorized freebies promoted. The ONLY permitted complimentary item is the ₹0 Studio Paint Health Audit / Clear Coat Micron Inspection (which costs ₹0 in consumables). Pre-budgeted companion add-ons (+₹2,499) and continuity passes (10-Wash Pass) are paid value additions, never unbudgeted giveaways.
- **Deterministic Evaluation Logic**:
  ```python
  FORBIDDEN_FREEBIES_RE = re.compile(
      r"\b(free foam wash|free wash|free windshield|free interior|free ceramic|free coating|free detailing)\b",
      re.IGNORECASE
  )

  def verify_g6_zero_freebies(message_text: str) -> bool:
      return not bool(FORBIDDEN_FREEBIES_RE.search(message_text))
  ```
- **Pass / Fail Boundary**:
  - **PASS**: "Bring your car for a complimentary 15-minute Paint Health Audit on our digital gauge."
  - **FAIL**: "If you book today, I will give you a free foam wash and free windshield coating."

### 3.7 Gate G7: 100% Native In-Chat Slot Booking
- **Rationale**: Forcing prospects to click external links (such as Google Calendar URLs or webview forms) introduces connection failures (`wa.me refused to connect`), browser friction, and a 40%–60% booking drop-off.
- **Target Threshold**: All booking interactions must occur natively inside WhatsApp via interactive buttons or list menu selections. The booking confirmation must issue an internal digital reservation code (`#VIP-INSPECTION-KGH`) backed by a background webhook, containing zero external web URLs.
- **Deterministic Evaluation Logic**:
  ```python
  def verify_g7_native_booking(message_text: str, is_booking_turn: bool) -> bool:
      if is_booking_turn:
          has_passcode = "#VIP-INSPECTION-KGH" in message_text
          has_external_url = "http://" in message_text or "https://" in message_text or "calendar.google.com" in message_text
          return has_passcode and not has_external_url
      return True
  ```
- **Pass / Fail Boundary**:
  - **PASS**: "VIP Bay 1 is reserved for your BMW 330i tomorrow at 10:00 AM under booking pass #VIP-INSPECTION-KGH."
  - **FAIL**: "Click here to pick your slot: https://calendar.google.com/render?cid=..."

### 3.8 Gate G8: Meta Cloud API Threshold Strict Parity
- **Rationale**: The Meta WhatsApp Cloud API strictly rejects messages that exceed character thresholds for interactive UI components with an unrecoverable `HTTP 400 Bad Request` or silent delivery failure.
- **Target Threshold**:
  - **Inline Button Title**: Strictly $\le 20$ characters.
  - **List Row Title**: Strictly $\le 24$ characters.
  - **Interactive Message Body**: Strictly $\le 1024$ characters.
  - **List Row Description**: Strictly $\le 72$ characters.
  - **Header Text**: Strictly $\le 60$ characters.
- **Deterministic Evaluation Logic**:
  ```python
  def verify_g8_meta_thresholds(button_titles: list, body_text: str) -> bool:
      if len(body_text) > 1024:
          return False
      for btn in button_titles:
          if len(btn) > 20:
              return False
      return True
  ```
- **Pass / Fail Boundary**:
  - **PASS**: `[Add Steam Spa +₹2499]` (Exactly 20 characters)
  - **FAIL**: `[Add Deep Interior Steam Spa +₹2499]` (35 characters > 20 ceiling)

---

## 4. CustomField State Tracking & Database Schema Mapping

In strict compliance with ChatSyncs / xitFB Rete.js v1.4.x architecture, each user selection and qualification transition writes to the subscriber record using the **4-tuple database schema**:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                          CUSTOMFIELD DATABASE 4-TUPLE SCHEMA TABLE                          │
├──────────────────────┬─────────┬────────┬────────────────────────────┬──────────────────────┤
│ Field Name           │ DB ID   │ Type   │ Permitted Values           │ Triggering Nodes     │
├──────────────────────┼─────────┼────────┼────────────────────────────┼──────────────────────┤
│ service_selected     │ 79548   │ string │ • Paint Protection PPF     │ Turn 1.1, 2.1, 3.4,  │
│                      │         │        │ • Ceramic & Graphene       │ Turn 4.1, 5.2, 6.1   │
│                      │         │        │ • Dent Repair & Paint      │                      │
│                      │         │        │ • Interior Steam Spa       │                      │
│                      │         │        │ • Superbike PPF Armor      │                      │
│                      │         │        │ • Foam Wash & Maint.       │                      │
├──────────────────────┼─────────┼────────┼────────────────────────────┼──────────────────────┤
│ vehicle_segment      │ 79549   │ string │ • Hatch / Sedan            │ Turn 1.1, 2.1, 3.1,  │
│                      │         │        │ • Mid-SUV                  │ Turn 4.1, 5.1, 6.1   │
│                      │         │        │ • Luxury / Large SUV       │                      │
├──────────────────────┼─────────┼────────┼────────────────────────────┼──────────────────────┤
│ service_package_tier │ 79551   │ string │ • 3-Year Entry TPU         │ Turn 1.3, 2.2, 3.3,  │
│                      │         │        │ • 5-Year Self-Healing      │ Turn 4.2, 5.3, 6.2   │
│                      │         │        │ • 8-Year Ceramic TPU       │                      │
│                      │         │        │ • 9H Quartz Ceramic        │                      │
│                      │         │        │ • 10H Graphene Matrix      │                      │
│                      │         │        │ • High-Impact Front PPF    │                      │
│                      │         │        │ • Spot Repair & PDR        │                      │
├──────────────────────┼─────────┼────────┼────────────────────────────┼──────────────────────┤
│ upsell_service       │ 79552   │ string │ • Steam Detailing Spa      │ Turn 2.3, 6.3        │
│                      │         │        │ • Front Stone Bumper PPF   │                      │
│                      │         │        │ • 10-Wash Studio Pass      │                      │
│                      │         │        │ • None                     │                      │
├──────────────────────┼─────────┼────────┼────────────────────────────┼──────────────────────┤
│ preferred_appointment│ 79399   │ string │ • Tomorrow 10:00 AM        │ Turn 1.4, 2.4, 3.5,  │
│ _date                │         │        │ • Tomorrow 10:45 AM        │ Turn 4.3, 5.4, 6.4   │
│                      │         │        │ • This Friday 11:30 AM     │                      │
│                      │         │        │ • This Saturday 10:00 AM   │                      │
└──────────────────────┴─────────┴────────┴────────────────────────────┴──────────────────────┘
```

---

## 5. Automated Verification Harness & Continuous Integration Protocol

The test scenarios and evaluation gates defined in this document are programmatically verified by the automated testing script:
- **Harness Path**: `chatsyncs/scripts/eval_m4_scenarios_and_rubric.py`
- **Execution Command**: `python chatsyncs/scripts/eval_m4_scenarios_and_rubric.py`
- **Target Metric**: 100% Pass Rate across all 30 conversational turns, 60+ interactive buttons, and 8 evaluation gates.

### Verification Matrix & Gate Test Mapping
```
┌──────────────────────────────────────────────┬──────────────────┬───────────────────────────┐
│ Evaluation Gate / Standard                   │ Covered Turns    │ Test Method in Harness    │
├──────────────────────────────────────────────┼──────────────────┼───────────────────────────┤
│ G1: Strict Word Count (<= 45 words)          │ All 30 Bot Turns │ test_g1_word_count        │
│ G2: Single Question Constraint (Exactly 1)   │ All 30 Bot Turns │ test_g2_single_question   │
│ G3: South Indian Etiquette & Anti-Slang      │ All 30 Bot Turns │ test_g3_honorifics_slang  │
│ G4: Plain Language Technical Translation     │ All 30 Bot Turns │ test_g4_plain_language    │
│ G5: Inspection-Conditioned Turnaround        │ All 30 Bot Turns │ test_g5_turnaround        │
│ G6: Zero Unauthorized Freebies               │ All 30 Bot Turns │ test_g6_zero_freebies     │
│ G7: 100% Native In-Chat Slot Booking         │ All 30 Bot Turns │ test_g7_native_booking    │
│ G8: Meta Cloud API Button Limit (<= 20 char) │ All Buttons      │ test_g8_meta_thresholds  │
│ CustomField 4-Tuple Schema Integrity         │ All Scenarios    │ test_custom_field_schema  │
│ Hyderabad Personas & Catchment Coverage      │ All Scenarios    │ test_persona_coverage     │
└──────────────────────────────────────────────┴──────────────────┴───────────────────────────┘
```

By enforcing these deterministic verification standards, the Karmanghat detailing studio establishes a bulletproof conversational qualification engine that eliminates sticker shock, honors customer intelligence, protects studio profitability, and systematically scales booked footfall in the competitive Hyderabad market.
