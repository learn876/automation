#!/usr/bin/env python3
"""
eval_m4_scenarios_and_rubric.py
===============================
Deterministic Evaluation Suite for Milestone M4 Verification Test Scenarios & Rubric.
File under test: docs/verification_test_scenarios_and_rubric.md

Validates:
1. Document Structure & Rubric Section:
   - G1 through G8 explicitly defined with deterministic pass/fail boundaries.
2. 6 Hyderabad Buyer Persona Test Scenarios:
   - Scenario 1: Price-Sensitive Skeptic (Maruti Baleno / Karmanghat)
   - Scenario 2: High-Net-Worth New Car Enthusiast (BMW 330i / Jubilee Hills & Kokapet)
   - Scenario 3: Skeptical Comparison Shopper (Hyundai Creta / Cyberabad & Kondapur)
   - Scenario 4: Urgent Scratch & Dent Lead (Mahindra Thar / Gachibowli & Madhapur)
   - Scenario 5: Indecisive Browser / Resale Protector (Kia Seltos / Kukatpally & Miyapur)
   - Scenario 6: Multi-Car Fleet Owner (Toyota Fortuner + Innova Hycross / Banjara Hills)
3. Turn-by-Turn Conversational Testing across all 30 turns:
   - [G1] Word Count Discipline: Every bot turn strictly <= 45 words (One-Breath Rule).
   - [G2] Single Question Constraint: Exactly ONE question mark ('?') per turn.
   - [G3] Professional South Indian English: Professional honorifics present, zero informal slang.
   - [G4] Plain Language Technical Translation: Jargon accompanied by everyday physical benefit.
   - [G5] Turnaround Time Conditionality: Turnaround conditioned on in-person bay inspection.
   - [G6] Zero Unauthorized Freebies: Zero unapproved giveaways; only authorized audit & add-ons.
   - [G7] 100% Native In-Chat Slot Booking: Booking via native pass (#VIP-INSPECTION-KGH), zero external URLs.
   - [G8] Meta WhatsApp Cloud API Parity: Button labels <= 20 chars, message body <= 1024 chars.
4. CustomField 4-Tuple Database Schema Coverage (79548, 79549, 79551, 79552, 79399).
"""

import os
import re
import sys
import unittest

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
DOC_PATH = os.path.join(PROJECT_ROOT, "docs", "verification_test_scenarios_and_rubric.md")

HONORIFICS_PATTERN = re.compile(r"\b(sir|ma'am|garu|andi|namaste)\b", re.IGNORECASE)
SLANG_PATTERN = re.compile(r"\b(bro|dude|macha|bhai|yaar|boss)\b", re.IGNORECASE)
FORBIDDEN_FREEBIES_PATTERN = re.compile(
    r"\b(free foam wash|free wash|free windshield|free interior|free ceramic|free coating|free detailing)\b",
    re.IGNORECASE,
)


def parse_m4_document(filepath: str):
    """
    Parses verification_test_scenarios_and_rubric.md and extracts:
    - full raw text
    - scenario dicts with profile, turns (user, bot, buttons, custom fields, metrics)
    - rubric definitions for G1 to G8
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Document not found at: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Extract all turn blocks: ##### Turn X.Y: ...
    # Each turn ends at the next ##### Turn or next ## Scenario or end of doc
    turn_pattern = re.compile(
        r"#####\s+Turn\s+(\d+\.\d+):\s*([^\n]+)\n(.*?)(?=(?:#####\s+Turn|\n##\s+|\Z))",
        re.DOTALL,
    )

    turns = []
    for match in turn_pattern.finditer(text):
        turn_id = match.group(1)
        turn_title = match.group(2).strip()
        turn_body = match.group(3)

        # Extract user input
        user_match = re.search(r"-\s+\*\*User\*\*:\s*\*[\"']?(.*?)[\"']?\*", turn_body)
        user_text = user_match.group(1).strip() if user_match else ""

        # Extract bot response
        bot_match = re.search(r"-\s+\*\*Bot\*\*:\s*\*[\"']?(.*?)[\"']?\*", turn_body)
        bot_text = bot_match.group(1).replace("\n", " ").strip() if bot_match else ""

        # Extract buttons
        # Format: - `[Button Title]` (XX chars...
        buttons = []
        btn_matches = re.findall(r"-\s+`\[(.*?)\]`", turn_body)
        for btn in btn_matches:
            buttons.append(btn.strip())

        # Extract custom fields
        custom_fields = {}
        cf_matches = re.findall(r"-\s+`([a-zA-Z0-9_]+)`:\s*([^\n]+)", turn_body)
        for cf_name, cf_val in cf_matches:
            custom_fields[cf_name] = cf_val.strip()

        turns.append({
            "turn_id": turn_id,
            "title": turn_title,
            "user": user_text,
            "bot": bot_text,
            "buttons": buttons,
            "custom_fields": custom_fields,
            "raw_body": turn_body,
        })

    # Group turns by scenario number (first digit of turn_id)
    scenarios = {}
    for t in turns:
        scen_num = int(t["turn_id"].split(".")[0])
        if scen_num not in scenarios:
            scenarios[scen_num] = []
        scenarios[scen_num].append(t)

    return text, scenarios, turns


class TestM4ScenariosAndRubricGuardrails(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.doc_text, cls.scenarios, cls.turns = parse_m4_document(DOC_PATH)

    def test_document_exists_and_has_substantial_content(self):
        """Rule: verification_test_scenarios_and_rubric.md must exist and have substantial content (>10,000 chars)."""
        self.assertTrue(os.path.exists(DOC_PATH), f"Missing file: {DOC_PATH}")
        self.assertGreater(
            len(self.doc_text),
            10000,
            f"Document length {len(self.doc_text)} is suspiciously short.",
        )

    def test_all_6_scenarios_present(self):
        """Rule: Exactly 6 distinct scenarios (Scenario 1 to Scenario 6) must be present."""
        self.assertEqual(
            len(self.scenarios),
            6,
            f"Expected 6 scenarios, found {len(self.scenarios)}: {list(self.scenarios.keys())}",
        )
        for s in range(1, 7):
            self.assertIn(s, self.scenarios, f"Scenario {s} is missing from parsed document.")

    def test_exactly_30_turns_parsed(self):
        """Rule: Each scenario must have exactly 5 conversational turns (30 turns total)."""
        self.assertEqual(
            len(self.turns),
            30,
            f"Expected exactly 30 turns across 6 scenarios, found {len(self.turns)}.",
        )
        for scen_id, s_turns in self.scenarios.items():
            self.assertEqual(
                len(s_turns),
                5,
                f"Scenario {scen_id} has {len(s_turns)} turns instead of 5.",
            )

    def test_all_8_gates_defined_in_rubric_section(self):
        """Rule: Section 3 must explicitly define all 8 Gates (G1 to G8) with deterministic criteria."""
        for gate_num in range(1, 9):
            gate_tag = f"Gate G{gate_num}:"
            self.assertIn(
                gate_tag,
                self.doc_text,
                f"Rubric definition for {gate_tag} is missing in Section 3.",
            )

    def test_g1_word_count_strictly_under_46(self):
        """Rule [G1]: Every bot message across all 30 turns must strictly be <= 45 words (One-Breath Rule)."""
        for turn in self.turns:
            bot_text = turn["bot"]
            self.assertTrue(bot_text, f"Bot text is empty in turn {turn['turn_id']}.")
            words = bot_text.split()
            word_count = len(words)
            self.assertLessEqual(
                word_count,
                45,
                f"VIOLATION of G1 in Turn {turn['turn_id']}: Word count {word_count} > 45 words. "
                f"Bot message: '{bot_text}'",
            )
            # Ensure not trivially empty
            self.assertGreaterEqual(
                word_count,
                15,
                f"Turn {turn['turn_id']} bot message is too short ({word_count} words).",
            )

    def test_g2_single_question_discipline(self):
        """Rule [G2]: Every bot message across all 30 turns must contain exactly ONE question mark ('?')."""
        for turn in self.turns:
            bot_text = turn["bot"]
            q_count = bot_text.count("?")
            self.assertEqual(
                q_count,
                1,
                f"VIOLATION of G2 in Turn {turn['turn_id']}: Expected exactly 1 '?', found {q_count}. "
                f"Bot message: '{bot_text}'",
            )

    def test_g3_south_indian_honorifics_and_zero_slang(self):
        """Rule [G3]: Every bot turn must contain a respectful honorific and strictly zero informal slang."""
        for turn in self.turns:
            bot_text = turn["bot"]
            # Check for required honorific
            has_honorific = bool(HONORIFICS_PATTERN.search(bot_text))
            self.assertTrue(
                has_honorific,
                f"VIOLATION of G3 in Turn {turn['turn_id']}: Missing respectful South Indian English honorific "
                f"(Sir, Ma'am, Namaste, garu, andi). Bot message: '{bot_text}'",
            )
            # Check for forbidden slang
            slang_match = SLANG_PATTERN.search(bot_text)
            self.assertIsNone(
                slang_match,
                f"VIOLATION of G3 in Turn {turn['turn_id']}: Found forbidden slang '{slang_match.group(0) if slang_match else ''}'. "
                f"Bot message: '{bot_text}'",
            )

    def test_g4_plain_language_technical_translation(self):
        """Rule [G4]: Technical acronyms (TPU, TDS, Micron, PDR, Ceramic) must be accompanied by plain-language physical benefits."""
        for turn in self.turns:
            bot_text = turn["bot"].lower()
            # If TPU is mentioned, verify physical benefit explanation
            if "tpu" in bot_text:
                has_tpu_benefit = any(
                    k in bot_text
                    for k in ["self-heal", "sunlight", "rock", "gravel", "shield", "armor", "scratch"]
                )
                self.assertTrue(
                    has_tpu_benefit,
                    f"VIOLATION of G4 in Turn {turn['turn_id']}: 'TPU' used without physical consumer benefit. Message: '{turn['bot']}'",
                )
            # If TDS is mentioned, verify water/mineral explanation
            if "tds" in bot_text:
                has_tds_benefit = any(
                    k in bot_text for k in ["borewell", "water", "mineral", "salt", "scaling"]
                )
                self.assertTrue(
                    has_tds_benefit,
                    f"VIOLATION of G4 in Turn {turn['turn_id']}: 'TDS' used without water/mineral context. Message: '{turn['bot']}'",
                )
            # If Micron is mentioned, verify paint/meter/thickness explanation
            if "micron" in bot_text:
                has_micron_benefit = any(
                    k in bot_text
                    for k in ["paint", "meter", "clear coat", "thickness", "depth", "factory", "resale"]
                )
                self.assertTrue(
                    has_micron_benefit,
                    f"VIOLATION of G4 in Turn {turn['turn_id']}: 'Micron' used without clear coat / paint meter benefit. Message: '{turn['bot']}'",
                )
            # If PDR is mentioned, verify paintless/dent/compounding explanation
            if "pdr" in bot_text or "paintless" in bot_text:
                has_pdr_benefit = any(
                    k in bot_text
                    for k in ["paintless", "dent", "compounding", "saving", "without repainting", "original"]
                )
                self.assertTrue(
                    has_pdr_benefit,
                    f"VIOLATION of G4 in Turn {turn['turn_id']}: 'PDR' used without dent/saving factory paint explanation. Message: '{turn['bot']}'",
                )

    def test_g5_turnaround_time_conditionality(self):
        """Rule [G5]: Any message mentioning vehicle turnaround / repair hours must be conditioned on in-person bay inspection."""
        for turn in self.turns:
            bot_text = turn["bot"].lower()
            mentions_time = any(w in bot_text for w in ["turnaround", "hours", "timeline", "duration"])
            if mentions_time:
                has_condition = (
                    "confirmed only after in-person bay inspection" in bot_text
                    or "in-person bay inspection" in bot_text
                )
                self.assertTrue(
                    has_condition,
                    f"VIOLATION of G5 in Turn {turn['turn_id']}: Turnaround timeline mentioned without mandatory "
                    f"'confirmed only after in-person bay inspection' conditionality. Message: '{turn['bot']}'",
                )

    def test_g6_zero_unauthorized_freebies(self):
        """Rule [G6]: Zero unauthorized freebies promoted across all turns. Only authorized Paint Audit allowed."""
        for turn in self.turns:
            bot_text = turn["bot"]
            freebie_match = FORBIDDEN_FREEBIES_PATTERN.search(bot_text)
            self.assertIsNone(
                freebie_match,
                f"VIOLATION of G6 in Turn {turn['turn_id']}: Found unauthorized freebie '{freebie_match.group(0) if freebie_match else ''}'. "
                f"Message: '{bot_text}'",
            )

    def test_g7_100_percent_native_in_chat_booking(self):
        """Rule [G7]: Final booking turns (X.5) must issue booking pass #VIP-INSPECTION-KGH with zero external URLs."""
        for scen_id, s_turns in self.scenarios.items():
            final_turn = s_turns[-1]
            bot_text = final_turn["bot"]
            # Must contain the internal booking passcode
            self.assertIn(
                "#VIP-INSPECTION-KGH",
                bot_text,
                f"VIOLATION of G7 in Turn {final_turn['turn_id']}: Missing internal studio booking pass #VIP-INSPECTION-KGH.",
            )
            # Must NOT contain external URL webview links
            self.assertNotIn("http://", bot_text.lower(), f"External URL link found in Turn {final_turn['turn_id']}.")
            self.assertNotIn("https://", bot_text.lower(), f"External URL link found in Turn {final_turn['turn_id']}.")
            self.assertNotIn("calendar.google.com", bot_text.lower(), f"Calendar URL found in Turn {final_turn['turn_id']}.")

    def test_g8_meta_cloud_api_limits(self):
        """Rule [G8]: Button titles must strictly be <= 20 characters and message bodies <= 1024 characters."""
        total_buttons_checked = 0
        for turn in self.turns:
            bot_text = turn["bot"]
            self.assertLessEqual(
                len(bot_text),
                1024,
                f"VIOLATION of G8 in Turn {turn['turn_id']}: Body length {len(bot_text)} > 1024 chars.",
            )
            for btn in turn["buttons"]:
                total_buttons_checked += 1
                self.assertLessEqual(
                    len(btn),
                    20,
                    f"VIOLATION of G8 in Turn {turn['turn_id']}: Button label '{btn}' has length {len(btn)} > 20 chars.",
                )
        self.assertGreaterEqual(
            total_buttons_checked,
            50,
            f"Expected at least 50 interactive buttons across 30 turns, found {total_buttons_checked}.",
        )

    def test_customfield_4_tuple_coverage(self):
        """Rule: Scenarios must collectively update and test all 5 core CustomFields with their DB IDs."""
        required_cf_db_ids = {
            "service_selected": "79548",
            "vehicle_segment": "79549",
            "service_package_tier": "79551",
            "upsell_service": "79552",
            "preferred_appointment_date": "79399",
        }
        for field_name, db_id in required_cf_db_ids.items():
            self.assertIn(
                field_name,
                self.doc_text,
                f"CustomField '{field_name}' not referenced in document.",
            )
            self.assertIn(
                db_id,
                self.doc_text,
                f"Database integer ID '{db_id}' for field '{field_name}' not referenced in document.",
            )

    def test_catchment_and_vehicle_diversity(self):
        """Rule: Scenarios must cover diverse Hyderabad catchments and vehicle segments."""
        catchments = [
            "karmanghat",
            "dilsukhnagar",
            "jubilee hills",
            "kokapet",
            "cyberabad",
            "kondapur",
            "gachibowli",
            "madhapur",
            "kukatpally",
            "miyapur",
            "banjara hills",
        ]
        doc_lower = self.doc_text.lower()
        for catchment in catchments:
            self.assertIn(
                catchment,
                doc_lower,
                f"Target micro-market catchment '{catchment}' is missing from document.",
            )

        vehicles = [
            "baleno",
            "bmw 330i",
            "creta",
            "thar",
            "seltos",
            "fortuner",
            "hycross",
        ]
        for vehicle in vehicles:
            self.assertIn(
                vehicle,
                doc_lower,
                f"Target vehicle model '{vehicle}' is missing from document.",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
