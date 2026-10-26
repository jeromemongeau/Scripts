import unittest

from build_fiches import resolve, unlocked_by, scenario_md, event_md

LABELS = {
    "scenario": {"rewards": {"fh": {"001": "(Gain 2+X morale.)"}}},
    "monster": {"city-guard": "City Guard", "algox-archer": "Algox Archer"},
    "events": {"fh": {"boat": {"B-01": {
        "narrative": "You crash.<br><br>What now?",
        "options": {"A": {"narrative": "Climb.", "outcomes": {"1": {"narrative": "Nice view."}}}},
    }}}},
}


class ResolveTest(unittest.TestCase):
    def test_data_label_is_looked_up(self):
        self.assertEqual(resolve("%data.scenario.rewards.fh.001%", LABELS), "(Gain 2+X morale.)")

    def test_section_and_scenario_refs(self):
        self.assertEqual(resolve("Read %data.section:36.7% now", LABELS), "Read section 36.7 now")
        self.assertEqual(resolve("Follow %game.scenarioNumber:71%", LABELS), "Follow scénario 71")

    def test_game_tokens_become_words(self):
        self.assertEqual(resolve("%game.action.heal:1%", LABELS), "heal 1")
        self.assertEqual(resolve("lose 1 %game.resource.lumber%", LABELS), "lose 1 lumber")

    def test_html_is_cleaned(self):
        self.assertEqual(resolve("a<br>b <i>c</i>", LABELS), "a\nb c")


class UnlockedByTest(unittest.TestCase):
    def test_reverse_index(self):
        scen = [{"index": "1", "unlocks": ["2", "3"]}, {"index": "2", "unlocks": ["3"]}]
        self.assertEqual(unlocked_by(scen), {"2": ["1"], "3": ["1", "2"]})


class ScenarioMdTest(unittest.TestCase):
    def test_contains_key_facts(self):
        s = {
            "index": "1", "name": "A Town in Flames", "complexity": 1,
            "unlocks": ["2", "3"], "monsters": ["algox-archer", "city-guard"],
            "allies": ["city-guard"],
            "requirements": [{"buildings": ["climbing-gear"]}],
            "rewards": {"custom": "%data.scenario.rewards.fh.001%", "morale": "2+X"},
            "lootDeckConfig": {"money": 6, "rockroot": 1},
        }
        md = scenario_md(s, LABELS, {"1": ["0"]})
        self.assertIn("### 1 · A Town in Flames", md)
        self.assertIn("Débloqué par : 0", md)
        self.assertIn("Débloque : 2, 3", md)
        self.assertIn("Algox Archer, City Guard", md)
        self.assertIn("Alliés : City Guard", md)
        self.assertIn("climbing-gear", md)
        self.assertIn("(Gain 2+X morale.)", md)
        self.assertIn("money 6, rockroot 1", md)


class EventMdTest(unittest.TestCase):
    def test_event_text_and_options(self):
        p = "data.events.fh.boat.B-01"
        ev = {"cardId": "B-01", "type": "boat", "narrative": f"{p}.narrative", "options": [
            {"label": "A", "narrative": f"{p}.options.A.narrative", "outcomes": [
                {"effects": [{"type": "outcome", "values": ["C"]}]},
                {"narrative": f"{p}.options.A.outcomes.1.narrative",
                 "effects": [{"type": "morale", "values": [1]}]},
            ]},
        ]}
        md = event_md(ev, LABELS)
        self.assertIn("### B-01", md)
        self.assertIn("You crash.", md)
        self.assertIn("**A.** Climb.", md)
        self.assertIn("Nice view.", md)
        self.assertIn("morale 1", md)

    def test_string_effect_is_a_label_reference(self):
        labels = {"events": {"fh": {"x": {"E-1": {"options": {"A": {"outcomes": {"0": {
            "effects": {"0": "Gain 3 gold."}}}}}}}}}}
        ev = {"cardId": "E-1", "type": "x", "options": [{"label": "A", "outcomes": [
            {"effects": ["data.events.fh.x.E-1.options.A.outcomes.0.effects.0"]}]}]}
        self.assertIn("Gain 3 gold.", event_md(ev, labels))

    def test_string_conditions_are_label_references(self):
        labels = {"events": {"fh": {"x": {"E-2": {"options": {"A": {"outcomes": {"0": {
            "condition": "If you have a boat:"}}}}}}}}}
        ev = {"cardId": "E-2", "type": "x", "options": [{"label": "A", "outcomes": [
            {"condition": "data.events.fh.x.E-2.options.A.outcomes.0.condition",
             "effects": [{"type": "morale", "values": [1], "condition": "plain text"}]}]}]}
        md = event_md(ev, labels)
        self.assertIn("If you have a boat:", md)
        self.assertIn("(si plain text) morale 1", md)

    def test_option_without_label(self):
        ev = {"cardId": "E-3", "type": "x", "options": [{"outcomes": [
            {"effects": [{"type": "morale", "values": [2]}]}]}]}
        self.assertIn("**Résolution.**", event_md(ev, {}))


if __name__ == "__main__":
    unittest.main()
