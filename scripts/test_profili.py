"""Verifica il catalogo editoriale, indipendente da rete e font installati."""
import json
from pathlib import Path
import re
import unittest

REDAZIONE = Path(__file__).resolve().parents[1] / "plugins/preparazione-corsi/skills/redazione"
PROFILI = {"sicurezza", "normativa", "tecnico", "soft-skills", "sanita", "produzione", "generale", "didattica"}
RUOLI = {"definizione", "attenzione", "esempio", "ricorda", "esercizio", "corretto", "scorretto", "riferimento_normativo"}
PAGINE = {"APERTURA", "CONCETTO", "CONFRONTO", "SCALA", "PROVA", "RISCONTRO", "CASO", "PASSI", "DATI", "RELAZIONI", "SINTESI"}
FONT = {"Calibri", "Calibri Light", "Arial", "Arial Black", "Cambria", "Georgia", "Consolas"}


def chiavi_distinte(coppie):
    oggetto = dict(coppie)
    if len(oggetto) != len(coppie):
        raise ValueError("Chiave duplicata nel catalogo")
    return oggetto


def luminanza(colore):
    """Luminanza relativa in sRGB lineare, senza arrotondare i canali."""
    if not re.fullmatch(r"#[0-9A-F]{6}", colore):
        raise ValueError(f"Colore non valido: {colore!r}")
    rgb = [int(colore[i:i+2], 16) / 255 for i in (1, 3, 5)]
    canali = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
    return sum(k*v for k, v in zip((.2126, .7152, .0722), canali))


def contrasto(testo, fondo):
    scuro, chiaro = sorted((luminanza(testo), luminanza(fondo)))
    return (chiaro + .05) / (scuro + .05)


def coppie_testo(profilo):
    for sfondo in ("bg", "surface"):
        for testo in ("ink", "ink_muted", "primary", "mandatory", "danger", "safe"):
            yield "pagina", testo, sfondo
    for sfondo in ("accent", "primary", "dark", "warning", "safe", "danger", "mandatory"):
        yield "fondo pieno", "on_" + sfondo, sfondo
    if "highlight_dark" in profilo["color"]:
        yield "richiamo scuro", "highlight_dark", "dark"
    for nome, blocco in profilo["components"].items():
        yield nome, blocco["text"], blocco["fill"]
        yield nome, blocco["label_color"], blocco["fill"]


class TestProfili(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogo = json.loads((REDAZIONE / "references/profili.json").read_text(encoding="utf-8"),
                                   object_pairs_hook=chiavi_distinte)
        cls.profili = cls.catalogo["profiles"]

    def test_contrasto_riferimenti(self):
        self.assertEqual(contrasto("#000000", "#FFFFFF"), 21)
        self.assertEqual(contrasto("#123456", "#123456"), 1)
        self.assertLess(contrasto("#777777", "#FFFFFF"), 4.5)
        self.assertGreater(contrasto("#767676", "#FFFFFF"), 4.5)
        with self.assertRaises(ValueError):
            contrasto("#fff", "#000000")

    def test_configurazione(self):
        self.assertEqual(set(self.profili), PROFILI)
        self.assertEqual(self.catalogo["fallback"], "generale")
        self.assertEqual(set(self.catalogo["roles"]), RUOLI)
        self.assertEqual(self.catalogo["type_scale"], dict(cover_title=72, section_title=72, title=46, body=26, label=20, caption=20, big_number=72))
        regole = self.catalogo["policy"]
        self.assertEqual(regole["scope"], "editoriale-v1")
        self.assertFalse(regole["download_assets"])
        self.assertFalse(regole["generated_illustrations"])
        self.assertEqual(regole["min_text_contrast"], 4.5)
        self.assertEqual(regole["min_graphic_contrast"], 3)
        self.assertEqual(regole["max_font_families"], 2)
        self.assertEqual(regole["max_components"], 3)
        for ruolo, dati in self.catalogo["roles"].items():
            for lingua in ("it", "en"):
                self.assertTrue(dati["label"][lingua].strip(), ruolo)
            self.assertTrue(dati["purpose"].strip(), ruolo)
            self.assertRegex(dati["icon"], "^[a-z-]+$")

    def test_completezza(self):
        for nome, profilo in self.profili.items():
            with self.subTest(profilo=nome):
                self.assertEqual(set(profilo["components"]), RUOLI)
                for blocco in profilo["components"].values():
                    self.assertTrue(blocco["treatment"].strip())
                self.assertTrue(profilo["preferred"])
                self.assertLessEqual(set(profilo["preferred"]), PAGINE)
                self.assertTrue(all(profilo[x].strip() for x in ("scope", "usage", "limits")))
                caratteri = profilo["font"]
                self.assertLessEqual({caratteri[k] for k in ("heading", "body", "fallback")}, FONT)
                famiglie = {caratteri[k] for k in ("heading", "body", "mono")} - {None}
                self.assertLessEqual(famiglie, FONT)
                self.assertLessEqual(len(famiglie), 2)
                self.assertTrue(1.1 <= profilo["line_spacing"] <= 1.5)
                self.assertFalse(profilo["shape"]["shadow"])
                self.assertEqual(profilo["shape"]["corner_radius_in"], 0)
                self.assertIn(profilo["icon_weight"], {"regular", "light", "fill", "bold", "duotone"})
                for valore in profilo["color"].values():
                    self.assertRegex(valore, r"^#[0-9A-F]{6}$")

    def test_coppie_testo(self):
        for nome, profilo in self.profili.items():
            colori = profilo["color"]
            for ruolo, testo, fondo in coppie_testo(profilo):
                with self.subTest(profilo=nome, ruolo=ruolo, testo=testo, fondo=fondo):
                    self.assertGreaterEqual(contrasto(colori[testo], colori[fondo]), 4.5)

    def test_serie_su_fondo_chiaro(self):
        for nome, profilo in self.profili.items():
            colori = profilo["color"]
            serie = profilo["chart"]
            self.assertGreaterEqual(len(serie), 2)
            self.assertEqual(len({colori[s] for s in serie}), len(serie))
            for segno in serie:
                for fondo in ("bg", "surface"):
                    with self.subTest(profilo=nome, segno=segno, fondo=fondo):
                        self.assertGreaterEqual(contrasto(colori[segno], colori[fondo]), 3)


if __name__ == "__main__":
    unittest.main()
