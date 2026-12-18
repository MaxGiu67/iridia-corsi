"""Esegui con python3.11 -B scripts/test_classify_topic.py."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "plugins" / "preparazione-corsi" /
          "skills" / "scalette" / "scripts" / "classify_topic.py")
sys.path.insert(0, str(SCRIPT.parent))
from classify_topic import classify


# I 18 casi della matrice di accettazione, inclusi i sette critici.
CASES = (
    ("Formazione generale lavoratori ex art. 37 D.Lgs. 81/08", "sicurezza"),
    ("Addetti antincendio rischio medio", "sicurezza"),
    ("Il GDPR spiegato ai dipendenti", "normativa"),
    ("Modello 231: ruolo dell'OdV", "normativa"),
    ("Riconoscere il phishing", "tecnico"),
    ("Excel intermedio: tabelle pivot", "tecnico"),
    ("Comunicazione efficace con i colleghi", "soft-skills"),
    ("Gestire i conflitti nel team", "soft-skills"),
    ("Igiene delle mani in RSA", "sanita"),
    ("HACCP per addetti mensa", "sanita"),
    ("Lean e 5S in reparto", "produzione"),
    ("Gestione delle non conformità ISO 9001", "produzione"),
    ("Storia dell'azienda per i neoassunti", "generale"),
    ("GDPR per il personale sanitario", "normativa"),
    ("Procedure di emergenza in ospedale", "sicurezza"),
    ("Leadership per preposti (modulo obbligatorio)", "sicurezza"),
    ("AI Act: obblighi per i deployer", "normativa"),
    ("Prompt engineering per l'ufficio marketing", "tecnico"),
)
ADDITIONAL = (
    ("Leadership per preposti", "soft-skills"),
    ("Excel per l'ufficio qualità", "tecnico"),
    ("Sicurezza informatica / phishing", "tecnico"),
    ("HACCP", "sanita"),
    ("Modulo preposto obbligatorio", "sicurezza"),
    ("D.Lgs. 81/2008", "sicurezza"),
    ("Strumenti per l’osservazione", "didattica"),
    ("Valutare per apprendere", "didattica"),
    ("Dall'osservazione spontanea a quella intenzionale", "didattica"),
    ("L’osservazione nel sistema integrato 0–6", "didattica"),
    ("Progettazione didattica e intelligenza artificiale", "didattica"),
    ("Concorso per docenti della scuola dell'infanzia", "didattica"),
    ("Inclusione scolastica e PEI", "didattica"),
    ("Dattilografia digitale per docenti e personale ATA", "tecnico"),
    ("Excel per insegnanti", "tecnico"),
    ("GDPR per docenti e dirigenti scolastici", "normativa"),
    ("Introduzione ai mercati", "generale"),
    ("Corso sulla bellezza e sulle possibilità", "generale"),
    ("Introduzione alla IA", "tecnico"),
    ("", "generale"),
)


class ClassifyTests(unittest.TestCase):
    def assert_cases(self, cases):
        for title, expected in cases:
            with self.subTest(title=title):
                out = classify(title)
                self.assertEqual(out["archetype"], expected, out)
                self.assertEqual(set(out), {"archetype", "scores", "reason"})
                self.assertEqual(len(out["scores"]), 8)
                self.assertEqual(out, classify(title))

    def test_acceptance(self):
        self.assert_cases(CASES)

    def test_ambiguity_and_school(self):
        self.assert_cases(ADDITIONAL)

    def test_weights_and_cutoff(self):
        self.assertEqual(classify("feedback feedback", "feedback", "feedback", "feedback")["scores"]["soft-skills"], 8)
        self.assertEqual(classify("altro", "", "", "x" * 2000 + " GDPR privacy Excel")["scores"]["normativa"], 0)
        self.assertEqual(classify("", "privacy", "", "privacy")["archetype"], "generale")
        self.assertEqual(classify("", "privacy", "privacy")["archetype"], "normativa")
        self.assertEqual(classify("", "privacy incendi", "privacy incendi")["archetype"], "sicurezza")
        self.assertEqual(classify("", "privacy incendi", "privacy incendi", "privacy")["archetype"], "normativa")
        self.assertEqual(classify("", "privacy incendi", "privacy incendi", "privacy incendi GDPR")["archetype"], "sicurezza")

    def test_cli(self):
        completed = subprocess.run([sys.executable, "-B", str(SCRIPT), "--json", "-"],
                                   text=True, capture_output=True, check=True,
                                   input=json.dumps({"title": "Soft skills", "text": "contenuto privato"}))
        self.assertNotIn("contenuto privato", completed.stdout)
        self.assertEqual(json.loads(completed.stdout)["archetype"], "soft-skills")
        for payload in ('{}', '{"title":3}', '{"title":"x","style":"y"}', '{'):
            invalid = subprocess.run([sys.executable, "-B", str(SCRIPT), "--json", "-"],
                                     text=True, capture_output=True, input=payload)
            self.assertEqual(invalid.returncode, 2)


if __name__ == "__main__":
    unittest.main()
