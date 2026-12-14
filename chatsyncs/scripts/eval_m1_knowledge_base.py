#!/usr/bin/env python3
"""
eval_m1_knowledge_base.py
=========================
Deterministic Evaluation Suite for Milestone M1 Knowledge Base and Strategic Challenges.
Validates:
1. All 10 objection scripts (O1 to O10) in docs/sales_psychology_knowledge_base.md:
   - Word count strictly < 45 words (One-Breath Rule).
   - Exactly 1 question mark per script.
   - Respectful South Indian English honorifics (Sir, Ma'am, garu, andi, Namaste).
   - Zero forbidden casual slang (bro, dude, macha, bhai, yaar).
2. Zero unauthorized freebies (free foam washes, free interior spas, free windshields)
   across both docs/sales_psychology_knowledge_base.md and docs/strategic_challenges_and_mitigations.md.
3. Single question discipline and guardrail compliance in Trap 4 and Trap 5 scripts.
4. Turnaround conditionality in O8 script.
"""

import os
import re
import sys
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))

KB_FILE = os.path.join(PROJECT_ROOT, "docs", "sales_psychology_knowledge_base.md")
STRAT_FILE = os.path.join(PROJECT_ROOT, "docs", "strategic_challenges_and_mitigations.md")

HONORIFICS_PATTERN = r"\b(sir|ma'am|garu|andi|namaste)\b"
SLANG_PATTERN = r"\b(bro|dude|macha|bhai|yaar)\b"


class TestM1KnowledgeBaseGuardrails(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(KB_FILE, "r", encoding="utf-8") as f:
            cls.kb_text = f.read()
        with open(STRAT_FILE, "r", encoding="utf-8") as f:
            cls.strat_text = f.read()

        # Extract O1-O10 sections and their conversational scripts
        cls.o_scripts = {}
        o_sections = re.findall(
            r"(####\s+O(\d+):[^\n]*\n(?:(?!####\s+O\d+:|---\n|\Z)[\s\S])*)",
            cls.kb_text,
        )
        for full_sec, num in o_sections:
            idx = int(num)
            script_match = re.search(
                r">\s*\*(?:\"|')(.*?)(?:\"|')\*\s*(?:\((.*?)\))?",
                full_sec,
                re.DOTALL,
            )
            if script_match:
                script_text = script_match.group(1).replace("\n", " ").strip()
                annotated = script_match.group(2)
                cls.o_scripts[idx] = {
                    "raw": script_text,
                    "annotated": annotated,
                    "section": full_sec,
                }

    def test_all_10_objection_scripts_exist(self):
        """Rule: All 10 objection scripts (O1 to O10) must be present in knowledge base."""
        self.assertEqual(
            len(self.o_scripts),
            10,
            f"Expected exactly 10 objection scripts, found {len(self.o_scripts)}: {list(self.o_scripts.keys())}",
        )
        for i in range(1, 11):
            self.assertIn(i, self.o_scripts, f"Missing script for O{i}")

    def test_o1_to_o10_word_count_strictly_under_45(self):
        """Rule: All O1-O10 scripts must strictly adhere to the One-Breath Rule (<45 words)."""
        for i in range(1, 11):
            script_data = self.o_scripts[i]
            script = script_data["raw"]
            words = script.split()
            word_count = len(words)
            self.assertLess(
                word_count,
                45,
                f"VIOLATION in O{i}: Word count {word_count} is not strictly < 45 words. Script: '{script}'",
            )

    def test_o1_to_o10_single_question_discipline(self):
        """Rule: Every O1-O10 script must end with exactly ONE calibrated discovery/closing question."""
        for i in range(1, 11):
            script_data = self.o_scripts[i]
            script = script_data["raw"]
            question_count = script.count("?")
            self.assertEqual(
                question_count,
                1,
                f"VIOLATION in O{i}: Expected exactly 1 question ('?'), found {question_count}. Script: '{script}'",
            )

    def test_o1_to_o10_south_indian_honorifics(self):
        """Rule: Every O1-O10 script must use respectful South Indian English honorifics (Sir, Ma'am, garu, andi, Namaste)."""
        for i in range(1, 11):
            script_data = self.o_scripts[i]
            script = script_data["raw"]
            match = re.search(HONORIFICS_PATTERN, script, re.IGNORECASE)
            self.assertIsNotNone(
                match,
                f"VIOLATION in O{i}: Missing respectful South Indian honorific (Sir, Ma'am, garu, andi, Namaste). Script: '{script}'",
            )

    def test_o1_to_o10_zero_forbidden_slang(self):
        """Rule: Every O1-O10 script must have zero casual slang (bro, dude, macha, bhai, yaar)."""
        for i in range(1, 11):
            script_data = self.o_scripts[i]
            script = script_data["raw"]
            match = re.search(SLANG_PATTERN, script, re.IGNORECASE)
            self.assertIsNone(
                match,
                f"VIOLATION in O{i}: Found forbidden casual slang '{match.group(0) if match else ''}'. Script: '{script}'",
            )

    def test_o8_turnaround_time_conditionality(self):
        """Rule: O8 script must explicitly mandate turnaround timeline is confirmed ONLY after in-person bay inspection."""
        script_data = self.o_scripts.get(8)
        self.assertIsNotNone(script_data, "O8 script missing")
        script = script_data["raw"].lower()
        self.assertIn(
            "exact delivery timeline is confirmed only after in-person bay inspection",
            script,
            "VIOLATION in O8: Missing mandatory inspection conditionality phrasing.",
        )

    def test_zero_unauthorized_freebies_in_both_docs(self):
        """Rule: Zero unauthorized freebies (free foam wash, free windshield, free interior) across KB and Strategic docs."""
        # 1. Strictly forbidden promotional offer phrases (must NEVER appear anywhere)
        forbidden_promotions = [
            r"complimentary\s+(?:first\s+)?(?:maintenance\s+)?foam\s+wash",
            r"includes?\s+(?:a\s+)?(?:free|complimentary)\s+foam\s+wash",
            r"includes?\s+(?:a\s+)?(?:free|complimentary)\s+windshield",
            r"free\s+interior\s+detailing\s+included",
            r"complimentary\s+interior\s+spa\s+included",
            r"includes?\s+(?:a\s+)?(?:free|complimentary)\s+ceramic\s+coating",
            r"includes?\s+(?:a\s+)?(?:free|complimentary)\s+ppf",
        ]
        for pattern in forbidden_promotions:
            self.assertIsNone(
                re.search(pattern, self.kb_text, re.IGNORECASE),
                f"VIOLATION in Knowledge Base: Found unauthorized promotional freebie matching '{pattern}'",
            )
            self.assertIsNone(
                re.search(pattern, self.strat_text, re.IGNORECASE),
                f"VIOLATION in Strategic Challenges: Found unauthorized promotional freebie matching '{pattern}'",
            )

        # 2. General freebie keywords (must ONLY appear in guardrails, prohibitions, or dealer-criticism contexts)
        keyword_patterns = [
            r"free\s+foam\s+wash",
            r"free\s+windshield",
            r"complimentary\s+windshield",
            r"free\s+interior",
            r"complimentary\s+interior",
            r"free\s+ceramic\s+coating",
            r"free\s+ppf",
        ]
        for pattern in keyword_patterns:
            for doc_name, doc_text in [("Knowledge Base", self.kb_text), ("Strategic Challenges", self.strat_text)]:
                for m in re.finditer(pattern, doc_text, re.IGNORECASE):
                    start = max(0, m.start() - 250)
                    end = min(len(doc_text), m.end() + 250)
                    context_window = doc_text[start:end].lower()
                    is_prohibition = any(
                        k in context_window
                        for k in [
                            "zero",
                            "no free",
                            "never",
                            "dealer",
                            "trap",
                            "unauthorized",
                            "guardrail",
                            "rule",
                        ]
                    )
                    self.assertTrue(
                        is_prohibition,
                        f"VIOLATION in {doc_name}: Unapproved freebie mention outside guardrail/prohibition context matching '{pattern}': '{m.group(0)}'",
                    )

    def test_trap_4_single_question_and_bridge_guardrails(self):
        """Rule: Trap 4 corrected script in docs/strategic_challenges_and_mitigations.md must have 1 question and <45 words."""
        trap_4_match = re.search(
            r"###\s+2\.4\s+Trap\s+4:[^\n]*\n(?:(?!###\s+2\.\d+|\Z)[\s\S])*",
            self.strat_text,
        )
        self.assertIsNotNone(trap_4_match, "Trap 4 section not found in strategic challenges doc.")
        trap_4_text = trap_4_match.group(0)

        script_match = re.search(
            r"-\s*\*\*Corrected[^\n]*\*\*:\s*\n\s*>\s*\*(?:\"|')(.*?)(?:\"|')\*\s*(?:\((.*?)\))?",
            trap_4_text,
        )
        self.assertIsNotNone(script_match, "Trap 4 corrected script not found.")
        script = script_match.group(1).replace("\n", " ").strip()

        # Word count check (<45 words)
        words = script.split()
        self.assertLess(
            len(words),
            45,
            f"VIOLATION in Trap 4: Word count {len(words)} is not strictly < 45 words. Script: '{script}'",
        )

        # Single question check
        q_count = script.count("?")
        self.assertEqual(
            q_count,
            1,
            f"VIOLATION in Trap 4: Expected exactly 1 question ('?'), found {q_count}. Script: '{script}'",
        )

        # Honorific check
        self.assertIsNotNone(
            re.search(HONORIFICS_PATTERN, script, re.IGNORECASE),
            f"VIOLATION in Trap 4: Missing respectful South Indian honorific. Script: '{script}'",
        )

        # Zero slang
        self.assertIsNone(
            re.search(SLANG_PATTERN, script, re.IGNORECASE),
            f"VIOLATION in Trap 4: Found casual slang. Script: '{script}'",
        )

    def test_trap_5_word_count_and_single_question(self):
        """Rule: Trap 5 corrected script must have word count <45 words, annotated 38 words, clean em-dashes, and 1 question."""
        trap_5_match = re.search(
            r"###\s+2\.5\s+Trap\s+5:[^\n]*\n(?:(?!###\s+2\.\d+|##\s+3\.|\Z)[\s\S])*",
            self.strat_text,
        )
        self.assertIsNotNone(trap_5_match, "Trap 5 section not found in strategic challenges doc.")
        trap_5_text = trap_5_match.group(0)

        script_match = re.search(
            r"-\s*\*\*Corrected[^\n]*\*\*:\s*\n\s*>\s*\*(?:\"|')(.*?)(?:\"|')\*\s*(?:\((.*?)\))?",
            trap_5_text,
        )
        self.assertIsNotNone(script_match, "Trap 5 corrected script not found.")
        script = script_match.group(1).replace("\n", " ").strip()
        annotated = script_match.group(2)

        words = script.split()
        self.assertLess(
            len(words),
            45,
            f"VIOLATION in Trap 5: Word count {len(words)} is not strictly < 45 words. Script: '{script}'",
        )
        self.assertIn(
            "38 words",
            annotated or "",
            f"VIOLATION in Trap 5: Annotation expected '38 words', found '{annotated}'",
        )

        q_count = script.count("?")
        self.assertEqual(
            q_count,
            1,
            f"VIOLATION in Trap 5: Expected exactly 1 question ('?'), found {q_count}. Script: '{script}'",
        )

        # Ensure em-dashes have spaces around them or are cleanly spaced
        self.assertNotIn(
            "mirrors—the",
            script,
            "VIOLATION in Trap 5: Unspaced em-dash 'mirrors—the' detected.",
        )
        self.assertNotIn(
            "stones—at",
            script,
            "VIOLATION in Trap 5: Unspaced em-dash 'stones—at' detected.",
        )
        self.assertIn(
            "mirrors — the",
            script,
            "VIOLATION in Trap 5: Expected clean spaced em-dash 'mirrors — the'.",
        )


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestM1KnowledgeBaseGuardrails)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
