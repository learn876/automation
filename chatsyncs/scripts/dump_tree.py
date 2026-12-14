import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
FLOW_TXT = os.path.join(PROJECT_ROOT, "chatsyncs", "flows", "chatsyncs_master_consultative_funnel.txt")

with open(FLOW_TXT, "r", encoding="utf-8") as f:
    flow = json.load(f)

nodes = flow["nodes"]


def label(nid):
    n = nodes[str(nid)]
    name = n.get("name", "")
    d = n.get("data", {})
    if name == "Start Bot Flow":
        return f"N{nid} [Start] {d.get('title', '')}"
    if name == "Rows":
        return f"N{nid} [Row] {d.get('title', '')}"
    if name == "Inline Button":
        return f"N{nid} [Btn] {d.get('buttonText', '')}"
    if name == "User Input Flow Single":
        return f"N{nid} [Input] {d.get('question', '')[:45]}..."
    if name == "Label Assign":
        return f"N{nid} [Label] {d.get('labelAssignText', '')}"
    if name == "Notify Contact":
        return f"N{nid} [Notify] {d.get('notifyCustomMobile', '')}"
    if name == "Interactive":
        txt = (d.get("textMessage") or "").replace("\n", " ")[:45]
        return f"N{nid} [Msg] {txt}..."
    if name == "Text":
        txt = (d.get("textMessage") or "").replace("\n", " ")[:45]
        return f"N{nid} [Text] {txt}..."
    return f"N{nid} [{name}]"


def children(nid):
    n = nodes[str(nid)]
    res = []
    for obj in n.get("outputs", {}).values():
        for c in obj.get("connections", []):
            res.append(str(c["node"]))
    return res


seen_global = set()


def walk(nid, depth=0, path_seen=None):
    if path_seen is None:
        path_seen = set()
    indent = "  " * depth
    if nid in path_seen:
        print(f"{indent}-> LOOP {label(nid)}")
        return
    if nid in seen_global and depth > 2:
        print(f"{indent}-> SEE {label(nid)}")
        return
    seen_global.add(nid)
    print(f"{indent}{label(nid)}")
    for ch in children(nid):
        walk(ch, depth + 1, path_seen | {nid})


if __name__ == "__main__":
    walk("1")
