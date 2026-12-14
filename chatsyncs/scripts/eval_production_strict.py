import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
FLOW_PATH = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_master_consultative_funnel.txt")
CONTRACT_PATH = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "flow_contract.json")
MANIFEST_PATH = os.path.join(PROJECT_ROOT, "chatsyncs", "media", "media_manifest.json")

REQUIRED_IMAGE_NODES = {
    "54", "82", "93", "101", "102", "111", "371", "372",
    "820", "3020", "3411", "3412", "3421", "3422", "3431", "3432",
}

BANNED_SUBSTRINGS = [
    ("carzspa", "Franchise reference 'CarzSpa' is banned"),
    ("───", "ASCII divider line '───' is banned"),
    ("╔", "ASCII box border is banned"),
    ("║", "ASCII box border is banned"),
    ("╚", "ASCII box border is banned"),
    ("Karmanghat, Hyderabad · Karmanghat, Hyderabad", "Duplicate location text"),
    ("CABIN UPHOLSTERY PROTECTION", "Jargon heading banned; use simple English"),
    ("High-Elastomer", "Technical jargon banned; use simple English"),
    ("₹2,499", "Out-of-KB Steam Spa price ₹2,499; must be ₹1,999"),
]


def main():
    with open(FLOW_PATH, "r", encoding="utf-8") as f:
        flow = json.load(f)
    with open(CONTRACT_PATH, "r", encoding="utf-8") as f:
        contract = json.load(f)
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    nodes = flow["nodes"]
    errors = []
    warnings = []

    # 1. Zero orphan nodes check
    incoming = {nid: 0 for nid in nodes}
    for nid, n in nodes.items():
        for obj in n.get("outputs", {}).values():
            for c in obj.get("connections", []):
                tid = str(c["node"])
                if tid in incoming:
                    incoming[tid] += 1
    for nid, cnt in incoming.items():
        if cnt == 0 and nodes[nid].get("name") != "Start Bot Flow":
            errors.append(f"ORPHAN NODE: N{nid} ({nodes[nid].get('name')}) has 0 incoming connections.")

    # 2. Brand hygiene, divider ban, price & jargon checks
    for nid, n in nodes.items():
        d = n.get("data", {})
        for key in ("headerText", "textMessage", "footerText", "buttonText", "title", "description", "question"):
            val = d.get(key)
            if isinstance(val, str):
                low = val.lower()
                for sub, msg in BANNED_SUBSTRINGS:
                    if sub.lower() in low:
                        errors.append(f"HYGIENE VIOLATION in N{nid}.{key}: {msg}")

    # 3. Suggestion / Upsell / Comparison image enforcement + manifest check
    node_media = manifest.get("node_media", {})
    for nid in sorted(REQUIRED_IMAGE_NODES, key=int):
        if nid not in nodes:
            errors.append(f"MISSING NODE: Required image node N{nid} not found.")
            continue
        ht = nodes[nid].get("data", {}).get("headerType")
        if ht != "image":
            errors.append(f"MISSING IMAGE MODE: N{nid} must have headerType='image', found '{ht}'.")
        if nid not in node_media:
            errors.append(f"MISSING MANIFEST ENTRY: N{nid} missing in media_manifest.json.")
        else:
            st = node_media[nid].get("status", "")
            if "pending" in st:
                warnings.append(f"MEDIA ASSET PENDING QUOTA: N{nid} -> {node_media[nid]['file']} ({st})")

    # 4. Header-Body-CTA semantic parity checks
    n83 = nodes["83"]["data"]
    if "steam" not in n83.get("headerText", "").lower() or "1,999" not in n83.get("textMessage", ""):
        errors.append("PARITY ERROR N83: Header/body must match Interior Steam Spa (+₹1,999).")
    n89 = nodes["89"]["data"]
    if "steam" not in n89.get("buttonText", "").lower() or "1,999" not in n89.get("buttonText", ""):
        errors.append("PARITY ERROR N89: CTA must match Steam (+₹1,999).")

    # Confirm N481-N486 clean reservation card rules
    for sid in ("481", "482", "483", "484", "485", "486"):
        txt = nodes[sid]["data"].get("textMessage", "")
        for forbidden in ("{{phone_number}}", "SD-KGH-", "car model/reg", "details=Pass"):
            if forbidden in txt:
                errors.append(f"BOOKING CARD CLUTTER in N{sid}: Found forbidden '{forbidden}'.")

    # 5. Full DAG path hydration check (N1 -> N481)
    # Collect all paths from N1 to N481 (capping depth to avoid cycles)
    complete_paths = 0
    unhydrated_paths = []

    def dfs(nid, fields_set, visited):
        nonlocal complete_paths
        if nid == "481":
            complete_paths += 1
            missing = []
            if "service_selected" not in fields_set:
                missing.append("service_selected(79548)")
            if "car_model_or_seg" not in fields_set:
                missing.append("car_model/vehicle_segment(79549)")
            if "preferred_appointment_date" not in fields_set:
                missing.append("preferred_appointment_date(79399)")
            if missing:
                unhydrated_paths.append((list(visited) + [nid], missing))
            return
        if nid in visited or len(visited) > 25:
            return
        n = nodes[nid]
        d = n.get("data", {})
        new_fields = set(fields_set)
        cf = d.get("customFieldIndex") or d.get("customField")
        cf_val = d.get("customFieldSelectedOptionText", "")
        if cf == "service_selected" and cf_val not in ("", "Select"):
            new_fields.add("service_selected")
        if cf in ("vehicle_segment", "79549") or cf_val == "car_model":
            new_fields.add("car_model_or_seg")
        if cf == "preferred_appointment_date" and cf_val not in ("", "Select"):
            new_fields.add("preferred_appointment_date")

        for obj in n.get("outputs", {}).values():
            for c in obj.get("connections", []):
                dfs(str(c["node"]), new_fields, visited + [nid])

    dfs("1", set(), [])
    for path, missing in unhydrated_paths[:10]:
        errors.append(f"UNHYDRATED BOOKING PATH ({' -> '.join(path)}): missing {missing}")

    print(f"=== STRICT PRODUCTION AUDIT: {len(nodes)} nodes, {complete_paths} booking paths checked ===")
    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings[:5]:
            print("  -", w)
        if len(warnings) > 5:
            print(f"  ... and {len(warnings) - 5} more media quota warnings.")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print("  ❌", e)
        sys.exit(1)

    print("✅ STRICT PRODUCTION AUDIT PASSED (0 errors, 0 orphans, 100% path hydration).")


if __name__ == "__main__":
    main()
