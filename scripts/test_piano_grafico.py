"""Collegamento tra classificazione, scaletta, catalogo e piano."""
from test_validate_deck import DECK, OUTLINE, PATH
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest


class Pipeline(unittest.TestCase):
    def invoke(self, outline=OUTLINE, topic="didattica"):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / 'deck.json'
            s = Path(tmp) / 'scaletta.json'
            d.write_text(json.dumps(DECK), encoding="utf-8")
            s.write_text(json.dumps(outline), encoding="utf-8")
            return subprocess.run([sys.executable, "-B", str(PATH.with_name("piano_grafico.py")), str(d),
                                   "--scaletta", str(s), "--archetipo", topic],
                                  capture_output=True, text=True, check=False)

    def test_pipeline(self):
        classifier = PATH.parents[2] / "scalette/scripts/classify_topic.py"
        topic = json.loads(subprocess.check_output([sys.executable, "-B", str(classifier),
                                                    "Osservazione educativa"]))["archetype"]
        result = self.invoke(topic=topic)
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan["archetype"], "didattica")
        self.assertEqual([x["composition"] for x in plan["slides"]], ["APERTURA", "PROVA", "RISCONTRO"])
        self.assertTrue(plan["slides"][1]["neutral"] and plan["slides"][1]["scale_in_test"])
        self.assertNotIn('"answer"', result.stdout)
        for x in DECK["slides"]:
            self.assertNotIn(x["title"], result.stdout)

    def test_stop(self):
        for result in (self.invoke(topic="generale"), self.invoke(outline=None),
                       self.invoke(outline=dict(OUTLINE, version="v03"))):
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)
