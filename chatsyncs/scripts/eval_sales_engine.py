#!/usr/bin/env python3
"""
eval_sales_engine.py
====================
Deterministic, Gravitas-compliant Evaluation Suite for Sri Dazzling Detailers Sales Engine.
Validates prompts, flow texts, and responses against empirical sales rules, pricing boundaries,
human-tone standards, jargon-free explanations, turnaround conditionality, and professional
South Indian English honorifics (zero casual slang).
"""

import os
import re
import sys
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
PROMPT_FILES = [
    os.path.join(PROJECT_ROOT, "chatsyncs", "knowledge", "CHATSYNCS_SYSTEM_PROMPT.md"),
    os.path.join(PROJECT_ROOT, "chatsyncs", "knowledge", "SALES_ENGINE_GUARDRAILS.md"),
    os.path.join(PROJECT_ROOT, "chatsyncs", "knowledge", "SRI_DAZZLING_KNOWLEDGE_BASE.md"),
]
CONTEXT_FILE = os.path.join(PROJECT_ROOT, "PROJECT_CONTEXT.md")

class TestSalesEngineGuardrails(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        parts = []
        for path in PROMPT_FILES:
            with open(path, "r", encoding="utf-8") as f:
                parts.append(f.read())
        cls.prompt_text = "\n\n".join(parts)
        with open(CONTEXT_FILE, "r", encoding="utf-8") as f:
            cls.context_text = f.read()

    def test_zero_unauthorized_freebies_promoted(self):
        """Rule: Never offer or promote unauthorized freebies (like free windshield, free interior)."""
        unauthorized_offers = [
            r"includes?\s+(?:a\s+)?free\s+windshield",
            r"includes?\s+(?:a\s+)?complimentary\s+windshield",
            r"free\s+interior\s+detailing\s+included",
            r"complimentary\s+interior\s+spa\s+included",
            r"free\s+ceramic\s+coating",
            r"free\s+ppf"
        ]
        for pattern in unauthorized_offers:
            match = re.search(pattern, self.prompt_text, re.IGNORECASE)
            self.assertIsNone(
                match,
                f"VIOLATION: Found unauthorized freebie offering matching '{pattern}'."
            )

    def test_only_allowed_complimentary_is_paint_audit(self):
        """Rule: The ONLY permitted complimentary item is the 20-Point Digital Clear-Coat/Paint Audit (costs ₹0 in materials)."""
        lines = self.prompt_text.splitlines()
        for idx, line in enumerate(lines):
            line_lower = line.lower().strip()
            has_free_or_comp = (
                re.search(r"\bcomplimentary\b", line_lower) or 
                re.search(r"(?<!dust-)(?<!acid-)(?<!scratch-)(?<!feel\s)\bfree\b", line_lower)
            )
            if has_free_or_comp and not line_lower.startswith(">") and "never" not in line_lower and "zero" not in line_lower and "no free" not in line_lower:
                allowed = any(w in line_lower for w in ["audit", "inspection", "swirl", "checkup", "paint thickness", "teflon", "wax", "15-day", "prohibition"])
                self.assertTrue(
                    allowed,
                    f"VIOLATION at line {idx+1}: Unapproved complimentary offering: '{line.strip()}'"
                )

    def test_turnaround_time_conditional_on_inspection(self):
        """Rule: Exact stay / delivery time must explicitly state it is confirmed ONLY after in-person bay inspection."""
        self.assertIn(
            "inspection",
            self.prompt_text.lower(),
            "Prompt must reference vehicle inspection."
        )
        pattern = r"exact\s+(?:delivery\s+)?timeline.*confirmed.*inspect"
        match = re.search(pattern, self.prompt_text, re.IGNORECASE)
        self.assertIsNotNone(
            match,
            "VIOLATION: Prompt must mandate that exact delivery/stay timeline is confirmed only after vehicle inspection."
        )

    def test_prohibition_of_robotic_ai_cliches(self):
        """Rule: Prompt must explicitly prohibit generic AI clichés and disclaimers."""
        prohibited_cliches = [
            "as an ai",
            "i am programmed to",
            "i am an automated assistant",
            "how may i assist you today",
            "dear customer"
        ]
        for cliche in prohibited_cliches:
            self.assertIn(
                cliche,
                self.prompt_text.lower(),
                f"VIOLATION: Prompt must explicitly list '{cliche}' under prohibited clichés."
            )

    def test_no_casual_slang_and_respectful_south_indian_english(self):
        """Rule: Strictly prohibit casual slang (bro, dude, macha, bhai, yaar). Enforce respectful South Indian English (Sir/Ma'am, andi, garu)."""
        # Ensure the prompt/guardrails contain the strict slang prohibition rule
        self.assertRegex(
            self.prompt_text.lower(),
            r"strict\s+(?:slang\s+)?prohibition",
            "VIOLATION: Prompt/guardrails missing 'Strict Slang Prohibition' section."
        )
        # Ensure that outside the prohibition section, the bot does not use slang
        # We can extract all dialogue examples and lines outside the rule
        lines = self.prompt_text.splitlines()
        for idx, line in enumerate(lines):
            # Skip the prohibition instruction itself
            if any(p in line.lower() for p in ["never address the customer as", "strictly prohibit", "strict prohibition", "never use casual slang", "prohibited words"]):
                continue
            for slang in ["bro", "dude", "macha", "bhai", "yaar"]:
                match = re.search(rf'\b{slang}\b', line, re.IGNORECASE)
                self.assertIsNone(
                    match,
                    f"VIOLATION at line {idx+1}: Casual slang '{slang}' found in prompt dialogue: '{line.strip()}'"
                )

    def test_plain_language_no_bare_technical_jargon(self):
        """Rule: Do not use technical jargon (Aliphatic TPU, PSA, UV-stabilizers, TDS, Micron) without explaining what it practically does."""
        self.assertRegex(
            self.prompt_text.lower(),
            r"plain-language\s+(?:jargon\s+)?translation",
            "Prompt/guardrails must have an explicit plain-language translation rule."
        )
        if "aliphatic" in self.prompt_text.lower():
            self.assertTrue(
                any(k in self.prompt_text.lower() for k in ["elastic", "won't yellow", "yellow in hyderabad", "absorbs"]),
                "VIOLATION: 'Aliphatic TPU' mentioned without plain explanation of elasticity or non-yellowing."
            )
        if "psa" in self.prompt_text.lower():
            self.assertTrue(
                any(k in self.prompt_text.lower() for k in ["paint-safe", "glue", "peels cleanly", "releases cleanly", "steam"]),
                "VIOLATION: 'PSA' adhesive mentioned without plain explanation of paint safety and clean steam removal."
            )

    def test_price_boundaries_match_catalog(self):
        """Rule: Exact pricing boundaries must strictly match the studio truth."""
        catalog_checks = [
            (r"499", "Single foam wash ₹499"),
            (r"4,?000", "10-wash pass ₹4,000"),
            (r"11,?999", "Ceramic coating starts ₹11,999"),
            (r"49,?999", "PPF starts ₹49,999"),
            (r"4,?000.*4,?500|4,?500", "Bike tank PPF ₹4,000–₹4,500")
        ]
        for pattern, desc in catalog_checks:
            match = re.search(pattern, self.prompt_text)
            self.assertIsNotNone(match, f"VIOLATION: Missing catalog pricing anchor for {desc}.")

    def test_12_objections_present(self):
        """Rule: The full taxonomy of 12 real customer objections must be documented and addressed."""
        required_objection_keywords = [
            "repaint",             # 1. Repaint fallacy / Spinny resale
            "ram koti",            # 2. Cheap PVC shops
            "brand new",           # 3. New car showroom clear coat
            "teflon",              # 4. Dealer free teflon/wax
            "bike",                # 5. Bike PPF cost vs panels -> tank pivot
            "peel",                # 6. Paint peeling fear on removal
            "yellow",              # 7. Yellowing in Hyderabad heat
            "borewell",            # 8. Hard water / TDS calcium spots
            "days",                # 9. Inconvenience / turnaround days
            "warranty",            # 10. Bubbles / lifting warranty
            "partial",             # 11. Bumper/bonnet only vs full
            "insurance"            # 12. Insurance endorsement
        ]
        for kw in required_objection_keywords:
            self.assertIn(
                kw,
                self.prompt_text.lower(),
                f"VIOLATION: Objection taxonomy missing keyword: '{kw}'"
            )

    def test_spam_silent_cutoff_present(self):
        """Rule: Must enforce silent token cutoff (3 strikes) for non-automotive trolls/spammers."""
        self.assertIn(
            "##skip_reply##",
            self.prompt_text,
            "VIOLATION: Prompt missing ##skip_reply## token cutoff mechanism."
        )


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSalesEngineGuardrails)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
