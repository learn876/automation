# ChatSyncs Flow Builder — Architecture, Socket Rules & Troubleshooting Guide

This document is the **authoritative engineering reference** for building, generating, exporting, and importing ChatSyncs bot flows. Every coding agent and human developer must consult this guide before generating or modifying any ChatSyncs automation flow.

---

## 1. Engine Architecture & Schema Invariants

ChatSyncs' visual canvas is built on a customized fork of **Rete.js v1.4.x** (internal engine identifier: `xitFB@0.0.1`).

### The Mandatory Root Header
Every valid ChatSyncs flow JSON or `.txt` import payload must have this exact root structure:

```json
{
  "id": "xitFB@0.0.1",
  "nodes": {
    "1": { ... },
    "2": { ... }
  }
}
```

> [!CAUTION]
> **The Blank Canvas Bug (`"id": 0`):**  
> If the root contains `"id": 0` or an integer, Rete.js's internal loader checks `if (this.id !== data.id) return false;`. It silently aborts node rendering, leaving the canvas **completely blank white**. Always enforce `"id": "xitFB@0.0.1"`.

---

## 2. Meta WhatsApp Cloud API Character Limits

ChatSyncs delivers interactive messages via Meta's WhatsApp Cloud API. If any node string exceeds Meta's strict character thresholds, Meta returns `HTTP 400 (Parameter Invalid)`, causing the message to fail delivery and abruptly terminating the conversation.

| Node Component | Maximum Allowed Characters | What Happens If Exceeded | Safe Production Pattern |
|---|---|---|---|
| **Inline Button Text** | **20 characters** | Message dropped / API error 100 | Keep verbs short: `[Daily Driven (6m+)]` (18), `[Book PDR Audit (₹0)]` (19). |
| **List Section Title** | **24 characters** | Interactive list fails to send | `Studio Services & Rates` (23 chars). |
| **List Row Title** | **24 characters** | Interactive list fails to send | `1. Paint Protection PPF` (23), `2. Ceramic & Graphene` (21). |
| **List Row Description** | **72 characters** | Interactive list fails to send | Put full sub-details here: `5-Yr Self-Healing TPU Wrap (₹49k–₹69k)` (38). |
| **Header Text** | **60 characters** | Message rejected | `the Karmanghat detailing studio` (22). |
| **Footer Text** | **60 characters** | Message rejected | `Karmanghat` (27). |
| **Body Text** | **1,024 characters** | Message rejected | Break multi-paragraph messages into separate delayed nodes. |

---

## 3. Node Sockets & Connection Topologies

### A. The "User Input Flow Single" Modal Warning Trap
**Error:** *"Warning! Only New Question is allowed to connect. Please add a New Message to complete the flow."*

ChatSyncs' canvas validator enforces strict rules on `User Input Flow Single` blocks:
1. **Socket `userInputFlowSingleOutput` (Label: "New Question"):**  
   Can **ONLY** connect to another `User Input Flow Single` node (Question 1 $\rightarrow$ Question 2). Connecting this socket to an `Interactive Message` or `Text` block triggers the warning modal.
2. **Socket `userInputFlowSingleOutputFinalReply` (Label: "New Message"):**  
   Required to connect to the next conversational node (`Interactive Message` or `Text`) to exit the question sequence.

> [!TIP]
> **Best Practice — Native Interactive Buttons over User Input Flow:**  
> Asking users to type free text on WhatsApp has a **40–60% abandonment rate** and risks regex failures.  
> Replace free-text car model questions with **Interactive Message Quick-Reply buttons** (e.g. `[Hatch / Sedan]`, `[Mid-SUV / Compact]`, `[Luxury / Full SUV]`). This completely eliminates the modal warning, provides instant 1-tap UX (85%+ completion), and directly maps users to pricing tiers.

---

### B. Interactive List Menu Hierarchy (6 Services)
WhatsApp List Menus require a strict 4-tier chain:

```
[Interactive Message]
  └─ output: "interactiveOutputListMessage"
       ▼
     [Keyboard] (Button text: "View Services" <= 20 chars)
       └─ output: "quickReplyOutput"
            ▼
          [Sections] (Title: "Studio Services & Rates" <= 24 chars)
            └─ output: "sectionOutputRows"
                 ▼
               [Rows 10, 11, 12, 13, 14, 15] (Titles <= 24 chars, Descs <= 72 chars)
                 └─ output: "rowOutput"
                      ▼
                    Target Service Node (interactiveInput / textInput)
```

---

### C. Quick-Reply Inline Buttons
Every `Interactive Message` with buttons must have separate `Inline Button` nodes:

```
[Interactive Message]
  └─ output: "interactiveOutputButton"
       ▼
     [Inline Button] (buttonText <= 20 chars, buttonType: "new_post_back")
       └─ output: "buttonOutput"
            ▼
          Target Node (interactiveInput / textInput)
```

---

## 4. Compiler & Generation Rules (Python Builders)

When writing Python scripts to generate or patch ChatSyncs flows:

1. **Deferred Connection Queue:**  
   Never wire sockets while instantiating nodes in a loop (throws `KeyError` if the target node ID doesn't exist yet). Collect connections in a list `pending_conns.append((src_id, src_socket, tgt_id, tgt_socket))` and wire them in a second pass.
2. **Two-Way Socket Registration:**  
   Every connection must be registered on **both** the source node's output and the target node's input:
   ```python
   nodes[src_id]["outputs"][src_socket]["connections"].append({"node": int(tgt_id), "input": tgt_socket, "data": []})
   nodes[tgt_id]["inputs"][tgt_socket]["connections"].append({"node": int(src_id), "output": src_socket, "data": []})
   ```
3. **Dual Export:**  
   Always export both:
   - Formatted `.json` (for local diffing, inspections, and git history).
   - Minified one-line `.txt` (for direct copying and pasting into ChatSyncs UI).

---

## 5. UI Import Checklist (Human Operator Steps)

When importing a generated flow into ChatSyncs:

1. **Copy the Entire String:** Open the target `.txt` file, press `Ctrl + A` $\rightarrow$ `Ctrl + C`.
2. **Clear Conflicting Drafts:** In ChatSyncs **Bot Flow Builder** or **Keyword Replies**, delete any broken or empty draft flow before importing.
3. **Import:** Click **Import Bot Data** (or the Import button), paste the string, and confirm.
4. **Locate on Canvas:** If the canvas appears blank initially, click the **Center / Fit to View icon** (the split-bracket icon `[ ]` next to the `←` back arrow at the top left) or scroll down/zoom out.
5. **Verify:** Check that all wires are intact and no warning modals appear.

