# Agent Initialization — Read First

You are working in the **WhatsApp Consultative Sales Engine** repo (ChatSyncs + Meta WhatsApp Business Cloud API + Cloudflare Worker + Google Apps Script).

## The 3-step boot

### Step 1 — Load the principles
Read [`.agents/OPERATING_PRINCIPLES.md`](./OPERATING_PRINCIPLES.md) completely. These 10 rules govern how work is done in this repo.

### Step 2 — Load the current state
Read [`.agents/CONTEXT.md`](./CONTEXT.md) for the live project state (what is built, validated, and pending) and [`PROJECT_CONTEXT.md`](../PROJECT_CONTEXT.md) for studio facts and pricing.

### Step 3 — Load the load-bearing docs for the area you touch

| If you're editing… | Source of truth |
|---|---|
| Master WhatsApp flow | `chatsyncs/flows/chatsyncs_master_consultative_funnel.json` + `chatsyncs/flows/flow_contract.json` + `chatsyncs/FLOW_IMPROVEMENT_LOG.md` |
| Flow builder rules & audits | `docs/architecture/CHATSYNCS_FLOWBUILDER_RULES.md` + `.agents/skills/chatsyncs-flow-architect/SKILL.md` |
| AI agent prompt & guardrails | `chatsyncs/knowledge/CHATSYNCS_SYSTEM_PROMPT.md` + `chatsyncs/knowledge/SRI_DAZZLING_KNOWLEDGE_BASE.md` + `chatsyncs/knowledge/SALES_ENGINE_GUARDRAILS.md` |
| Media cards | `chatsyncs/media/DESIGN_SYSTEM.md` + `chatsyncs/media/media_manifest.json` |
| Integrations | `chatsyncs/integrations/cloudflare_flow_crypto_bridge.js` + `chatsyncs/integrations/google_apps_script_bay_locker.js` + `chatsyncs/integrations/meta_comment_to_whatsapp_n8n.json` |
| Validation & simulators | `chatsyncs/scripts/` + `prototypes/` |

## Never do

- **Never commit secrets** (`.env`, `.env.local`, `*.pem`, `*.key`, `chatsyncs/integrations/keys/`, `.gravitas/`).
- **Never push to `origin`** — the human pushes after review.
- **Never invent studio prices, hours, or freebies** — strictly follow `PROJECT_CONTEXT.md` §6 and `chatsyncs/knowledge/SRI_DAZZLING_KNOWLEDGE_BASE.md`.
- **Never reference `CarzSpa`** or put studio brand names inside generated media images (see `chatsyncs/media/DESIGN_SYSTEM.md`).
- **Never rewrite files you haven't read** in full within this session.

## Available skills & rules

- Skill: `.agents/skills/chatsyncs-flow-architect/SKILL.md` — ChatSyncs Rete.js v1.4.x flow rules, Meta limits, and `audit_flow.py`.
- Rules (mandatory at start of every session):
  - `.agents/rules/01-verify-before-claim.md`
  - `.agents/rules/02-evidence-over-memory.md`

## When you finish

Every session ends with:
1. `git status --short` clean or a summary of intentional uncommitted state.
2. Verified test output from `chatsyncs/scripts/eval_production_strict.py` / `audit_flow.py` if flow/knowledge files changed.
3. A concise handoff naming what the human should do next.
