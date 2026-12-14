---
name: chatsyncs-flow-architect
description: >
  The definitive engineering, validation, and design standard for building high-converting, 
  bulletproof WhatsApp bot flows in ChatSyncs / xitFB (Rete.js v1.4.x). Enforces strict Meta Cloud API 
  thresholds, bidirectional socket parity, loop prevention, database CustomField binding, 100% 
  native in-chat booking, and zero-context-loss state tracking via flow_contract.json.
license: MIT
---

# ChatSyncs Flow Architect: Engineering & Validation Standard

> *"In conversational AI, sloppy flows don't just fail quietly — they embarrass the brand, trap customers in infinite loops, leak broken code brackets into WhatsApp, and destroy conversion. This skill turns ChatSyncs flow engineering from guesswork into a deterministic, evidence-backed science."*  
> — **Nate Herk**, Conversational Systems Lead

---

## ⚡ The 7 Non-Negotiable Invariants

Every ChatSyncs flow created or edited by an agent or engineer MUST adhere to these 7 hard rules. Any violation will fail the pre-flight gatekeeper (`scripts/audit_flow.py`).

### 1. The Root Schema Invariant
* The root JSON object must **always** begin with `"id": "xitFB@0.0.1"`.
* Changing this identifier to a number, stripping it, or corrupting it causes ChatSyncs to render a **completely blank white canvas** upon import.

### 2. Meta Cloud API Strict Character Thresholds
Meta enforces hard limits on WhatsApp Business Cloud API payloads. Exceeding any of these limits results in silent message drop-offs or `400 Bad Request` API delivery rejections:
* **Inline / Quick Reply Buttons:** Max **20 characters** (strictly enforced).
* **List Row Titles (Section Rows):** Max **24 characters**.
* **List Row Descriptions:** Max **72 characters**.
* **Interactive & Text Message Bodies:** Max **1,024 characters**.
* **Footer Text:** Max **60 characters**.
* **Quick Reply Buttons Per Message:** Max **3 buttons** (use List Menus if $\ge 4$).
* **List Menu Rows:** Max **10 rows** across all sections.

### 3. Bidirectional Socket Parity Rule
ChatSyncs uses Rete.js v1.4.x. In this graph engine:
* For every connection registered in a source node's `outputs[name].connections` pointing to `target_node.inputs[input_name]`, there **MUST** be an identical mirror entry in the target node's `inputs[input_name].connections`.
* **Asymmetrical connections** cause nodes to visually disconnect, fail to trigger downstream actions, or throw runtime canvas parse errors.

### 4. Directed Acyclic Graph (DAG) & Zero-Loop Rule
* Consultative sales funnels must flow **strictly forward** as a Directed Acyclic Graph:
  $$\text{Welcome} \longrightarrow \text{Diagnostic} \longrightarrow \text{Tier Selection} \longrightarrow \text{Upsell} \longrightarrow \text{Booking / Escalation}$$
* **No Backward Wiring:** Forward-advancing buttons (e.g. "Add Upsell", "Check Paint", "Select Package") must **never** connect backwards to an earlier question node (e.g. Vehicle Segment). Backward loops trap customers in infinite cycles.
* Only explicit, deliberate "Start Over" or "Main Menu" buttons are allowed to route to previous stages.

### 5. The 4-Tuple CustomField Database Rule
Setting a variable in a button or row requires all 4 linked attributes:
1. `customFieldIndex`: The field name string (e.g. `service_selected`).
2. `customFieldIndexTitle`: Identical to `customFieldIndex`.
3. `customFieldId`: The **database integer ID** (e.g. `79548`). Without this integer ID, ChatSyncs cannot save the value to the subscriber record!
4. `customFieldSelectedOptionText`: The exact string value to assign.

### 6. Variable Syntax & URL Security
* Custom field tags follow the syntax `{{variable_name}}`.
* **NEVER place `{{variable_name}}` inside HTTP/HTTPS URLs in message bodies.** ChatSyncs does **not** evaluate variables inside URLs in interactive message bodies. Doing so displays ugly broken brackets to the customer (e.g. `?phone={{phone_number}}`) and looks unprofessional.
* All custom field variable names must be registered in [`flow_contract.json`](file:///./flow_contract.json).

### 7. 100% Native In-WhatsApp UI (Zero External Friction)
* **Never force customers into external browser web views** for routine bookings or selections. External links suffer a 40–60% drop-off rate, trigger popup blockers, and fail inside sandboxed iframes (e.g. `wa.me refused to connect`).
* Use native WhatsApp **Interactive List Menus** (`Interactive` + `Rows`) for slot selection, scheduling, and catalog browsing.
* Background integrations (Google Apps Script, n8n, CRM webhooks) must execute **asynchronously** via button/row webhooks while the customer stays 100% inside WhatsApp.

---

## 📋 The Flow Engineering Lifecycle

```mermaid
flowchart TD
    A["1. Contract Initialization (flow_contract.json)"] --> B["2. Node Architecture & Copywriting"]
    B --> C["3. Gatekeeper Audit (audit_flow.py)"]
    C -->|Errors Found| B
    C -->|100% Pass| D["4. Full Journey Simulation (Edge Tests)"]
    D --> E["5. Deployment & Versioned Backup"]
```

### Phase 1: Contract Initialization
Before touching any JSON or canvas, initialize or update `flow_contract.json` in the project root:
1. Register all **Custom Fields** with their exact ChatSyncs database integer IDs.
2. Define the **Allowed Values** for each field.
3. Register all **Webhooks & API Endpoints** with expected payloads.
4. Document **Chat Labels** (e.g. escalation triggers, booking tags).

> [!IMPORTANT]
> The `flow_contract.json` file is your **immunity against context compaction memory loss**. Whenever an agent session resumes or context truncates, the agent reads `flow_contract.json` to immediately restore 100% awareness of all variables, IDs, and endpoints.

### Phase 2: Flow Construction & Copywriting
* **Conversational Pacing:** Set `delaySec: 1` and `delayReplyFor: 1` on all interactive nodes to maintain snappy velocity. Only intro nodes may use 2s.
* **Consultative Rule of 3:** Ask a maximum of 2–3 diagnostic questions before presenting the tailored recommendation and price. Never interrogate the customer.
* **Anchor & Upsell:** Present a high-value anchor first, followed by a targeted, problem-solving add-on (e.g. "Add Front Bumper Stone-Chip PPF").

### Phase 3: Automated Gatekeeper Audit
Run the automated validator CLI before presenting any flow to the user:
```bash
python .agents/skills/chatsyncs-flow-architect/scripts/audit_flow.py <path_to_flow_file> --contract flow_contract.json
```
The validator strictly checks:
* [x] Schema root (`"id": "xitFB@0.0.1"`)
* [x] Meta button lengths ($\le 20$ chars)
* [x] Meta row titles ($\le 24$ chars)
* [x] Meta row descriptions ($\le 72$ chars)
* [x] Meta body lengths ($\le 1,024$ chars)
* [x] Meta footer lengths ($\le 60$ chars)
* [x] Bidirectional socket symmetry
* [x] Dangling socket connections
* [x] Backward infinite cycles
* [x] CustomField database IDs against contract
* [x] URL variable leaks (`{{...}}` inside links)
* [x] Latency / delay pacing ($> 2$s warnings)

### Phase 4: Journey Simulation
Simulate at least 1 full customer path end-to-end:
1. Verify that all 5 custom variables hydrate cleanly in downstream Job Cards without `undefined` or raw brackets.
2. Test the webhook endpoint with mock payload and confirm `200 OK` return.
3. Validate that Google Calendar or CRM logs the booking with customer phone and metadata.

### Phase 5: Versioned Deployment
Always create a versioned backup before overwriting a master flow file:
* Format: `<filename>.backup<N>.json`

---

## 🛠️ Common Failure Modes & Quick Fixes

| Failure Mode | Root Cause | Exact Remedy |
| :--- | :--- | :--- |
| **Blank White Canvas on Import** | Root ID corrupted or missing | Ensure `"id": "xitFB@0.0.1"` is at the top of the JSON. |
| **`wa.me refused to connect`** | Opening WhatsApp link inside sandboxed iframe | Do not use external webviews. Use native WhatsApp List Menus (`[ View Schedule ]`). |
| **Unparsed `{{variable}}` in chat** | Variable placed inside URL or unsupported node | Remove URLs from interactive bodies; only use variables in standard text interpolation. |
| **Silent WhatsApp message delivery drop** | Button text $> 20$ chars or body $> 1,024$ chars | Run `audit_flow.py` and trim string lengths within Meta limits. |
| **Customer trapped in loop** | Button output connected backwards to an earlier question | Reconnect the button output strictly forward to the next stage (DAG). |
| **Variables not saving in CRM** | Missing or null `customFieldId` | Look up database ID in ChatSyncs Custom Fields settings and populate integer ID. |
| **Google Apps Script 403 Forbidden** | "Who has access" set to "Only myself" | In GAS Deploy settings, set access to **"Anyone"**. |
| **Wrong Timezone / UTC Skew** | Script server running in Google UTC time | Derive time from slot label or use `Utilities.formatDate(date, "Asia/Kolkata", ...)`. |

---

## 📁 Skill Package Contents

* [`SKILL.md`](file:///./SKILL.md) — This master operational standard.
* [`scripts/audit_flow.py`](file:///./scripts/audit_flow.py) — Standalone automated gatekeeper script.
* [`templates/flow_contract.template.json`](file:///./templates/flow_contract.template.json) — Starter template for project state and variable contracts.
* [`templates/universal_5stage_funnel.template.json`](file:///./templates/universal_5stage_funnel.template.json) — Valid starter Rete.js skeleton for consultative sales funnels.
