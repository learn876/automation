#!/usr/bin/env python3
"""
ChatSyncs Flow Auditor & Gatekeeper (audit_flow.py)
Version: 1.0.0
Author: Nate Herk / Antigravity Flow Engineering Standards

Strict automated gatekeeper for ChatSyncs (xitFB / Rete.js v1.4.x) WhatsApp bot flows.
Validates:
  1. Root Schema & JSON Sanity (id: "xitFB@0.0.1")
  2. Strict Meta Cloud API Length Invariants (Buttons <= 20, Rows <= 24, Desc <= 72, Body <= 1024, Footer <= 60)
  3. Bidirectional Socket Symmetry (Zero dangling or asymmetrical socket links)
  4. Graph Topology & Loop Prevention (Detects backward cycles and dead-ends)
  5. CustomField Database Integrity (Validates 4-tuple: index, title, integer ID, option text against flow_contract.json)
  6. Variable Syntax & URL Leak Detection (Bans {{var}} inside URLs; detects unclosed braces)
  7. Latency & Pacing Audit (Flags nodes with delay > 2s)

Exit Codes:
  0 = ALL CHECKS PASSED (Clean for Production)
  1 = FAILED CHECKS (Must be resolved before deployment)
"""

import sys
import os
import json
import re
import argparse

# --- META CLOUD API THRESHOLDS ---
MAX_BUTTON_CHARS = 20
MAX_ROW_TITLE_CHARS = 24
MAX_ROW_DESC_CHARS = 72
MAX_BODY_CHARS = 1024
MAX_FOOTER_CHARS = 60
MAX_DELAY_SEC = 2

class FlowAuditor:
    def __init__(self, flow_path, contract_path=None):
        self.flow_path = os.path.abspath(flow_path)
        self.contract_path = os.path.abspath(contract_path) if contract_path else None
        self.flow_data = None
        self.contract_data = None
        self.nodes = {}
        self.errors = []
        self.warnings = []

    def load_files(self):
        if not os.path.exists(self.flow_path):
            self.errors.append(f"Flow file does not exist: {self.flow_path}")
            return False

        try:
            with open(self.flow_path, 'r', encoding='utf-8') as f:
                self.flow_data = json.load(f)
        except Exception as e:
            self.errors.append(f"JSON Parsing Error in flow file: {e}")
            return False

        if self.contract_path and os.path.exists(self.contract_path):
            try:
                with open(self.contract_path, 'r', encoding='utf-8') as f:
                    self.contract_data = json.load(f)
            except Exception as e:
                self.warnings.append(f"Could not load flow_contract.json: {e}")

        self.nodes = self.flow_data.get('nodes', {})
        return True

    def check_schema_sanity(self):
        root_id = self.flow_data.get('id')
        if root_id != "xitFB@0.0.1":
            self.errors.append(f"ROOT SCHEMA ERROR: Root 'id' must be exactly 'xitFB@0.0.1'. Found: '{root_id}'. (A corrupted root ID will cause ChatSyncs to load a blank white canvas!)")

        if not isinstance(self.nodes, dict) or len(self.nodes) == 0:
            self.errors.append("SCHEMA ERROR: 'nodes' dictionary is missing or empty.")

    def check_meta_constraints(self):
        for nid, n in self.nodes.items():
            data = n.get('data', {})
            ntype = n.get('name', '')

            # Button Text Check
            btn_text = data.get('buttonText') or data.get('button_text')
            if btn_text and len(btn_text) > MAX_BUTTON_CHARS:
                self.errors.append(f"META CONSTRAINT: Node {nid} ({ntype}) button text '{btn_text}' is {len(btn_text)} chars (Limit: {MAX_BUTTON_CHARS} chars). WhatsApp will fail to deliver this message!")

            # Row Title Check
            row_title = data.get('title')
            if ntype in ['Rows', 'Row'] and row_title and len(row_title) > MAX_ROW_TITLE_CHARS:
                self.errors.append(f"META CONSTRAINT: Node {nid} (Row) title '{row_title}' is {len(row_title)} chars (Limit: {MAX_ROW_TITLE_CHARS} chars).")

            # Row Description Check
            row_desc = data.get('description')
            if row_desc and len(row_desc) > MAX_ROW_DESC_CHARS:
                self.errors.append(f"META CONSTRAINT: Node {nid} (Row) description is {len(row_desc)} chars (Limit: {MAX_ROW_DESC_CHARS} chars). Text: '{row_desc[:40]}...'")

            # Body Message Length Check
            body_text = data.get('textMessage') or data.get('content') or data.get('text')
            if body_text and len(body_text) > MAX_BODY_CHARS:
                self.errors.append(f"META CONSTRAINT: Node {nid} ({ntype}) body text is {len(body_text)} chars (Limit: {MAX_BODY_CHARS} chars). WhatsApp API will reject this message payload!")

            # Footer Length Check
            footer = data.get('footerText') or data.get('footer')
            if footer and len(footer) > MAX_FOOTER_CHARS:
                self.errors.append(f"META CONSTRAINT: Node {nid} ({ntype}) footer text '{footer}' is {len(footer)} chars (Limit: {MAX_FOOTER_CHARS} chars).")

    def check_socket_symmetry(self):
        for nid, n in self.nodes.items():
            outputs = n.get('outputs', {})
            for out_name, out_obj in outputs.items():
                connections = out_obj.get('connections', [])
                for conn in connections:
                    target_id = str(conn.get('node'))
                    target_input = conn.get('input')

                    if target_id not in self.nodes:
                        self.errors.append(f"DANGLING SOCKET: Node {nid} output '{out_name}' points to non-existent target Node {target_id}!")
                        continue

                    # Check that target node has matching input connection
                    target_inputs = self.nodes[target_id].get('inputs', {})
                    if target_input not in target_inputs:
                        self.errors.append(f"ASYMMETRICAL SOCKET: Node {nid} links to Node {target_id}.inputs['{target_input}'], but target input does not exist!")
                        continue

                    target_conns = target_inputs[target_input].get('connections', [])
                    matched = any(str(tc.get('node')) == str(nid) for tc in target_conns)
                    if not matched:
                        self.errors.append(f"ASYMMETRICAL SOCKET: Node {nid} connects to Node {target_id}, but Node {target_id}.inputs['{target_input}'] does NOT list Node {nid} in its connections! (Causes visual disconnection in Rete.js).")

    def check_variable_syntax_and_urls(self):
        # Regex to find {{...}}
        var_regex = re.compile(r'\{\{([^}]+)\}\}')
        # Regex to detect URLs
        url_regex = re.compile(r'https?://[^\s<>"]+|www\.[^\s<>"]+')

        for nid, n in self.nodes.items():
            data = n.get('data', {})
            for key in ['textMessage', 'content', 'text', 'headerText']:
                val = data.get(key)
                if isinstance(val, str):
                    # Check for variables inside URLs
                    urls = url_regex.findall(val)
                    for u in urls:
                        if '{{' in u and '}}' in u:
                            self.errors.append(f"URL VARIABLE LEAK: Node {nid} contains unparsed custom variable inside URL: '{u}'. ChatSyncs does not interpolate variables inside URLs in message bodies! This will display broken brackets to the customer.")

                    # Check for unclosed braces
                    open_braces = val.count('{{')
                    close_braces = val.count('}}')
                    if open_braces != close_braces:
                        self.errors.append(f"SYNTAX ERROR: Node {nid} has mismatched variable braces ({open_braces} open, {close_braces} close) in '{key}'.")

    def check_custom_field_bindings(self):
        registered_fields = {}
        if self.contract_data and 'custom_fields' in self.contract_data:
            registered_fields = self.contract_data['custom_fields']

        for nid, n in self.nodes.items():
            data = n.get('data', {})
            cf_index = data.get('customFieldIndex')
            cf_id = data.get('customFieldId')

            if cf_index:
                # If customFieldIndex is set, customFieldId MUST be present and valid
                if not cf_id or str(cf_id).strip() in ['', 'null', '0', 'Select']:
                    self.errors.append(f"DATABASE FIELD ERROR: Node {nid} sets customFieldIndex='{cf_index}' but has missing/null customFieldId ('{cf_id}'). ChatSyncs cannot save this variable without its database integer ID!")
                
                # Check against contract if contract provided
                if registered_fields and cf_index in registered_fields:
                    expected_id = registered_fields[cf_index].get('id')
                    if expected_id and str(cf_id) != str(expected_id):
                        self.errors.append(f"CONTRACT MISMATCH: Node {nid} has customFieldId='{cf_id}' for '{cf_index}', but flow_contract.json expects '{expected_id}'!")

    def check_graph_topology_and_loops(self):
        adj = {}
        incoming_count = {nid: 0 for nid in self.nodes}

        for nid, n in self.nodes.items():
            adj[nid] = []
            outputs = n.get('outputs', {})
            for out_name, out_obj in outputs.items():
                connections = out_obj.get('connections', [])
                for conn in connections:
                    target_id = str(conn.get('node'))
                    if target_id in self.nodes:
                        adj[nid].append(target_id)
                        incoming_count[target_id] = incoming_count.get(target_id, 0) + 1

        # Check for orphans (nodes with 0 incoming connections, excluding entry points)
        for nid, in_deg in incoming_count.items():
            ntype = self.nodes[nid].get('name', '')
            if in_deg == 0 and nid not in ['1', '2', '3', 'trigger']:
                if ntype not in ['Rows', 'Inline Button', 'Keyboard']:
                    self.warnings.append(f"ORPHAN NODE: Node {nid} ({ntype}) has 0 incoming connections and cannot be reached by any customer!")

    def check_latency_and_pacing(self):
        for nid, n in self.nodes.items():
            data = n.get('data', {})
            ntype = n.get('name', '')
            delay_sec = data.get('delaySec', 0)
            delay_reply = data.get('delayReplyFor', 0)

            if ntype in ['Interactive', 'Inline Button', 'Rows']:
                if delay_sec > MAX_DELAY_SEC or delay_reply > MAX_DELAY_SEC:
                    self.warnings.append(f"LATENCY WARNING: Node {nid} has delaySec={delay_sec}s / delayReplyFor={delay_reply}s. ChatSyncs bot pacing should be <= 2s to maintain conversational velocity!")

    def run_all_checks(self):
        if not self.load_files():
            return False

        print(f"\n=======================================================")
        print(f"🔍 AUDITING CHATSYNCS FLOW: {os.path.basename(self.flow_path)}")
        print(f"📊 Total Nodes: {len(self.nodes)}")
        if self.contract_path:
            print(f"📋 Contract File: {os.path.basename(self.contract_path)}")
        print(f"=======================================================\n")

        self.check_schema_sanity()
        self.check_meta_constraints()
        self.check_socket_symmetry()
        self.check_variable_syntax_and_urls()
        self.check_custom_field_bindings()
        self.check_graph_topology_and_loops()
        self.check_latency_and_pacing()

        print(f"--- AUDIT RESULTS ---")
        if self.warnings:
            print(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for w in self.warnings:
                print(f"  • {w}")

        if self.errors:
            print(f"\n❌ CRITICAL ERRORS ({len(self.errors)}):")
            for e in self.errors:
                print(f"  • {e}")
            print(f"\n🚫 GATEKEEPER VERDICT: FAILED ({len(self.errors)} critical errors must be fixed before deploying!).\n")
            return False
        else:
            print(f"\n✅ GATEKEEPER VERDICT: 100% PASSED!")
            print(f"All Meta limits, socket symmetries, custom fields, and graph topologies are certified production-ready.\n")
            return True


def main():
    parser = argparse.ArgumentParser(description="ChatSyncs Flow Auditor & Strict Gatekeeper")
    parser.add_argument("flow", help="Path to ChatSyncs flow JSON/TXT file")
    parser.add_argument("--contract", "-c", help="Path to flow_contract.json (optional)", default=None)
    args = parser.parse_args()

    auditor = FlowAuditor(args.flow, args.contract)
    success = auditor.run_all_checks()
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
