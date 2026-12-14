import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
FLOW_TXT = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_master_consultative_funnel.txt")
OUT_HTML = os.path.join(PROJECT_ROOT, "prototypes", "whatsapp_flows", "chatsyncs_master_flow_simulator.html")

with open(FLOW_TXT, "r", encoding="utf-8") as f:
    flow_data = json.load(f)

# Strip bulky unused UI metadata so the embedded JSON is lean & fast
compact_nodes = {}
for nid, n in flow_data["nodes"].items():
    compact_nodes[nid] = {
        "id": n["id"],
        "name": n.get("name", ""),
        "data": n.get("data", {}),
        "outputs": {
            k: [c["node"] for c in v.get("connections", [])]
            for k, v in n.get("outputs", {}).items()
            if v.get("connections")
        },
    }

embedded_json = json.dumps(compact_nodes, ensure_ascii=False)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Sri Dazzling Detailers — ChatSyncs 182-Node End-to-End Simulator</title>
  <style>
    :root {
      --bg: #0b141a;
      --panel: #111b21;
      --panel-2: #202c33;
      --border: #2a3942;
      --text: #e9edef;
      --muted: #8696a0;
      --wa-green: #00a884;
      --wa-teal: #005c4b;
      --wa-in: #202c33;
      --wa-blue: #53bdeb;
      --accent: #e5a93c;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      display: grid;
      grid-template-columns: minmax(340px, 430px) 1fr;
      gap: 20px;
      padding: 20px;
    }
    @media (max-width: 900px) {
      body { grid-template-columns: 1fr; padding: 10px; }
    }
    .phone {
      background: #0b141a;
      border: 1px solid var(--border);
      border-radius: 22px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      height: calc(100vh - 40px);
      min-height: 620px;
      box-shadow: 0 20px 50px rgba(0,0,0,0.5);
    }
    .wa-header {
      background: var(--panel-2);
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
    }
    .wa-profile { display: flex; align-items: center; gap: 10px; }
    .avatar {
      width: 38px; height: 38px; border-radius: 50%;
      background: linear-gradient(135deg, var(--accent), #b47b19);
      color: #111; font-weight: 700; display: grid; place-items: center;
    }
    .wa-name { font-weight: 600; font-size: 15px; }
    .wa-sub { font-size: 12px; color: var(--wa-green); }
    .reset-btn {
      background: transparent; color: var(--muted); border: 1px solid var(--border);
      border-radius: 8px; padding: 6px 10px; cursor: pointer; font-size: 12px;
    }
    .reset-btn:hover { color: var(--text); border-color: var(--muted); }
    .chat-log {
      flex: 1;
      overflow-y: auto;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      background-image: radial-gradient(rgba(255,255,255,0.03) 1px, transparent 1px);
      background-size: 18px 18px;
    }
    .msg {
      max-width: 88%;
      padding: 8px 11px;
      border-radius: 10px;
      font-size: 13.5px;
      line-height: 1.42;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .msg.bot { align-self: flex-start; background: var(--wa-in); border-top-left-radius: 2px; }
    .msg.user { align-self: flex-end; background: var(--wa-teal); border-top-right-radius: 2px; }
    .msg.sys {
      align-self: center; background: rgba(0,168,132,0.12); color: var(--wa-green);
      font-size: 11.5px; border: 1px solid rgba(0,168,132,0.28); border-radius: 999px; padding: 4px 12px;
    }
    .msg-header { font-weight: 700; font-size: 12.5px; color: var(--accent); margin-bottom: 4px; }
    .msg-footer { font-size: 11px; color: var(--muted); margin-top: 6px; }
    .compare-card {
      margin: 6px 0 8px;
      background: #1a1d20;
      border: 1px solid #353b42;
      border-radius: 8px;
      padding: 8px;
      font-size: 11px;
    }
    .compare-card table { width: 100%; border-collapse: collapse; }
    .compare-card th, .compare-card td { padding: 4px 5px; border-bottom: 1px solid #2b3036; text-align: left; }
    .compare-card th { color: var(--accent); }
    .btn-stack { display: flex; flex-direction: column; gap: 6px; margin-top: 6px; }
    .wa-btn {
      background: #182229; color: var(--wa-blue); border: 1px solid var(--border);
      border-radius: 8px; padding: 9px 12px; font-size: 13px; font-weight: 600;
      cursor: pointer; text-align: center; transition: background 0.15s;
    }
    .wa-btn:hover:not(:disabled) { background: #26353f; }
    .wa-btn:disabled { opacity: 0.48; cursor: default; }
    .composer {
      background: var(--panel-2);
      padding: 10px 12px;
      display: flex;
      gap: 8px;
      border-top: 1px solid var(--border);
    }
    .composer input {
      flex: 1; background: #2a3942; border: none; border-radius: 8px;
      color: var(--text); padding: 10px 12px; font-size: 13.5px; outline: none;
    }
    .composer button {
      background: var(--wa-green); color: #0b141a; font-weight: 700; border: none;
      border-radius: 8px; padding: 0 14px; cursor: pointer;
    }
    .composer button:disabled { opacity: 0.4; cursor: default; }
    .inspector {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      height: calc(100vh - 40px);
      overflow-y: auto;
    }
    .insp-title { font-size: 16px; font-weight: 700; margin: 0; }
    .card {
      background: var(--panel-2);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 14px;
    }
    .card h3 { margin: 0 0 8px; font-size: 12.5px; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); }
    .kv { display: grid; grid-template-columns: 180px 1fr; gap: 6px 10px; font-size: 13px; }
    .kv .k { color: var(--muted); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    .kv .v { color: var(--text); font-weight: 600; word-break: break-word; }
    .chips { display: flex; flex-wrap: wrap; gap: 8px; }
    .chip {
      background: #182229; color: var(--text); border: 1px solid var(--border);
      border-radius: 8px; padding: 6px 10px; font-size: 12px; cursor: pointer;
    }
    .chip:hover { border-color: var(--wa-green); color: var(--wa-green); }
    .badge {
      display: inline-block; background: rgba(229,169,60,0.18); color: var(--accent);
      border: 1px solid rgba(229,169,60,0.4); border-radius: 6px; padding: 2px 8px;
      font-size: 12px; font-weight: 600; margin-right: 6px; margin-bottom: 4px;
    }
    dialog {
      background: var(--panel); color: var(--text); border: 1px solid var(--border);
      border-radius: 16px; width: min(420px, 92vw); padding: 0;
      box-shadow: 0 24px 60px rgba(0,0,0,0.65);
    }
    dialog:modal { overscroll-behavior: contain; }
    dialog::backdrop { background: rgba(0,0,0,0.65); overflow: hidden; overscroll-behavior: contain; }
    .dlg-head {
      padding: 14px 16px; border-bottom: 1px solid var(--border);
      display: flex; justify-content: space-between; align-items: center;
    }
    .dlg-body { padding: 10px 14px 16px; max-height: 65vh; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; }
    .row-btn {
      text-align: left; background: var(--panel-2); color: var(--text);
      border: 1px solid var(--border); border-radius: 10px; padding: 10px 12px; cursor: pointer;
    }
    .row-btn:hover { border-color: var(--wa-green); }
    .row-title { font-weight: 600; font-size: 13.5px; }
    .row-desc { font-size: 12px; color: var(--muted); margin-top: 2px; }
  </style>
</head>
<body>
  <section class="phone" aria-label="WhatsApp Simulator">
    <header class="wa-header">
      <div class="wa-profile">
        <div class="avatar">SD</div>
        <div>
          <div class="wa-name">Sri Dazzling Detailers</div>
          <div class="wa-sub">ChatSyncs Model B • 182 Nodes</div>
        </div>
      </div>
      <button type="button" class="reset-btn" id="resetBtn">Restart Flow</button>
    </header>
    <main class="chat-log" id="chatLog"></main>
    <form class="composer" id="composerForm">
      <input type="text" id="textInput" placeholder="Type message / car model / photo note..." autocomplete="off" />
      <button type="button" id="photoBtn" title="Simulate uploading a damage photo" style="background:#2a3942;color:#e9edef;display:none;">📷 Photo</button>
      <button type="submit" id="sendBtn">Send</button>
    </form>
  </section>

  <aside class="inspector" aria-label="Flow State Inspector">
    <h1 class="insp-title">ChatSyncs Live Flow Inspector</h1>
    <div class="card">
      <h3>Quick Jump (Test Any Path)</h3>
      <div class="chips">
        <button type="button" class="chip" data-jump="1">N1: Welcome Menu</button>
        <button type="button" class="chip" data-jump="21">N21: Free-Text car_model</button>
        <button type="button" class="chip" data-jump="810">N810: Model B Ceramic</button>
        <button type="button" class="chip" data-jump="220">N220: Damage Photo Triage</button>
        <button type="button" class="chip" data-jump="900">N900: FAQ Objections O1-O10</button>
        <button type="button" class="chip" data-jump="40">N40: Native Bay Booking</button>
      </div>
    </div>
    <div class="card">
      <h3>Current Execution State</h3>
      <div class="kv">
        <div class="k">current_node</div><div class="v" id="stNode">-</div>
        <div class="k">awaiting_input</div><div class="v" id="stAwait">None</div>
        <div class="k">service_selected (79548)</div><div class="v" id="st79548">-</div>
        <div class="k">car_model / seg (79549)</div><div class="v" id="st79549">-</div>
        <div class="k">package_tier (79551)</div><div class="v" id="st79551">-</div>
        <div class="k">upsell_service (79552)</div><div class="v" id="st79552">-</div>
        <div class="k">preferred_date (79399)</div><div class="v" id="st79399">-</div>
      </div>
    </div>
    <div class="card">
      <h3>CRM Labels & Manager Webhooks</h3>
      <div id="stEvents"><span style="color:var(--muted);font-size:12.5px;">No labels or alerts triggered yet.</span></div>
    </div>
    <div class="card">
      <h3>Execution Trace</h3>
      <div id="stTrace" style="font-family:ui-monospace,monospace;font-size:12px;color:var(--muted);line-height:1.5;"></div>
    </div>
  </aside>

  <dialog id="listDialog" closedby="any" aria-labelledby="dlgTitle">
    <div class="dlg-head">
      <strong id="dlgTitle">Select Option</strong>
      <button type="button" class="reset-btn" id="dlgClose">Close</button>
    </div>
    <div class="dlg-body" id="dlgBody"></div>
  </dialog>

  <script>
    const FLOW = __EMBEDDED_JSON__;

    const state = {
      nodeId: "1",
      awaitingNodeId: null,
      carRetryCount: 0,
      fields: {
        phone_number: "+91 98765 43210",
        service_selected: "",
        car_model: "",
        vehicle_segment: "",
        service_package_tier: "",
        upsell_service: "",
        preferred_appointment_date: "",
        slotLabel: ""
      },
      labels: [],
      alerts: [],
      trace: []
    };

    const chatLog = document.getElementById("chatLog");
    const textInput = document.getElementById("textInput");
    const photoBtn = document.getElementById("photoBtn");
    const listDialog = document.getElementById("listDialog");
    const dlgTitle = document.getElementById("dlgTitle");
    const dlgBody = document.getElementById("dlgBody");

    function interpolate(str) {
      if (!str) return "";
      return str.replace(/\\{\\{(\\w+)\\}\\}/g, (_, key) => {
        if (key === "car_model") return state.fields.car_model || state.fields.vehicle_segment || "your vehicle";
        return state.fields[key] || `[${key}]`;
      });
    }

    function addMsg(role, text, opts = {}) {
      const div = document.createElement("div");
      div.className = `msg ${role}`;
      if (opts.header) {
        const h = document.createElement("div");
        h.className = "msg-header";
        h.textContent = opts.header;
        div.appendChild(h);
      }
      if (opts.imageSrc) {
        const img = document.createElement("img");
        img.src = opts.imageSrc;
        img.alt = opts.header || "Studio Visual Card";
        img.style.cssText = "width:100%;border-radius:8px;margin:4px 0 8px;display:block;border:1px solid #2a3942;";
        div.appendChild(img);
      }

      const body = document.createElement("div");
      body.textContent = text;
      div.appendChild(body);

      if (opts.isComparisonCard) {
        const card = document.createElement("div");
        card.className = "compare-card";
        card.innerHTML = `
          <table>
            <thead><tr><th>Tier</th><th>Price</th><th>Stone Chips</th><th>TDS</th></tr></thead>
            <tbody>
              <tr><td>9H Ceramic</td><td>₹11,999</td><td>❌ No</td><td>Good</td></tr>
              <tr><td>10H Graphene</td><td>₹14,999</td><td>❌ No</td><td>Max</td></tr>
              <tr><td>Hybrid Front+Cera</td><td>₹32,000</td><td>✔ Nose</td><td>Max</td></tr>
              <tr><td>Full TPU PPF</td><td>₹49,999+</td><td>✔ 100%</td><td>Max</td></tr>
            </tbody>
          </table>`;
        div.appendChild(card);
      }

      if (opts.footer) {
        const f = document.createElement("div");
        f.className = "msg-footer";
        f.textContent = opts.footer;
        div.appendChild(f);
      }

      if (opts.buttons && opts.buttons.length) {
        const stack = document.createElement("div");
        stack.className = "btn-stack";
        opts.buttons.forEach((b) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "wa-btn";
          btn.textContent = b.label;
          btn.addEventListener("click", () => {
            stack.querySelectorAll("button").forEach(x => x.disabled = true);
            b.onClick();
          });
          stack.appendChild(btn);
        });
        div.appendChild(stack);
      }

      chatLog.appendChild(div);
      chatLog.scrollTop = chatLog.scrollHeight;
    }

    function updateInspector() {
      const n = FLOW[state.nodeId];
      document.getElementById("stNode").textContent = n ? `N${n.id} (${n.name})` : state.nodeId;
      document.getElementById("stAwait").textContent = state.awaitingNodeId ? `N${state.awaitingNodeId} (${FLOW[state.awaitingNodeId]?.data?.replyType || "Text"})` : "None (Click button/menu)";
      document.getElementById("st79548").textContent = state.fields.service_selected || "-";
      document.getElementById("st79549").textContent = state.fields.car_model || state.fields.vehicle_segment || "-";
      document.getElementById("st79551").textContent = state.fields.service_package_tier || "-";
      document.getElementById("st79552").textContent = state.fields.upsell_service || "-";
      document.getElementById("st79399").textContent = state.fields.preferred_appointment_date || state.fields.slotLabel || "-";

      const ev = document.getElementById("stEvents");
      ev.innerHTML = "";
      if (!state.labels.length && !state.alerts.length) {
        const span = document.createElement("span");
        span.style.cssText = "color:var(--muted);font-size:12.5px;";
        span.textContent = "No labels or alerts triggered yet.";
        ev.appendChild(span);
      } else {
        state.labels.forEach(l => {
          const b = document.createElement("span");
          b.className = "badge";
          b.textContent = `🏷️ ${l}`;
          ev.appendChild(b);
        });
        state.alerts.forEach(a => {
          const b = document.createElement("span");
          b.className = "badge";
          b.textContent = `📲 ${a}`;
          ev.appendChild(b);
        });
      }
      document.getElementById("stTrace").textContent = state.trace.join(" → ");
    }

    function applyCustomField(data) {
      if (data.customFieldIndex && data.customFieldSelectedOptionText) {
        state.fields[data.customFieldIndex] = data.customFieldSelectedOptionText;
      }
    }

    function openListMenu(keyboardNodeId, titleText) {
      const kb = FLOW[String(keyboardNodeId)];
      const sectionIds = kb?.outputs?.quickReplyOutput || [];
      dlgTitle.textContent = titleText || "Select Option";
      dlgBody.innerHTML = "";

      sectionIds.forEach(secId => {
        const sec = FLOW[String(secId)];
        const rowIds = sec?.outputs?.sectionOutputRows || [];
        rowIds.forEach(rId => {
          const row = FLOW[String(rId)];
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "row-btn";
          const t = document.createElement("div");
          t.className = "row-title";
          t.textContent = row.data.title || "Option";
          const d = document.createElement("div");
          d.className = "row-desc";
          d.textContent = row.data.description || "";
          btn.appendChild(t);
          btn.appendChild(d);
          btn.addEventListener("click", () => {
            listDialog.close();
            addMsg("user", row.data.title);
            applyCustomField(row.data);
            if (row.data.title && row.data.title.includes("AM") || row.data.title.includes("PM")) {
              state.fields.slotLabel = row.data.title;
            }
            const nextId = row.outputs?.rowOutput?.[0];
            if (nextId) visit(nextId);
          });
          dlgBody.appendChild(btn);
        });
      });
      listDialog.showModal();
    }

    function visit(nid) {
      const id = String(nid);
      const n = FLOW[id];
      if (!n) return;
      state.nodeId = id;
      state.awaitingNodeId = null;
      state.carRetryCount = 0;
      photoBtn.style.display = "none";
      state.trace.push(`N${id}`);
      updateInspector();

      const t = n.name;
      const d = n.data || {};

      if (t === "Start Bot Flow") {
        const nxt = n.outputs?.referenceOutput?.[0];
        if (nxt) visit(nxt);
        return;
      }

      if (t === "Text") {
        addMsg("bot", interpolate(d.textMessage || ""), { header: `Node ${id}` });
        const nxt = n.outputs?.textOutput?.[0];
        if (nxt) visit(nxt);
        return;
      }

      if (t === "Label Assign") {
        const lbl = d.labelAssignText || "TAG_APPLIED";
        if (!state.labels.includes(lbl)) state.labels.push(lbl);
        addMsg("sys", `CRM Label Applied: ${lbl}`);
        updateInspector();
        const nxt = n.outputs?.labelAssignOutput?.[0];
        if (nxt) visit(nxt);
        return;
      }

      if (t === "Notify Contact") {
        const mob = d.notifyCustomMobile || "Studio Manager";
        state.alerts.push(`Alert sent -> ${mob}`);
        addMsg("sys", `Webhook Alert Dispatched to ${mob}`);
        updateInspector();
        const nxt = n.outputs?.notifyContactOutput?.[0];
        if (nxt) visit(nxt);
        return;
      }

      if (t === "User Input Flow Single") {
        state.awaitingNodeId = id;
        const isImg = d.replyType === "Image";
        photoBtn.style.display = isImg ? "inline-block" : "none";
        textInput.placeholder = isImg ? "Click 📷 Photo or type photo note..." : "Type your car model (e.g. Creta N-Line)...";
        addMsg("bot", interpolate(d.question || "Please reply:"), { header: `Node ${id} • Free-Text Input` });
        updateInspector();
        return;
      }

      if (t === "Open AI") {
        const raw = (state.fields.car_model || "").trim().toLowerCase();
        const luxurySports = /mustang|porsche|bmw|mercedes|benz|audi|lexus|volvo|defender|fortuner|endeavour|camry|octavia|superb|tiguan|kodiaq|velar|evoque|jeep|wrangler|carnival|vellfire|z4|ferrari|lamborghini|mini cooper|gloster/;
        const midSuv = /creta|seltos|thar|xuv|scorpio|harrier|safari|grand vitara|hyryder|elevate|kushaq|taigun|hector|astor|compass|innova|carens|ertiga|xl6|brezza|nexon|venue|sonet|punch|fronx|ecosport/;
        const hatchSedan = /swift|baleno|i20|i10|alto|wagonr|celerio|ignis|dzire|city|verna|amaze|ciaz|slavia|virtus|aura|tiago|tigor|altroz|glanza|jazz|polo|rapid/;
        const invalidInput = /^(black|white|red|blue|silver|grey|gray|green|car|my car|tr|bw|na|none|test|\\W*)$/.test(raw) || raw.length < 3;

        if (luxurySports.test(raw)) {
          state.fields.vehicle_segment = "Sports / Luxury SUV";
          addMsg("sys", `Open AI: Mapped "${state.fields.car_model}" -> Sports / Luxury SUV (skipping N20)`);
          visit("213");
          return;
        }
        if (midSuv.test(raw)) {
          state.fields.vehicle_segment = "Mid-SUV (Creta/Thar)";
          addMsg("sys", `Open AI: Mapped "${state.fields.car_model}" -> Mid-SUV (skipping N20)`);
          visit("212");
          return;
        }
        if (hatchSedan.test(raw)) {
          state.fields.vehicle_segment = "Hatch / Sedan";
          addMsg("sys", `Open AI: Mapped "${state.fields.car_model}" -> Hatch / Sedan (skipping N20)`);
          visit("211");
          return;
        }
        if (invalidInput && state.carRetryCount === 0) {
          state.carRetryCount = 1;
          state.awaitingNodeId = "21";
          textInput.placeholder = "Enter brand & model (e.g. Ford Mustang, Creta)...";
          addMsg("bot", "Please share your car's brand and model (e.g., Ford Mustang, Creta, Swift) so I can give you exact pricing.", { header: "Open AI · Clarify Car Model" });
          updateInspector();
          return;
        }
        addMsg("sys", `Open AI: Could not auto-classify "${state.fields.car_model}" -> Fallback to N20 segment buttons`);
        const nxt = n.outputs?.openaiOutput?.[0];
        if (nxt) visit(nxt);
        return;
      }

      if (t === "Interactive") {
        const btnIds = n.outputs?.interactiveOutputButton || [];
        const listIds = n.outputs?.interactiveOutputListMessage || [];
        const buttons = [];

        btnIds.forEach(bId => {
          const bNode = FLOW[String(bId)];
          buttons.push({
            label: bNode.data.buttonText || "Option",
            onClick: () => {
              addMsg("user", bNode.data.buttonText || "Option");
              applyCustomField(bNode.data);
              const nextId = bNode.outputs?.buttonOutput?.[0];
              if (nextId) visit(nextId);
            }
          });
        });

        listIds.forEach(kbId => {
          buttons.push({
            label: "☰ Open Interactive Menu",
            onClick: () => openListMenu(kbId, d.headerText || "Select Option")
          });
        });

        let imageSrc = null;
        if (["3411", "3412", "3421", "3422", "3431", "3432"].includes(id)) imageSrc = "../../chatsyncs/media/tpu_ppf_table.jpg";
        if (id === "371") imageSrc = "../../chatsyncs/media/custom_seat_covers.jpg";
        if (id === "82") imageSrc = "../../chatsyncs/media/ceramic_graphene_tiers.jpg";

        addMsg("bot", interpolate(d.textMessage || ""), {
          header: d.headerText,
          footer: d.footerText,
          imageSrc,
          isComparisonCard: id === "820" || id === "3020",
          buttons
        });
      }
    }

    function submitUserText(val) {
      const text = val.trim();
      if (!text) return;
      addMsg("user", text);
      if (state.awaitingNodeId) {
        const n = FLOW[state.awaitingNodeId];
        if (n.data.customField === "79549" || n.data.customFieldSelectedOptionText === "car_model") {
          state.fields.car_model = text;
        }
        const nxt = n.outputs?.userInputFlowSingleOutputFinalReply?.[0];
        state.awaitingNodeId = null;
      state.carRetryCount = 0;
        photoBtn.style.display = "none";
        textInput.placeholder = "Type message / car model / photo note...";
        if (nxt) visit(nxt);
      } else {
        resetAndStart("1", text);
      }
    }

    function resetAndStart(startId = "1", initialUserMsg = null) {
      chatLog.innerHTML = "";
      state.awaitingNodeId = null;
      state.carRetryCount = 0;
      state.labels = [];
      state.alerts = [];
      state.trace = [];
      state.fields = {
        phone_number: "+91 98765 43210",
        service_selected: "",
        car_model: "",
        vehicle_segment: "",
        service_package_tier: "",
        upsell_service: "",
        preferred_appointment_date: "",
        slotLabel: ""
      };
      if (initialUserMsg) addMsg("user", initialUserMsg);
      visit(startId);
    }

    document.getElementById("composerForm").addEventListener("submit", (e) => {
      e.preventDefault();
      const v = textInput.value;
      textInput.value = "";
      submitUserText(v);
    });

    photoBtn.addEventListener("click", () => {
      submitUserText("[Uploaded 2 clear damage photos]");
    });

    document.getElementById("resetBtn").addEventListener("click", () => resetAndStart("1"));
    document.getElementById("dlgClose").addEventListener("click", () => listDialog.close());
    document.querySelectorAll("[data-jump]").forEach(btn => {
      btn.addEventListener("click", () => resetAndStart(btn.dataset.jump));
    });

    resetAndStart("1", "Hi");
  </script>
</body>
</html>
"""

final_html = HTML_TEMPLATE.replace("__EMBEDDED_JSON__", embedded_json)
with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(final_html)

print(f"Generated {OUT_HTML} ({len(compact_nodes)} nodes embedded, {len(final_html)} bytes).")
