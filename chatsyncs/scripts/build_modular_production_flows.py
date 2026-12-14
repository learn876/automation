import json
import uuid
import sys
import copy

sys.stdout.reconfigure(encoding="utf-8")

def uid():
    return uuid.uuid4().hex[:13]

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
EXPORT_FILE = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_user_full_export.json")

with open(EXPORT_FILE, "r", encoding="utf-8") as f:
    authentic = json.load(f)

templates = {}
for nid, n in authentic["nodes"].items():
    name = n.get("name")
    if name not in templates:
        templates[name] = copy.deepcopy(n)

def create_base_node(node_type, nid, pos):
    t = copy.deepcopy(templates[node_type])
    t["id"] = int(nid)
    t["position"] = pos
    for s in t.get("inputs", {}).values():
        s["connections"] = []
    for s in t.get("outputs", {}).values():
        s["connections"] = []
    d = t.get("data", {})
    if "uniqueId" in d:
        d["uniqueId"] = uid()
    if "postbackId" in d:
        d["postbackId"] = uid()
    if "xitFbpostbackId" in d:
        d["xitFbpostbackId"] = uid()
    if "newPostbackId" in d:
        d["newPostbackId"] = uid()
    return t

def make_condition_node(nid, pos, target_phone="917893686581"):
    n = create_base_node("Condition", nid, pos)
    n["data"]["all_match"] = True
    n["data"]["any_match"] = False
    n["data"]["system_field_variable"] = ["phone_number"]
    n["data"]["system_field_variable_selected_texts"] = ["Phone Number"]
    n["data"]["system_field_operator"] = ["="]
    n["data"]["system_field_operator_selected_texts"] = ["Equal"]
    n["data"]["system_field_variable_value"] = [target_phone]
    return n

def connect(nodes, src_id, src_socket, tgt_id, tgt_socket):
    nodes[str(src_id)]["outputs"][src_socket]["connections"].append({
        "node": int(tgt_id),
        "input": tgt_socket,
        "data": []
    })
    nodes[str(tgt_id)]["inputs"][tgt_socket]["connections"].append({
        "node": int(src_id),
        "output": src_socket,
        "data": []
    })

def build_welcome_flow():
    nodes = {}
    
    # 1. Start Bot Flow
    n1 = create_base_node("Start Bot Flow", 1, [-400, 200])
    n1["data"]["title"] = "Sri Dazzling - 0. Welcome Concierge"
    n1["data"]["triggerKeyword"] = "hi, hello, hey, start, menu, namaste"
    n1["data"]["triggerMatchingType"] = "string"
    nodes["1"] = n1
    
    # 2. Whitelist Condition (phone == 917893686581)
    n2 = make_condition_node(2, [0, 200], "917893686581")
    nodes["2"] = n2
    connect(nodes, 1, "referenceOutput", 2, "conditionInput")
    
    # 3. Text Message (10-second smart delay + typing indicator)
    n3 = create_base_node("Text", 3, [400, 200])
    welcome_text = (
        "Namaste Sir/Ma'am! 🙏\n"
        "Welcome to Sri Dazzling Detailers (Independent Detailing Studio, Karmanghat, Hyderabad).\n\n"
        "We provide certified automotive preservation with climate-controlled bays and master technicians.\n\n"
        "Please reply with the number or keyword of the service you would like to explore:\n\n"
        "1️⃣ PPF (Paint Protection Film)\n"
        "2️⃣ 9H Ceramic & Graphene Coating\n"
        "3️⃣ Bodyshop & Paintless Dent Repair (PDR)\n"
        "4️⃣ Interior Deep Cleaning & Steam Spa\n"
        "5️⃣ Superbike & Royal Enfield Armor\n"
        "6️⃣ Foam Washes & Studio Bay Passes\n\n"
        "Or simply reply with your vehicle model and requirement!"
    )
    n3["data"]["textMessage"] = welcome_text
    n3["data"]["delaySec"] = 10
    n3["data"]["delayReplyFor"] = 10
    n3["data"]["IsTypingOnDisplayChecked"] = True
    nodes["3"] = n3
    connect(nodes, 2, "conditionOutputTrue", 3, "textInput")
    
    return {"id": 0, "nodes": nodes}

def build_service_flow(flow_num, title, keywords, body_text, buttons_list, confirmations_list):
    nodes = {}
    
    # 1. Start Bot Flow
    n1 = create_base_node("Start Bot Flow", 1, [-400, 200])
    n1["data"]["title"] = f"Sri Dazzling - {flow_num}. {title}"
    n1["data"]["triggerKeyword"] = keywords
    n1["data"]["triggerMatchingType"] = "string"
    nodes["1"] = n1
    
    # 2. Whitelist Condition
    n2 = make_condition_node(2, [0, 200], "917893686581")
    nodes["2"] = n2
    connect(nodes, 1, "referenceOutput", 2, "conditionInput")
    
    # 3. Interactive Message
    n3 = create_base_node("Interactive", 3, [400, 200])
    n3["data"]["headerType"] = "text"
    n3["data"]["headerText"] = f"Sri Dazzling — {title}"
    n3["data"]["textMessage"] = body_text
    n3["data"]["footerText"] = "Opp. Shubham Prestige, Karmanghat"
    n3["data"]["delaySec"] = 2
    n3["data"]["delayReplyFor"] = 2
    n3["data"]["IsTypingOnDisplayChecked"] = True
    nodes["3"] = n3
    connect(nodes, 2, "conditionOutputTrue", 3, "interactiveInput")
    
    # Buttons + Confirmations
    btn_start_id = 10
    for idx, ((btn_text), (conf_text)) in enumerate(zip(buttons_list, confirmations_list)):
        b_id = btn_start_id + idx
        t_id = 20 + idx
        
        # Inline Button
        nb = create_base_node("Inline Button", b_id, [850, 100 + (idx * 200)])
        nb["data"]["buttonText"] = btn_text
        nb["data"]["buttonType"] = "new_post_back"
        nb["data"]["text"] = "Send Message"
        nb["data"]["newPostbackId"] = uid()
        nodes[str(b_id)] = nb
        connect(nodes, 3, "interactiveOutputButton", b_id, "buttonInput")
        
        # Confirmation Text
        nt = create_base_node("Text", t_id, [1250, 100 + (idx * 200)])
        nt["data"]["textMessage"] = conf_text
        nt["data"]["delaySec"] = 2
        nt["data"]["delayReplyFor"] = 2
        nt["data"]["IsTypingOnDisplayChecked"] = True
        nodes[str(t_id)] = nt
        connect(nodes, b_id, "buttonOutput", t_id, "textInput")
        
    return {"id": flow_num, "nodes": nodes}

# Common Hotline Text
hotline_text = (
    "Sri Dazzling Detailers (Independent Detailing Studio), Karmanghat.\n"
    "To speak directly with our studio manager regarding packages, warranty, or bays, please call or WhatsApp:\n"
    "📞 +91 90305 63413 / +91 96666 65968\n"
    "Studio: Beside Orange Estella, Opp. Shubham Prestige, Karmanghat.\n"
    "Open 9:30 AM–5:30 PM (All 7 Days)."
)

# Common Booking Confirmation
def make_booking_conf(service_name):
    return (
        f"🎉 Inspection Request Logged for {service_name}!\n\n"
        "Kindly reply with your vehicle model and preferred day/time (bays open 9:30 AM–5:30 PM, all 7 days).\n\n"
        "🎟️ Priority Pass: #VIP-INSPECTION-KGH#\n"
        "📍 Studio: Beside Orange Estella, Opp. Shubham Prestige, Karmanghat.\n"
        "📞 Studio Manager: +91 90305 63413\n\n"
        "Our studio manager will verify bay availability and send your confirmed bay pass shortly. 🚗✨"
    )

flows = {}

# 0. Welcome
flows["0_welcome"] = build_welcome_flow()

# 1. PPF
ppf_body = (
    "Namaste Sir/Ma'am! Genuine Paint Protection Film (self-healing TPU wrap) shields your car's original factory paint "
    "from highway stone chips, scratches, and Hyderabad's summer heat with a 5-year warranty.\n\n"
    "💰 Pricing Guide:\n"
    "• Hatchback / Compact Sedan: ₹49,999 – ₹54,999\n"
    "• Mid-SUV (Creta, Seltos): ₹54,999 – ₹59,999\n"
    "• Full SUV / Luxury (BMW, Fortuner): ₹59,999 – ₹69,999\n\n"
    "Exact quote is finalized after in-person studio bay paint inspection. How would you like to proceed?"
)
flows["1_ppf"] = build_service_flow(
    1, "PPF Specialist",
    "1, ppf, tpu, paint protection film, wrap, stone chip, scratch protection",
    ppf_body,
    ["Book Inspection", "Talk to Manager"],
    [make_booking_conf("Paint Protection Film (PPF)"), hotline_text]
)

# 2. Ceramic
ceramic_body = (
    "Namaste Sir/Ma'am! Certified 9H Ceramic Quartz & 10H Graphene coatings give your car an intense mirror gloss, "
    "3-to-5-year UV protection, and hydrophobic water-beading against borewell water stains.\n\n"
    "💎 Pricing Guide:\n"
    "• 9H Ceramic Quartz: ₹11,999 – ₹18,999 (3-Year Warranty)\n"
    "• 10H Graphene Coating: ₹16,999 – ₹24,999 (5-Year Warranty)\n\n"
    "Would you like to reserve a studio coating slot or speak with our manager?"
)
flows["2_ceramic"] = build_service_flow(
    2, "Ceramic Specialist",
    "2, ceramic, graphene, 9h, 10h, coating, mirror shine, gloss",
    ceramic_body,
    ["Book Coating Slot", "Talk to Manager"],
    [make_booking_conf("Ceramic / Graphene Coating"), hotline_text]
)

# 3. Bodyshop & PDR
bodyshop_body = (
    "Namaste Sir/Ma'am! Sri Dazzling Bodyshop specializes in Paintless Dent Removal (PDR), saving your car's original factory "
    "paint without repainting wherever possible.\n\n"
    "🚗 Pricing Guide:\n"
    "• Minor PDR Dent Removal: From ₹3,000 / panel\n"
    "• Premium Panel Respray & Baking: From ₹4,500 / panel\n\n"
    "Please send 2-3 clear photos of the dent/scratch on this chat, or connect with our manager:"
)
dent_photo_text = (
    "📸 Photo Received / Upload Prompt:\n\n"
    "Kindly attach 2-3 clear photos showing the dent or scratch from different angles.\n\n"
    "Our master painter will assess if it qualifies for factory-paint-saving PDR (from ₹3,000) or panel refinishing, "
    "and reply on this chat within 30 minutes! 🚗✨"
)
flows["3_bodyshop"] = build_service_flow(
    3, "Bodyshop & PDR",
    "3, dent, paint, scratch, accidental, repaint, bumper, pdr, body repair",
    bodyshop_body,
    ["Send Dent Photos", "Talk to Manager"],
    [dent_photo_text, hotline_text]
)

# 4. Interior Spa
interior_body = (
    "Namaste Sir/Ma'am! Our Deep Interior Spa uses pressurized steam extraction (eliminating 99.9% germs, mold, and odor) "
    "and pH-neutral leather preservation.\n\n"
    "🛋️ Pricing Guide:\n"
    "• Full Interior Deep Spa: From ₹1,999\n"
    "• Custom Leather & Roof Treatment: From ₹2,999\n\n"
    "Would you like to book an interior spa slot or speak with our studio manager?"
)
flows["4_interior"] = build_service_flow(
    4, "Interior Spa",
    "4, interior, steam, seat cleaning, deep clean, germ disinfection, ac cleaning",
    interior_body,
    ["Book Interior Spa", "Talk to Manager"],
    [make_booking_conf("Deep Interior Spa"), hotline_text]
)

# 5. Superbike Armor
bike_body = (
    "Namaste Sir/Ma'am! We provide dedicated armor for superbikes, cruisers, and Royal Enfields against tank belt scratches "
    "and road grit.\n\n"
    "🏍️ Pricing Guide:\n"
    "• High-Impact Fuel Tank PPF: ₹4,500\n"
    "• Full Superbike Body Wrap: ₹14,999 – ₹19,999\n"
    "• 9H Ceramic Bike Shield: ₹4,999 – ₹7,999\n\n"
    "Would you like to reserve a bike detailing slot?"
)
flows["5_bikes"] = build_service_flow(
    5, "Superbike Armor",
    "5, bike, bullet, classic 350, superbike, z900, ktm, meteor, gt 650, bike ppf",
    bike_body,
    ["Book Bike Armor", "Talk to Manager"],
    [make_booking_conf("Superbike Armor & Tank Film"), hotline_text]
)

# 6. Washes & Studio Location
wash_body = (
    "Namaste Sir/Ma'am! Sri Dazzling Detailers (Independent Detailing Studio), Karmanghat:\n\n"
    "🧼 Foam Washes:\n"
    "• Signature Snow Foam + Vacuum: ₹499\n"
    "• 10-Wash VIP Pass: ₹4,000 (Save ₹990)\n\n"
    "📍 Studio Address:\n"
    "Beside Orange Estella, Opp. Shubham Prestige, Karmanghat, Hyderabad.\n"
    "Open 9:30 AM – 5:30 PM (All 7 Days).\n"
    "Hotlines: +91 90305 63413 / +91 96666 65968"
)
gps_text = (
    "📍 Sri Dazzling Detailers — Studio Location:\n\n"
    "Beside Orange Estella, Opp. Shubham Prestige, Karmanghat, Hyderabad.\n\n"
    "🗺️ Google Maps Link: https://maps.app.goo.gl/6a15yF2YxZ5v4s9x8\n\n"
    "📞 Studio Manager: +91 90305 63413\n"
    "Bays open 9:30 AM – 5:30 PM (All 7 Days). Pull in anytime for a complimentary paint inspection! 🚗✨"
)
flows["6_washes"] = build_service_flow(
    6, "Foam Wash & Location",
    "6, wash, foam wash, car wash, 499, location, address, map, karmanghat, directions",
    wash_body,
    ["Reserve Wash Slot", "Get Studio GPS Pin"],
    [make_booking_conf("Foam Wash / Bay Slot"), gps_text]
)

out_dir = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "modular")
os.makedirs(out_dir, exist_ok=True)

print("Exporting modular flows...")
for fname, flow_data in flows.items():
    p = os.path.join(out_dir, f"{fname}.txt")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(flow_data, f, ensure_ascii=False, indent=2)
    print(f"  [OK] {fname}.txt -> {len(flow_data['nodes'])} nodes")

# Also dump a combined package with instructions
print("\nAll 7 modular flows generated successfully!")

