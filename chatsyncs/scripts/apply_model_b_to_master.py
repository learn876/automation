import copy
import json
import os
import shutil
import uuid

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
FLOW_TXT = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_master_consultative_funnel.txt")
FLOW_JSON = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_master_consultative_funnel.json")
BACKUP_JSON = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_master_consultative_funnel.backup1.json")
EXPORT_FILE = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_user_full_export.json")
CONTRACT_FILE = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "flow_contract.json")


def uid():
    return uuid.uuid4().hex[:13]


def load_templates():
    with open(EXPORT_FILE, "r", encoding="utf-8") as f:
        export_data = json.load(f)
    templates = {}
    for n in export_data["nodes"].values():
        name = n.get("name")
        if name and name not in templates:
            templates[name] = copy.deepcopy(n)
    return templates


def create_node(templates, node_type, nid, pos):
    t = copy.deepcopy(templates[node_type])
    t["id"] = int(nid)
    t["position"] = pos
    for s in t.get("inputs", {}).values():
        s["connections"] = []
    for s in t.get("outputs", {}).values():
        s["connections"] = []
    d = t.get("data", {})
    for k in ("uniqueId", "postbackId", "xitFbpostbackId", "newPostbackId"):
        if k in d:
            d[k] = uid()
    return t


def connect(nodes, src_id, src_socket, tgt_id, tgt_socket):
    src_s = str(src_id)
    tgt_s = str(tgt_id)
    out_conns = nodes[src_s]["outputs"][src_socket]["connections"]
    if not any(c["node"] == int(tgt_id) and c["input"] == tgt_socket for c in out_conns):
        out_conns.append({"node": int(tgt_id), "input": tgt_socket, "data": []})
    in_conns = nodes[tgt_s]["inputs"][tgt_socket]["connections"]
    if not any(c["node"] == int(src_id) and c["output"] == src_socket for c in in_conns):
        in_conns.append({"node": int(src_id), "output": src_socket, "data": []})


def disconnect(nodes, src_id, src_socket, tgt_id, tgt_socket):
    src_s = str(src_id)
    tgt_s = str(tgt_id)
    nodes[src_s]["outputs"][src_socket]["connections"] = [
        c for c in nodes[src_s]["outputs"][src_socket]["connections"]
        if not (c["node"] == int(tgt_id) and c["input"] == tgt_socket)
    ]
    nodes[tgt_s]["inputs"][tgt_socket]["connections"] = [
        c for c in nodes[tgt_s]["inputs"][tgt_socket]["connections"]
        if not (c["node"] == int(src_id) and c["output"] == src_socket)
    ]


def make_interactive(templates, nid, pos, body, header="Sri Dazzling Detailers", footer="Karmanghat"):
    n = create_node(templates, "Interactive", nid, pos)
    n["data"]["headerText"] = header
    n["data"]["textMessage"] = body
    n["data"]["footerText"] = footer
    n["data"]["delaySec"] = 1
    n["data"]["delayReplyFor"] = 1
    return n


def make_button(templates, nid, pos, title, field_name=None, field_id=None, field_val=None):
    assert len(title) <= 20, f"Button title too long ({len(title)}): {title}"
    n = create_node(templates, "Inline Button", nid, pos)
    n["data"]["buttonText"] = title
    if field_name and field_id and field_val:
        n["data"]["customFieldIndex"] = field_name
        n["data"]["customFieldIndexTitle"] = field_name
        n["data"]["customFieldId"] = str(field_id)
        n["data"]["customFieldSelectedOptionText"] = field_val
    return n


def make_row(templates, nid, pos, title, desc):
    assert len(title) <= 24, f"Row title too long ({len(title)}): {title}"
    assert len(desc) <= 72, f"Row desc too long ({len(desc)}): {desc}"
    n = create_node(templates, "Rows", nid, pos)
    n["data"]["title"] = title
    n["data"]["description"] = desc
    return n


def main():
    if not os.path.exists(BACKUP_JSON):
        shutil.copy2(FLOW_JSON, BACKUP_JSON)

    with open(BACKUP_JSON, "r", encoding="utf-8") as f:
        flow = json.load(f)

    templates = load_templates()
    nodes = flow["nodes"]

    # 1. Fix existing audit errors & N3 duplicate text
    if "3" in nodes and "Karmanghat, Hyderabad · Karmanghat, Hyderabad" in nodes["3"]["data"].get("textMessage", ""):
        nodes["3"]["data"]["textMessage"] = nodes["3"]["data"]["textMessage"].replace(
            "Karmanghat, Hyderabad · Karmanghat, Hyderabad", "Karmanghat, Hyderabad"
        )
    nodes["16"]["data"]["title"] = "7. Studio & Hotline"
    nodes["41"]["data"]["textMessage"] = (
        "Please select your preferred 45-minute bay inspection slot below. "
        "Your VIP pass (#VIP-INSPECTION-KGH) locks immediately in WhatsApp."
    )
    nodes["41"]["data"]["delaySec"] = 1
    nodes["41"]["data"]["delayReplyFor"] = 1

    # 2. Feature 1: Node 21 Free-Text car_model Capture (User Input Flow Single -> 79549)
    n21 = create_node(templates, "User Input Flow Single", 21, [900, 100])
    n21["data"]["questionType"] = "Free Keyboard Input"
    n21["data"]["question"] = "Which car model do you drive? (e.g. Creta, Thar, Seltos, BMW 3-Series)"
    n21["data"]["replyType"] = "Text"
    n21["data"]["replyTypeSelectedOptionText"] = "Text"
    n21["data"]["customField"] = "79549"
    n21["data"]["customFieldSelectedOptionText"] = "car_model"
    nodes["21"] = n21

    # Rewire Node 10, 53, 61 -> Node 21 -> Node 20
    for src_id, sock in [("10", "rowOutput"), ("53", "buttonOutput"), ("61", "buttonOutput")]:
        if src_id in nodes:
            disconnect(nodes, src_id, sock, 20, "interactiveInput")
            connect(nodes, src_id, sock, 21, "userInputFlowSingleInput")
    # Open AI Smart Classifier Node (N215) between N21 and N20
    n215 = create_node(templates, "Open AI", 215, [1060, 100])
    n215["data"]["textMessage"] = (
        "Classify the customer's car model ({{car_model}}) into: Hatch / Sedan, Mid-SUV, or Sports / Luxury SUV "
        "(map sports cars like Ford Mustang, Porsche, BMW Z4 to Sports / Luxury SUV). "
        "If {{car_model}} is valid, skip segment selection and go straight to vehicle age. "
        "If invalid or color-only (e.g. 'black car', 'tr', 'bw'), ask once for brand & model; on 2nd invalid reply, show segment buttons."
    )
    nodes["215"] = n215
    connect(nodes, 21, "userInputFlowSingleOutputFinalReply", 215, "openaiInput")
    connect(nodes, 215, "openaiOutput", 20, "interactiveInput")

    nodes["20"]["data"]["textMessage"] = (
        "Got it for your {{car_model}}! Confirm your vehicle category below so we load exact PPF & warranty pricing:"
    )
    if "203" in nodes:
        nodes["203"]["data"]["buttonText"] = "Sports / Luxury SUV"
        nodes["203"]["data"]["customFieldSelectedOptionText"] = "Sports / Luxury SUV"

    # Carry {{car_model}} into N211, N212, N213
    for age_id in ("211", "212", "213"):
        if age_id in nodes:
            nodes[age_id]["data"]["textMessage"] = (
                "Is your {{car_model}} brand new from the showroom, or has it been driven for 6+ months?"
            )

    # N3411-N3432 Option A (Image header + concise copy across all 3 segments)
    ppf_rates = {
        "3411": "₹49,999 – ₹54,999",
        "3412": "₹49,999 – ₹54,999",
        "3421": "₹54,999 – ₹59,999",
        "3422": "₹54,999 – ₹59,999",
        "3431": "₹59,999 – ₹69,999",
        "3432": "₹59,999 – ₹69,999",
    }
    for ppf_id, rate in ppf_rates.items():
        if ppf_id in nodes:
            nodes[ppf_id]["data"]["headerType"] = "image"
            nodes[ppf_id]["data"]["textMessage"] = (
                f"Here is our 5-Year Self-Healing TPU PPF plan for your {{{{car_model}}}} ({rate}). "
                "It stops stone chips, heals light scratches in sunlight, and includes a free paint check. Want to go ahead?"
            )

    # N371 Option A (Simple English + Seat Covers Image)
    if "371" in nodes:
        nodes["371"]["data"]["headerType"] = "image"
        nodes["371"]["data"]["headerText"] = "Custom Seat Covers"
        nodes["371"]["data"]["textMessage"] = (
            "Want to protect your {{car_model}}'s original seats too? "
            "We make custom-fit leatherette seat covers (₹5,500 – ₹8,500) that guard against spills and daily wear. "
            "Would you like to check seat designs during your visit?"
        )

    # N40 Option A (Clean Booking CTAs)
    n40_btns = [
        ("401", "Tomorrow", "Tomorrow"),
        ("402", "This Weekend", "This Weekend"),
        ("403", "Pick Another Day", "Pick Another Day"),
    ]
    for bid, btxt, fval in n40_btns:
        if bid in nodes:
            nodes[bid]["data"]["buttonText"] = btxt
            nodes[bid]["data"]["customFieldSelectedOptionText"] = fval

    # N481-N486 Option A (Minimalist Premium Confirmation Card, no clutter)
    slot_times = {
        "481": "10:00 AM – 10:45 AM",
        "482": "11:15 AM – 12:00 PM",
        "483": "12:15 PM – 01:00 PM",
        "484": "02:00 PM – 02:45 PM",
        "485": "03:15 PM – 04:00 PM",
        "486": "04:30 PM – 05:15 PM",
    }
    for sid, stime in slot_times.items():
        if sid in nodes:
            nodes[sid]["data"]["textMessage"] = (
                "✅ *Booking Confirmed — Sri Dazzling Detailers*\n\n"
                "*Car:* {{car_model}}\n"
                "*Service:* {{service_selected}} ({{service_package_tier}})\n"
                "*Add-on:* {{upsell_service}}\n"
                f"*Slot:* {stime}\n\n"
                "📍 Beside Orange Estella, Karmanghat (https://maps.app.goo.gl/6a15yF2YxZ5v4s9x8)\n"
                "📅 Add to Calendar: https://calendar.google.com/calendar/render?action=TEMPLATE&text=Sri+Dazzling+Paint+Audit&location=Sri+Dazzling+Detailers+Karmanghat\n"
                "📞 Studio Hotline: +91 90305 63413"
            )

    # 3. Feature 2: Model B Stage 2 Upfront Demystifier (replaces Node 83 reactive ambush)
    disconnect(nodes, 11, "rowOutput", 80, "interactiveInput")

    n810 = make_interactive(
        templates, 810, [1100, 600],
        "Namaste Sir/Ma'am! 🙏 9H Ceramic starts at ₹11,999 and 10H Graphene at ₹14,999. "
        "Most owners ask: 'Will Ceramic stop stone chips?' Want a 30-sec Ceramic vs. Graphene vs. TPU PPF breakdown?"
    )
    n811 = make_button(templates, 811, [1400, 520], "Yes, Show Breakdown")
    n812 = make_button(templates, 812, [1400, 620], "Select 9H Ceramic", "service_package_tier", 79551, "9H Quartz Ceramic (3-Year)")
    n813 = make_button(templates, 813, [1400, 720], "Select 10H Graphene", "service_package_tier", 79551, "10H Graphene Matrix (5-Year)")

    n820 = make_interactive(
        templates, 820, [1750, 520],
        "Ceramic gives liquid-glass gloss & borewell TDS defense, but only 180um Self-Healing TPU absorbs gravel & scratches. "
        "Hybrid Front + Ceramic is ₹32,000; Full TPU PPF is ₹49,999+. Which fits your driving?"
    )
    n820["data"]["headerType"] = "image"
    n821 = make_button(templates, 821, [2050, 440], "Full TPU PPF", "service_selected", 79548, "Paint Protection PPF")
    n822 = make_button(templates, 822, [2050, 540], "Hybrid Front + Cera", "service_package_tier", 79551, "Hybrid Front PPF + Ceramic")
    n823 = make_button(templates, 823, [2050, 640], "Explore Other Tiers")

    n825 = make_interactive(
        templates, 825, [2350, 540],
        "Smart choice! Hybrid Front TPU + 9H Ceramic (₹32,000) shields your bumper/bonnet from ORR gravel while keeping full-body gloss. "
        "Ready to lock your ₹0 paint inspection slot?"
    )
    n826 = make_button(templates, 826, [2650, 540], "Book ₹0 Bay Audit")

    for nid, node in [(810, n810), (811, n811), (812, n812), (813, n813), (820, n820), (821, n821), (822, n822), (823, n823), (825, n825), (826, n826)]:
        nodes[str(nid)] = node

    connect(nodes, 11, "rowOutput", 810, "interactiveInput")
    connect(nodes, 810, "interactiveOutputButton", 811, "buttonInput")
    connect(nodes, 810, "interactiveOutputButton", 812, "buttonInput")
    connect(nodes, 810, "interactiveOutputButton", 813, "buttonInput")
    connect(nodes, 811, "buttonOutput", 820, "interactiveInput")
    connect(nodes, 812, "buttonOutput", 80, "interactiveInput")
    connect(nodes, 813, "buttonOutput", 80, "interactiveInput")
    connect(nodes, 820, "interactiveOutputButton", 821, "buttonInput")
    connect(nodes, 820, "interactiveOutputButton", 822, "buttonInput")
    connect(nodes, 820, "interactiveOutputButton", 823, "buttonInput")
    connect(nodes, 821, "buttonOutput", 21, "userInputFlowSingleInput")
    connect(nodes, 822, "buttonOutput", 825, "interactiveInput")
    connect(nodes, 825, "interactiveOutputButton", 826, "buttonInput")
    disconnect(nodes, 826, "buttonOutput", 40, "interactiveInput")
    connect(nodes, 823, "buttonOutput", 80, "interactiveInput")

    # N3020: Image comparison + remove divider lines
    if "3020" in nodes:
        nodes["3020"]["data"]["headerType"] = "image"
        nodes["3020"]["data"]["headerText"] = "PPF vs Ceramic"
        nodes["3020"]["data"]["textMessage"] = (
            "Here is a side-by-side comparison of Self-Healing TPU PPF vs. 9H/10H Ceramic Coating for your {{car_model}}. "
            "Which protection fits your driving best?"
        )

    # Enable image headers on ALL suggestion / upsell / comparison nodes
    for img_nid in ("54", "93", "101", "102", "111", "372"):
        if img_nid in nodes:
            nodes[img_nid]["data"]["headerType"] = "image"

    # CustomField completeness fixes on cross-branch buttons
    if "3022" in nodes:
        nodes["3022"]["data"]["customFieldIndex"] = "service_selected"
        nodes["3022"]["data"]["customFieldIndexTitle"] = "service_selected"
        nodes["3022"]["data"]["customFieldId"] = "79548"
        nodes["3022"]["data"]["customFieldSelectedOptionText"] = "Ceramic & Graphene Coating"

    if "61" in nodes:
        nodes["61"]["data"]["customFieldIndex"] = "service_selected"
        nodes["61"]["data"]["customFieldIndexTitle"] = "service_selected"
        nodes["61"]["data"]["customFieldId"] = "79548"
        nodes["61"]["data"]["customFieldSelectedOptionText"] = "Paint Protection PPF"

    # N372: Remove divider lines & simplify English (₹1,999 per KB)
    if "372" in nodes:
        nodes["372"]["data"]["headerType"] = "image"
        nodes["372"]["data"]["headerText"] = "Interior Steam Spa"
        nodes["372"]["data"]["textMessage"] = (
            "Exterior PPF noted! Since your {{car_model}} is daily driven, want to add our Deep Interior Steam Spa (₹1,999) "
            "to sanitize seats, AC vents, and carpets while your car is in?"
        )

    # N82: Image comparison table for 9H Quartz vs 10H Graphene
    if "82" in nodes:
        nodes["82"]["data"]["headerType"] = "image"
        nodes["82"]["data"]["headerText"] = "Coating Tiers"
        nodes["82"]["data"]["textMessage"] = (
            "Here is how our 9H Quartz Ceramic (₹11,999–₹12,999) and 10H Graphene (₹14,999) compare — "
            "both include 3-stage paint correction. Which would you like?"
        )

    # N83 & N89: Standardize to ₹1,999 (Knowledge Base) + fix N83 header mismatch
    if "89" in nodes:
        nodes["89"]["data"]["buttonText"] = "Add Steam (+₹1,999)"
        nodes["89"]["data"]["customFieldIndex"] = "upsell_service"
        nodes["89"]["data"]["customFieldIndexTitle"] = "upsell_service"
        nodes["89"]["data"]["customFieldId"] = "79552"
        nodes["89"]["data"]["customFieldSelectedOptionText"] = "Interior Steam Spa (+₹1,999)"

    nodes["83"]["data"]["headerText"] = "Interior Steam Spa"
    nodes["83"]["data"]["textMessage"] = (
        "Your coating tier is noted! Would you like to lock your complimentary ₹0 paint audit slot now, "
        "or add Interior Steam Spa (+₹1,999)?"
    )

    # 4. Feature 3: Node 220 Damage Photo Triage (NEEDS_PDR_AUDIT)
    disconnect(nodes, 12, "rowOutput", 90, "interactiveInput")

    n220 = make_interactive(
        templates, 220, [1100, 1050],
        "To check whether your original factory paint (90-110 microns) can be saved without repainting, "
        "what is the paint condition at the damaged area?"
    )
    n2201 = make_button(templates, 2201, [1400, 980], "Dent (Paint Intact)", "service_package_tier", 79551, "PDR Paintless Repair")
    n2202 = make_button(templates, 2202, [1400, 1100], "Paint Chipped", "service_package_tier", 79551, "Full Panel Oven Paint")

    n221 = create_node(templates, "User Input Flow Single", 221, [1700, 980])
    n221["data"]["questionType"] = "Free Keyboard Input"
    n221["data"]["question"] = "Great! If clear coat isn't cracked, Paintless Dent Removal (PDR) can massage it out. Please share 1-2 clear photos."
    n221["data"]["replyType"] = "Image"
    n221["data"]["replyTypeSelectedOptionText"] = "Image"

    n222 = create_node(templates, "User Input Flow Single", 222, [1700, 1100])
    n222["data"]["questionType"] = "Free Keyboard Input"
    n222["data"]["question"] = "Understood. If metal is exposed, computerized panel painting or touch-up blending is needed. Please share 1-2 clear photos."
    n222["data"]["replyType"] = "Image"
    n222["data"]["replyTypeSelectedOptionText"] = "Image"

    n224 = create_node(templates, "Label Assign", 224, [2050, 1040])
    n224["data"]["labelIds"] = [473661]
    n224["data"]["labelIdTextsArray"] = ["NEEDS_PDR_AUDIT"]
    n224["data"]["labelAssignText"] = "NEEDS_PDR_AUDIT"

    n225 = create_node(templates, "Notify Contact", 225, [2300, 1040])
    n225["data"]["notifyRecipientType"] = "custom_mobile"
    n225["data"]["notifyCustomMobile"] = "+919030563413"

    # Option 1: Remove superseded old Bodyshop nodes N90-N92 & N94-N99, keep & wire N93 upsell!
    for dead_id in ("90", "91", "92", "94", "95", "96", "97", "98", "99"):
        if dead_id in nodes:
            for src_id, src_node in list(nodes.items()):
                for s_name, s_obj in src_node.get("outputs", {}).items():
                    s_obj["connections"] = [c for c in s_obj["connections"] if str(c["node"]) != dead_id]
                for s_name, s_obj in src_node.get("inputs", {}).items():
                    s_obj["connections"] = [c for c in s_obj["connections"] if str(c["node"]) != dead_id]
            del nodes[dead_id]

    if "93" in nodes:
        nodes["93"]["inputs"]["interactiveInput"]["connections"] = []
        nodes["93"]["data"]["headerType"] = "image"

    n226 = make_interactive(
        templates, 226, [2550, 1040],
        "Photos received! Our master painter is evaluating if this qualifies for factory-paint-saving PDR. "
        "Let's capture your car model and lock your priority inspection slot."
    )
    n227 = make_button(templates, 227, [2850, 1040], "Enter Car Model")

    n228 = create_node(templates, "User Input Flow Single", 228, [3120, 1040])
    n228["data"]["questionType"] = "Free Keyboard Input"
    n228["data"]["question"] = "Which car model & year do you drive? (e.g. Creta 2023, Ford Mustang)"
    n228["data"]["replyType"] = "Text"
    n228["data"]["replyTypeSelectedOptionText"] = "Text"
    n228["data"]["customField"] = "79549"
    n228["data"]["customFieldSelectedOptionText"] = "car_model"

    for nid, node in [(220, n220), (2201, n2201), (2202, n2202), (221, n221), (222, n222), (224, n224), (225, n225), (226, n226), (227, n227), (228, n228)]:
        nodes[str(nid)] = node

    connect(nodes, 12, "rowOutput", 220, "interactiveInput")
    connect(nodes, 220, "interactiveOutputButton", 2201, "buttonInput")
    connect(nodes, 220, "interactiveOutputButton", 2202, "buttonInput")
    connect(nodes, 2201, "buttonOutput", 221, "userInputFlowSingleInput")
    connect(nodes, 2202, "buttonOutput", 222, "userInputFlowSingleInput")
    connect(nodes, 221, "userInputFlowSingleOutputFinalReply", 224, "labelAssignInput")
    connect(nodes, 222, "userInputFlowSingleOutputFinalReply", 224, "labelAssignInput")
    connect(nodes, 224, "labelAssignOutput", 225, "notifyContactInput")
    connect(nodes, 225, "notifyContactOutput", 226, "interactiveInput")
    connect(nodes, 226, "interactiveOutputButton", 227, "buttonInput")
    connect(nodes, 227, "buttonOutput", 228, "userInputFlowSingleInput")
    connect(nodes, 228, "userInputFlowSingleOutputFinalReply", 93, "interactiveInput")

    # 5. Feature 4: On-Canvas 3A Objection Loops (O1-O10) & 12-Service Convergence Hub
    n900 = make_interactive(
        templates, 900, [1100, 1550],
        "Have a question about PPF, Ceramic, Hyderabad borewell water, or pricing? Pick a topic below for an instant studio answer:"
    )
    n901 = create_node(templates, "Keyboard", 901, [1400, 1550])
    n902 = create_node(templates, "Sections", 902, [1650, 1550])
    n902["data"]["sectionTitle"] = "Common Studio Questions"

    nodes["900"] = n900
    nodes["901"] = n901
    nodes["902"] = n902
    connect(nodes, 900, "interactiveOutputListMessage", 901, "quickReplyInput")
    connect(nodes, 901, "quickReplyOutput", 902, "sectionInput")

    objections = [
        ("O1: Ram Koti 20k PPF?", "Why ₹50k TPU vs ₹20k roadside PVC",
         "Roadside ₹20k PVC yellows and cracks in 90 days of 43C Hyderabad heat, risking paint peel. Our 180um Aliphatic TPU self-heals with a 5-10 yr warranty."),
        ("O2: Just Repaint Later?", "Spinny/Cars24 >160um resale penalty",
         "Repainting pushes thickness above 160um. Spinny & Cars24 flag repainted panels as accidental and cut ₹1.5L-₹2L off resale. PPF preserves 90-110um OEM paint."),
        ("O3: Dealer Free Teflon?", "Showroom wax vs 9H Quartz Ceramic",
         "Dealer Teflon is paraffin wax that washes off in 3-4 weeks. True 9H Quartz / 10H Graphene bonds chemically for 3-5 yrs against UV and bird droppings."),
        ("O4: Summer Yellowing?", "43C Hyderabad heat & UV resistance",
         "Cheap PVC yellows in sun. We use optical-grade Aliphatic TPU with UV inhibitors and back it with a written studio warranty against yellowing or peeling."),
        ("O5: Borewell Water?", "600-900 TDS mineral etching defense",
         "Hyderabad borewell water (600-900 TDS) etches bare clear coat. 10H Graphene & Ceramic-coated TPU create a hydrophobic barrier so minerals wipe off safely."),
        ("O6: Bike PPF Price?", "Why ₹12k-₹18k for Superbike armor",
         "Superbike tanks and fairings have complex curves requiring custom-plotted TPU. Tank-only TPU starts at ₹4,000; full armor protects OEM decals & paint."),
        ("O7: Safe PPF Removal?", "Does removing PPF hurt OEM paint?",
         "Our Aliphatic TPU uses clean acrylic adhesive. When steamed off professionally, your 90-110um factory paint underneath looks showroom-fresh with zero residue."),
        ("O8: Exact Time Hours?", "Why inspection sets completion time",
         "Swirl depth and panel prep vary per vehicle. Our 15-min digital paint-depth audit gives you an exact completion timestamp and written job card before work starts."),
        ("O9: Film Lift Warranty?", "6-month edge lift & bubble cover",
         "Every PPF job includes a free 7-day edge check, annual topcoat inspection, and a dedicated studio warranty reserve so any edge lift is fixed free."),
        ("O10: Front-Only PPF?", "Hybrid Front TPU + Ceramic option",
         "Yes! Our ₹32,000 Hybrid Front + Ceramic wraps your stone-chip zones (bumper, bonnet, ORVMs) in 180um TPU and coats the rest in 9H Ceramic."),
    ]

    # Add a row in main menu (Section 5) to open the Objection / FAQ Hub (Node 900)
    n17 = make_row(templates, 17, [800, 1550], "8. Price & Quality FAQ", "Compare TPU vs PVC, Borewell TDS, Resale & Warranty")
    nodes["17"] = n17
    connect(nodes, 5, "sectionOutputRows", 17, "rowInput")
    connect(nodes, 17, "rowOutput", 900, "interactiveInput")

    # Shared forward targets for all 10 objection responses (strict DAG, no backward loops)
    n950 = make_button(templates, 950, [2650, 1500], "Book ₹0 Paint Audit", "service_selected", 79548, "Complimentary Paint Audit")
    n951 = make_button(templates, 951, [2650, 1620], "Enter Car Model", "service_selected", 79548, "Paint Protection PPF")
    n952 = create_node(templates, "User Input Flow Single", 952, [2950, 1500])
    n952["data"]["questionType"] = "Free Keyboard Input"
    n952["data"]["question"] = "Which car model will you bring for your ₹0 studio paint audit? (e.g. Creta, Ford Mustang)"
    n952["data"]["replyType"] = "Text"
    n952["data"]["replyTypeSelectedOptionText"] = "Text"
    n952["data"]["customField"] = "79549"
    n952["data"]["customFieldSelectedOptionText"] = "car_model"
    nodes["950"] = n950
    nodes["951"] = n951
    nodes["952"] = n952
    connect(nodes, 950, "buttonOutput", 952, "userInputFlowSingleInput")
    connect(nodes, 826, "buttonOutput", 952, "userInputFlowSingleInput")
    connect(nodes, 952, "userInputFlowSingleOutputFinalReply", 40, "interactiveInput")
    connect(nodes, 951, "buttonOutput", 21, "userInputFlowSingleInput")

    # Ensure Wash Bay path (N55, N56) captures car_model (N952 -> N40)
    for wash_btn in ("55", "56"):
        if wash_btn in nodes:
            disconnect(nodes, wash_btn, "buttonOutput", 40, "interactiveInput")
            connect(nodes, wash_btn, "buttonOutput", 952, "userInputFlowSingleInput")

    for idx, (row_title, row_desc, body) in enumerate(objections):
        row_id = 910 + idx
        resp_id = 930 + idx
        y = 1350 + idx * 90
        r = make_row(templates, row_id, [1950, y], row_title, row_desc)
        resp = make_interactive(templates, resp_id, [2250, y], body)
        nodes[str(row_id)] = r
        nodes[str(resp_id)] = resp
        connect(nodes, 902, "sectionOutputRows", row_id, "rowInput")
        connect(nodes, row_id, "rowOutput", resp_id, "interactiveInput")
        connect(nodes, resp_id, "interactiveOutputButton", 950, "buttonInput")
        connect(nodes, resp_id, "interactiveOutputButton", 951, "buttonInput")

    # Write both .txt and .json identically
    payload = json.dumps(flow, indent=2, ensure_ascii=False)
    with open(FLOW_TXT, "w", encoding="utf-8") as f:
        f.write(payload)
    with open(FLOW_JSON, "w", encoding="utf-8") as f:
        f.write(payload)

    # Update flow_contract.json to document new custom field usage and label
    with open(CONTRACT_FILE, "r", encoding="utf-8") as f:
        contract = json.load(f)
    contract["flow_engine"]["total_nodes"] = len(nodes)
    contract["custom_fields"]["vehicle_segment"]["description"] = (
        "Customer car_model (Node 21 free-text) or vehicle size classification"
    )
    if "Hybrid Front PPF + Ceramic" not in contract["custom_fields"]["service_package_tier"]["allowed_values"]:
        contract["custom_fields"]["service_package_tier"]["allowed_values"].append("Hybrid Front PPF + Ceramic")
    contract["chat_labels"]["needs_pdr_audit"] = 473661
    with open(CONTRACT_FILE, "w", encoding="utf-8") as f:
        json.dump(contract, f, indent=2, ensure_ascii=False)

    print(f"Successfully updated master flow ({len(nodes)} nodes) and flow_contract.json.")


if __name__ == "__main__":
    main()
