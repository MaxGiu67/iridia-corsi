"""Esempi e prove del contratto. Eseguire con Python 3.11 e jsonschema >= 4.18."""
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

PATH = (Path(__file__).resolve().parents[1]
        / "plugins/preparazione-corsi/skills/redazione/scripts/validate_deck.py")
SPEC = spec_from_file_location("validate_deck", PATH)
checker = module_from_spec(SPEC)
SPEC.loader.exec_module(checker)

META = {"schema_version": "1.0", "archetype": "didattica", "language": "it",
        "course_title": "Corso dimostrativo", "module": "Osservazione", "duration_min": 8,
        "outline_version": "v01"}
COVER = {"slide_type": "copertina", "title": "Osservare insieme"}
SCALE = [{"code": c, "label": t} for c, t in zip("ABCDE", ("sempre", "spesso", "talvolta", "raramente", "mai"))]
PROOF = {"slide_type": "verifica", "title": "Leggi la situazione", "scale": SCALE,
         "blocks": [{"type": "esercizio", "instruction": "Scegli una categoria.", "answer": "D"}]}
FEEDBACK = {"slide_type": "riscontro", "title": "Rileggere la frase", "exercise_slide": 2,
            "answer": "D", "explanation": "L’azione si verifica in poche occasioni."}
DECK = {"meta": META, "slides": [COVER, PROOF, FEEDBACK]}
OUTLINE = {"version": "v01", "slides": [
    {"slide_type": "copertina", "title": "Osservare insieme"},
    {"slide_type": "verifica", "title": "Leggi la situazione"},
    {"slide_type": "riscontro", "title": "Rileggere la frase"},
]}
CHART = {"type": "bar", "categories": ["A", "B"], "series": [{"name": "Prima", "values": [3, 5]}],
         "alt": "A vale tre e B vale cinque."}
DIAGRAM = {"diagram_type": "flow", "nodes": ["Primo", "Secondo"], "edges": [[0, 1]], "alt": "Due passi"}
ITEMS = [{"heading": "Uno", "text": "Seleziona."}, {"heading": "Due", "text": "Sposta."}]
PAIR = {"wrong": {"type": "scorretto", "text": "Interpretazione"},
        "right": {"type": "corretto", "text": "Descrizione"}}
ALERT = {"type": "attenzione", "text": "Rischio."}
REFERENCE = {"type": "riferimento_normativo", "source": "Fonte dimostrativa, paragrafo 1"}


def page(kind, **fields):
    return {"slide_type": kind, "title": "Prova", **fields}


class ContentTests(unittest.TestCase):
    def invalid(self, slide, code=None, meta=META):
        errors, _ = checker.validate({"meta": meta, "slides": [COVER, slide]})
        self.assertTrue(errors)
        if code:
            self.assertIn(code, str(errors))

    def test_schema(self):
        checker.Draft202012Validator.check_schema(checker.SCHEMA)
        def walk(v):
            if isinstance(v, dict):
                if v.get("type") == "object":
                    self.assertIs(v["additionalProperties"], False)
                for value in v.values():
                    walk(value)
            elif isinstance(v, list):
                for value in v:
                    walk(value)
        walk(checker.SCHEMA)

    def test_all_types(self):
        slides = [
            COVER, PROOF, FEEDBACK, page("obiettivi", objectives=["Primo", "Secondo"]),
            page("sezione", number=1), page("concetto", blocks=[{"type": "definizione", "term": "Caso",
            "text": "Un esempio."}, {"type": "esempio", "text": "Una situazione."}]),
            page("elenco", items=ITEMS), page("procedura", steps=ITEMS), page("confronto", **PAIR),
            page("dato", value="12", label="Osservazioni", source="Scheda 1"),
            page("grafico", chart=CHART, takeaway="B supera A", source="Scheda 2"),
            page("schema", diagram=DIAGRAM), page("riepilogo", blocks=[{"type": "ricorda", "points": ["A", "B"]}]),
            page("scala", categories=SCALE, selected="B", text="Esempio svolto"),
            page("caso", text="Una situazione", focus="Una lettura"),
            page("tabella", headers=["A", "B"], rows=[["Uno", "Due"]], alt="Esempio"),
            page("confronto_neutro", left={"label": "A", "text": "Uno"}, right={"label": "B", "text": "Due"}),
            page("chiusura", text="Fine"),
        ]
        self.assertEqual(len(set(s["slide_type"] for s in slides)), 18)
        self.assertEqual(checker.validate({"meta": META, "slides": slides})[0], [])

    def test_outline(self):
        self.assertFalse(checker.validate(DECK, OUTLINE)[0])
        for bad in [None, [], {}, {"version": "v01", "slides": [COVER]}]:
            if bad is None:
                self.assertIn("Solo struttura", checker.validate(DECK, bad)[1][0])
            else:
                self.assertTrue(checker.validate(DECK, bad)[0])
        for deck, code in [
            ({**DECK, "meta": {**META, "outline_version": "v02"}}, "S01"),
            ({**DECK, "slides": DECK["slides"][:-1]}, "S02"),
            ({**DECK, "slides": [COVER, PROOF, {**FEEDBACK, "title": "Diverso"}]}, "S03"),
            ({**DECK, "slides": [COVER, page("concetto", text="Altro"), FEEDBACK]}, "S03"),
        ]:
            self.assertIn(code, str(checker.validate(deck, OUTLINE)[0]))

    def test_style_and_privacy(self):
        self.invalid({**PROOF, "size": 20}, "V02")
        self.invalid({**PROOF, "blocks": [{**PROOF["blocks"][0], "color": "red"}]}, "V02")
        self.invalid(page("grafico", chart={**CHART, "series": [{"font": "x", "values": [3], "name": "v"}]},
                          takeaway="Dati", source="Fonte"), "V02")
        for kind in ("illustration", "photo"):
            self.invalid(page("concetto", visual={"kind": kind, "alt": "A", "file": "esempio.png"}))
        self.invalid({**PROOF, "selected": "A"})
        self.invalid({**PROOF, "title": "Risposta corretta: D"}, "Q06")
        self.invalid({**PROOF, "blocks": [{"type": "esercizio","instruction": "Scegli","options": ["A", "B"]}]}, "Q04")

    def test_errors(self):
        self.invalid(page("concetto", text="  "))
        self.invalid(page("concetto", text="x"*281))
        self.invalid(page("concetto", blocks=[ALERT, ALERT]), "V09")
        self.invalid(page("confronto", wrong=PAIR["right"], right=PAIR["right"]))
        self.invalid(page("concetto", blocks=[PAIR["wrong"]]))
        self.invalid(page("procedura", steps=ITEMS*3), "V05")
        self.invalid(page("tabella", headers=["A", "B"], rows=[["1", "2", "3"]], alt="Valori"), "D03")
        self.invalid(page("scala", categories=SCALE, text="Frequenza", selected="F"), "Q03")
        self.invalid(page("schema", diagram={**DIAGRAM, "edges": [[0, 3]]}), "V19")
        self.invalid(page("grafico", chart={**CHART, "categories": ["Uno"]}, takeaway="Dati", source="x"), "D01")
        self.invalid(page("concetto", visual={"kind": "icon", "concept": "Cosa"}))
        self.invalid(FEEDBACK, "Q01")

    def test_cover(self):
        deck = deepcopy(DECK)
        deck["slides"][0]["notes"] = "Parlato"
        self.assertTrue(checker.validate(deck)[0])
        self.invalid(COVER, "V13")

    def test_norme(self):
        meta = {**META, "archetype": "normativa"}
        s = page("concetto", text="La persona deve intervenire.")
        self.invalid(s, "V12", meta)
        self.assertFalse(checker.validate({"meta": meta, "slides": [COVER, {**s, "blocks": [REFERENCE]}]})[0])

    def test_meta(self):
        self.invalid(PROOF, "V01", {**META, "archetype": "inventato"})
        self.invalid(PROOF, "V20", {**META, "language": "es"})

    def test_json_reader(self):
        with self.assertRaises(ValueError):
            checker._finite("NaN")
        with self.assertRaises(ValueError):
            checker._unique_pairs([("label", "A"), ("label", "B")])


if __name__ == "__main__":
    unittest.main()
