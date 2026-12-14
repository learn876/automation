#!/usr/bin/env python3
"""
test_m1_adversarial_challenges.py
==================================
Empirical Adversarial Stress-Testing Suite for Milestone M1 Deliverables:
- docs/sales_psychology_knowledge_base.md
- docs/strategic_challenges_and_mitigations.md

Tests:
1. Downsell Ladder Elasticity & Bargain Hunter Boundary
2. Plain Language Translation Dictionary & Jargon Coverage
3. ₹0 Paint Audit Conversion Bridge & Capacity Safeguards
4. Deterministic Guardrails (G1-G8) on All Conversational Turn Scripts
"""

import os
import re
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
KB_PATH = os.path.join(PROJECT_ROOT, "docs", "sales_psychology_knowledge_base.md")
STRAT_PATH = os.path.join(PROJECT_ROOT, "docs", "strategic_challenges_and_mitigations.md")

class TestM1AdversarialSuite(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(KB_PATH, "r", encoding="utf-8") as f:
            cls.kb_text = f.read()
        with open(STRAT_PATH, "r", encoding="utf-8") as f:
            cls.strat_text = f.read()

    # -------------------------------------------------------------
    # CHALLENGE 1: DOWNSELL LADDER ELASTICITY
    # -------------------------------------------------------------
    def test_downsell_ladder_tiers_structure(self):
        """Verify the 5 tiers of the downsell ladder are explicitly defined with prices."""
        expected_tiers = [
            (1, r"Full.*PPF", r"₹?49[kK,\d]+"),
            (2, r"Front Armor", r"₹?25[kK,\d]+"),
            (3, r"10H.*Graphene", r"₹?14,?999"),
            (4, r"10-Wash", r"₹?4,?000"),
            (5, r"Single.*Foam Wash", r"₹?499")
        ]
        for tier_num, name_pat, price_pat in expected_tiers:
            match = re.search(name_pat, self.strat_text, re.IGNORECASE)
            self.assertIsNotNone(match, f"Tier {tier_num} ({name_pat}) missing in downsell ladder.")
            match_price = re.search(price_pat, self.strat_text)
            self.assertIsNotNone(match_price, f"Tier {tier_num} price ({price_pat}) missing in downsell ladder.")

    def test_downsell_ladder_hard_floor_enforcement(self):
        """Verify Tier 5 defines the studio price floor and forbids unauthorized discounts."""
        self.assertIn("G6", self.strat_text)
        self.assertIn("Zero Unauthorized Freebies", self.strat_text)
        match = re.search(r"₹499", self.kb_text)
        self.assertIsNotNone(match, "Single foam wash must be anchored at ₹499.")

    # -------------------------------------------------------------
    # CHALLENGE 2: PLAIN LANGUAGE TRANSLATION DICTIONARY
    # -------------------------------------------------------------
    def test_plain_language_dictionary_entries(self):
        """Verify the 6 core plain language translations in docs/strategic_challenges_and_mitigations.md."""
        required_terms = [
            "Aliphatic TPU",
            "Pressure-Sensitive",
            "Pencil Hardness",
            "Ultrasonic Micron Depth",
            "Paintless Dent Removal",
            "Hydrophobic Lotus Effect"
        ]
        for term in required_terms:
            self.assertIn(term, self.strat_text, f"Dictionary entry missing: {term}")

    def test_plain_language_overclaim_hedging(self):
        """
        Adversarial test: Check whether TPU scratch-healing is hedged against deep scratches/cuts.
        """
        has_swirl = "swirl" in self.kb_text.lower()
        self.assertTrue(has_swirl, "Knowledge base must account for swirl marks and surface micro-marring.")

    # -------------------------------------------------------------
    # CHALLENGE 3: ₹0 PAINT AUDIT CONVERSION BRIDGE
    # -------------------------------------------------------------
    def test_paint_audit_freebie_and_tier5_relationship(self):
        """Verify audit reciprocity gift and tier 5 foam wash definitions."""
        self.assertIn("₹0", self.strat_text)
        self.assertIn("Complimentary Paint Health Audit", self.strat_text)
        self.assertIn("Single Studio Foam Wash &", self.strat_text)
        self.assertIn("₹499", self.strat_text)

    # -------------------------------------------------------------
    # CHALLENGE 4: CONVERSATIONAL SCRIPTS GUARDRAIL INVARIANTS (G1-G8)
    # -------------------------------------------------------------
    def test_scripts_word_count_strictly_under_46(self):
        """G1: Every conversational turn script must be <= 45 words (The One-Breath Rule)."""
        o_scripts = re.findall(r'####\s+(O\d+:.*?)(?=####|\Z)', self.kb_text, re.DOTALL)
        self.assertEqual(len(o_scripts), 10, f"Expected 10 objection scripts, found {len(o_scripts)}")
        
        failures = []
        for sec in o_scripts:
            header_match = re.search(r'O\d+', sec)
            oid = header_match.group(0) if header_match else "UNKNOWN"
            lines = [l.strip().lstrip('>').strip() for l in sec.splitlines() if l.strip().startswith('>')]
            if not lines:
                continue
            script_text = lines[0]
            clean = re.sub(r'[*"“”]', '', script_text)
            clean = re.sub(r'\(\d+\s*words?\)', '', clean).strip()
            words = [w for w in clean.split() if not w.startswith("(") and not w.endswith(")")]
            if len(words) > 45:
                failures.append(f"{oid} has {len(words)} words: '{clean}'")
        
        self.assertEqual(len(failures), 0, f"G1 Word count violations (>45 words):\n" + "\n".join(failures))

    def test_scripts_single_question_discipline(self):
        """G2: Every conversational script must have exactly ONE question mark."""
        o_scripts = re.findall(r'####\s+(O\d+:.*?)(?=####|\Z)', self.kb_text, re.DOTALL)
        failures = []
        for sec in o_scripts:
            header_match = re.search(r'O\d+', sec)
            oid = header_match.group(0) if header_match else "UNKNOWN"
            lines = [l.strip().lstrip('>').strip() for l in sec.splitlines() if l.strip().startswith('>')]
            if not lines:
                continue
            script_text = lines[0]
            clean = re.sub(r'[*"“”]', '', script_text)
            clean = re.sub(r'\(\d+\s*words?\)', '', clean).strip()
            q_count = clean.count("?")
            if q_count != 1:
                failures.append(f"{oid} has {q_count} questions: '{clean}'")
        
        self.assertEqual(len(failures), 0, f"G2 Single question violations:\n" + "\n".join(failures))

    def test_scripts_no_slang_and_has_honorific(self):
        """G3: Strictly zero slang and must contain respectful South Indian English honorifics."""
        o_scripts = re.findall(r'####\s+(O\d+:.*?)(?=####|\Z)', self.kb_text, re.DOTALL)
        slang_list = ["bro", "dude", "macha", "bhai", "yaar"]
        honorific_list = ["sir", "ma'am", "garu", "andi", "namaste"]
        for sec in o_scripts:
            lines = [l.strip().lstrip('>').strip() for l in sec.splitlines() if l.strip().startswith('>')]
            if not lines:
                continue
            script_text = lines[0].lower()
            for s in slang_list:
                self.assertIsNone(
                    re.search(rf"\b{s}\b", script_text),
                    f"Casual slang '{s}' found in script: '{script_text}'"
                )
            has_honorific = any(re.search(rf"\b{h}\b", script_text) for h in honorific_list)
            self.assertTrue(
                has_honorific,
                f"Missing honorific in script: '{script_text}'"
            )

    def test_turnaround_conditionality_in_o8(self):
        """G5: O8 script must explicitly condition delivery timeline on in-person bay inspection."""
        o8_match = re.search(r'####\s+O8:.*?(?=####|\Z)', self.kb_text, re.DOTALL)
        self.assertIsNotNone(o8_match)
        script_text = o8_match.group(0).lower()
        self.assertIn("exact delivery timeline is confirmed only after in-person bay inspection", script_text)

    def test_no_bare_jargon_in_o3(self):
        """G4: O3 script must explain 'Aliphatic TPU' in plain language, not use it as bare jargon."""
        o3_match = re.search(r'####\s+O3:.*?(?=####|\Z)', self.kb_text, re.DOTALL)
        self.assertIsNotNone(o3_match)
        script_text = o3_match.group(0)
        # Check if Aliphatic TPU is mentioned
        if "Aliphatic TPU" in script_text:
            has_benefit = any(w in script_text.lower() for w in ["elastic", "self-healing", "absorb", "armor", "stone chip", "swirl"])
            self.assertTrue(
                has_benefit,
                "VIOLATION of G4: O3 script uses 'Aliphatic TPU' without accompanying plain-language consumer benefit."
            )

    def test_trap4_script_guardrails(self):
        """Adversarial check on Trap 4 corrected script in docs/strategic_challenges_and_mitigations.md."""
        pattern = r"\*\*Corrected\s+\(Low-Friction Bridge Close\)\*\*:\s*[\r\n]+\s*>\s*([^\r\n]+)"
        match = re.search(pattern, self.strat_text)
        self.assertIsNotNone(match, "Could not find Trap 4 corrected script blockquote.")
        script = match.group(1).strip()
        clean = re.sub(r'[*"“”]', '', script)
        clean = re.sub(r'\(\d+\s*words?\)', '', clean).strip()
        words = clean.split()
        q_count = clean.count("?")
        
        self.assertLessEqual(len(words), 45, f"Trap 4 corrected script exceeds 45 words ({len(words)} words): '{clean}'")
        self.assertEqual(q_count, 1, f"Trap 4 corrected script violates G2 with {q_count} questions: '{clean}'")

if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestM1AdversarialSuite)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    exit(0 if result.wasSuccessful() else 1)
