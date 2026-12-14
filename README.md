# WhatsApp Consultative Sales Engine

> **Autonomous WhatsApp Lead Qualification, Consultative Sales & Bay Booking Engine**  
> Built for an independent automotive detailing studio in Karmanghat, Hyderabad on **ChatSyncs** + Meta WhatsApp Business Cloud API.

---

## Executive Overview

This repository houses the production ChatSyncs visual flows, AI system prompt & knowledge base, edge crypto/calendar integrations, interactive local simulator, and automated validation scripts for the studio's WhatsApp sales pipeline.

- **Channel:** Meta WhatsApp Business Cloud API (orchestrated via [ChatSyncs](https://chatsyncs.com) Rete.js v1.4.x) + Instagram comment ingestion.
- **Persona:** *Siri* — consultative studio specialist supporting South Indian English, Latin-script Tenglish, and Latin-script Hinglish under a strict 35–45 word mobile message cap.
- **Core Mandate:** 100% of discovery, vehicle sizing, objection handling, and bay inspection slot booking happen in-chat before the customer arrives at the Karmanghat studio.
- **Current Status:** See [`chatsyncs/FLOW_IMPROVEMENT_LOG.md`](./chatsyncs/FLOW_IMPROVEMENT_LOG.md) and [`.agents/CONTEXT.md`](./.agents/CONTEXT.md).

---

## Repository Directory Structure

```text
.
├── .agents/                    # AI assistant boot rules, context & flow-architect skill
│   ├── rules/                  # Deterministic verification & evidence rules
│   └── skills/
│       └── chatsyncs-flow-architect/  # ChatSyncs flow rules, templates & audit_flow.py
│
├── chatsyncs/                  # Core WhatsApp Consultative Sales Engine
│   ├── FLOW_IMPROVEMENT_LOG.md # Test run feedback (IMP-01..IMP-12) & copy rules
│   ├── flows/                  # 176-node master funnel (.json/.txt), contract & 7 modular flows
│   ├── integrations/           # Cloudflare Meta Flow crypto bridge, Apps Script bay locker, IG->WA n8n bridge
│   ├── knowledge/              # System prompt, studio KB, guardrails & deployment guide
│   ├── media/                  # WhatsApp visual card assets, DESIGN_SYSTEM.md & media_manifest.json
│   └── scripts/                # Flow compilers & automated evaluation/audit suites
│
├── docs/                       # System architecture specs, gap analysis & evaluation reports
│   ├── architecture/           # ChatSyncs automation, FlowBuilder rules, Model B & concurrency specs
│   └── evaluations/            # Customer simulation report
│
├── prototypes/                 # Local testing & PoCs
│   ├── calendar_sync_poc/      # Calendar slot-locking simulation & adversarial stress tests
│   └── whatsapp_flows/         # Interactive HTML flow simulator & Meta Flow v3 JSON
│
├── research/                   # Sales psychology playbooks & regional market reports (*.md)
├── .gitignore                  # Excludes secrets (*.pem, *.key, .env*), local keys/ & runtime artifacts
└── PROJECT_CONTEXT.md          # Studio identity, pricing truth, language rules & ChatSyncs IDs
```

---

## Key Operational & Validation Commands

### 1. Strict Production Flow Audit (176 nodes / 687 booking paths)
```bash
python chatsyncs/scripts/eval_production_strict.py
```

### 2. ChatSyncs Flow Graph & Meta Limit Audit
```bash
python .agents/skills/chatsyncs-flow-architect/scripts/audit_flow.py chatsyncs/flows/chatsyncs_master_consultative_funnel.txt --contract chatsyncs/flows/flow_contract.json
```

### 3. Sales Engine, Knowledge Base & Scenario Guardrail Suites
```bash
python chatsyncs/scripts/eval_sales_engine.py
python chatsyncs/scripts/eval_m1_knowledge_base.py
python chatsyncs/scripts/eval_m4_scenarios_and_rubric.py
```

### 4. Compile Modular Production Flows
```bash
python chatsyncs/scripts/build_modular_production_flows.py
```

### 5. Local Interactive WhatsApp Simulator
Open `prototypes/whatsapp_flows/chatsyncs_master_flow_simulator.html` directly in a browser (or regenerate it from the master flow with `python chatsyncs/scripts/build_interactive_prototype.py`).

---

## Security & Secrets Hygiene

- Never commit `.env`, `.env.local`, `*.pem`, `*.key`, or `chatsyncs/integrations/keys/`.
- **Cloudflare Worker (`chatsyncs/integrations/cloudflare_flow_crypto_bridge.js`):** Configure `PRIVATE_KEY` (PKCS#8 PEM) and `GOOGLE_APPS_SCRIPT_URL` as Cloudflare Worker secrets/environment variables.
- **n8n Instagram-to-WhatsApp Bridge (`chatsyncs/integrations/meta_comment_to_whatsapp_n8n.json`):** Configure `GOOGLE_SHEETS_APPS_SCRIPT_URL`, `TELEGRAM_BOT_TOKEN`, and `TELEGRAM_STUDIO_GROUP_ID` in n8n environment variables.
- **Staging Whitelist:** `chatsyncs/knowledge/CHATSYNCS_SYSTEM_PROMPT.md` currently restricts replies to the private test number (`917893686581`); update or remove that guard before production cutover.
