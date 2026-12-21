"""Verifica in memoria con parti OOXML minime e dati sintetici."""
import io
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent / "grafica"))
from check_pptx import check_pptx, NS


def specimen(x=100, y=100, pt=20, notes=False, title="Esempio riservato", h=1080,
             carattere='', parti=None, forme='', nome='', dopo_copertina=False,
             layout='', titolo_ereditato=False):
    file = io.BytesIO()
    ns = " ".join(f'xmlns:{k}="{v}"' for k,v in NS.items())
    latin = f'<a:latin typeface="{carattere}"/>' if carattere else ''
    ref_copertina = '<p:sldId r:id="cover"/>' if dopo_copertina else ''
    rel_copertina = '<Relationship Id="cover" Type="slide" Target="slides/slide6.xml"/>' if dopo_copertina else ''
    xy = ingombro(x, y, 100, 40) if not titolo_ereditato else ''
    rel_slide = []
    with ZipFile(file,"w") as z:
        z.writestr("ppt/presentation.xml",
            f'<p:presentation {ns}><p:sldIdLst>{ref_copertina}<p:sldId r:id="r1"/></p:sldIdLst>'
            f'<p:sldSz cx="{1920*6350}" cy="{h*6350}"/></p:presentation>')
        z.writestr("ppt/_rels/presentation.xml.rels",
            f'<Relationships>{rel_copertina}<Relationship Id="r1" Type="slide" Target="slides/slide7.xml"/></Relationships>')
        if dopo_copertina:
            z.writestr("ppt/slides/slide6.xml",
                f'<p:sld {ns}><p:cSld name="Copertina"><p:spTree/></p:cSld></p:sld>')
        z.writestr("ppt/slides/slide7.xml",
            f'<p:sld {ns}><p:cSld name="{nome}"><p:spTree><p:sp><p:nvSpPr><p:nvPr>'
            f'<p:ph type="title"/></p:nvPr></p:nvSpPr><p:spPr>{xy}'
            f'</p:spPr><p:txBody><a:p><a:r><a:rPr sz="{pt*100}">{latin}</a:rPr>'
            f'<a:t>{title}</a:t></a:r></a:p></p:txBody></p:sp>{forme}</p:spTree></p:cSld></p:sld>')
        if notes:
            rel_slide.append('<Relationship Id="n" Type="notesSlide" Target="../notesSlides/n.xml"/>')
            z.writestr("ppt/notesSlides/n.xml", f'<p:notes {ns}><p:sp>'
                       '<p:nvSpPr><p:nvPr><p:ph type="body"/></p:nvPr></p:nvSpPr>'
                       '<a:t>Fonti riservate</a:t></p:sp></p:notes>')
        if layout:
            rel_slide.append('<Relationship Id="l" Type="slideLayout" Target="../slideLayouts/l.xml"/>')
            z.writestr("ppt/slideLayouts/l.xml",
                       f'<p:sldLayout {ns}><p:cSld><p:spTree>{layout}</p:spTree></p:cSld></p:sldLayout>')
        if rel_slide:
            z.writestr("ppt/slides/_rels/slide7.xml.rels",
                       f'<Relationships>{"".join(rel_slide)}</Relationships>')
        for percorso, contenuto in (parti or {}).items():
            z.writestr(percorso, f'<radice {ns}>{contenuto}</radice>')
    file.seek(0)
    return file


def ingombro(x, y, w, h, tag="a:xfrm"):
    return (f'<{tag}><a:off x="{x*6350}" y="{y*6350}"/>'
            f'<a:ext cx="{w*6350}" cy="{h*6350}"/></{tag}>')


class Preconsegna(unittest.TestCase):
    def test_pagina_regolare(self):
        result = check_pptx(specimen())
        self.assertEqual(result["errori"] + result["rischi"], [])
        self.assertEqual(result["slide"], 1)
        self.assertIn("visiva",result["esito"])
        self.assertNotIn("riservat",json.dumps([result["errori"],result["rischi"]]))
        self.assertNotIn("Esempio riservato",json.dumps(result))
        self.assertNotIn("Fonti riservate",json.dumps(result))

    def test_errori(self):
        result = check_pptx(specimen(pt=19,h=1200))
        self.assertEqual(len(result["errori"]),2)

    def test_inventario_caratteri_ammessi(self):
        risultato = check_pptx(specimen(carattere="+mj-lt", parti={
            "ppt/theme/theme1.xml": (
                '<a:majorFont><a:latin typeface="calibri"/><a:ea typeface=""/></a:majorFont>'
                '<a:minorFont><a:latin typeface="Cambria"/></a:minorFont>'
            ),
            "ppt/slideMasters/slideMaster1.xml": '<a:defRPr><a:latin typeface="Arial"/></a:defRPr>',
            "ppt/slideLayouts/slideLayout1.xml": '<a:defRPr><a:latin typeface="Times New Roman"/></a:defRPr>',
            "ppt/tableStyles.xml": '<a:tcTxStyle><a:latin typeface="Courier New"/></a:tcTxStyle>',
        }))
        self.assertEqual(risultato["errori"], [])
        self.assertEqual(risultato["caratteri_dichiarati"],
                         ["Arial", "Calibri", "Cambria", "Courier New", "Times New Roman"])

    def test_caratteri_fuori_elenco_in_titolo_tabella_e_tema(self):
        tabella = (
            '<p:graphicFrame><a:graphic><a:graphicData><a:tbl><a:tr><a:tc><a:txBody><a:p>'
            '<a:pPr><a:defRPr><a:latin typeface="Consolas"/></a:defRPr></a:pPr>'
            '</a:p></a:txBody></a:tc></a:tr></a:tbl></a:graphicData></a:graphic></p:graphicFrame>'
        )
        tema = "ppt/theme/theme1.xml"
        slide = "ppt/slides/slide7.xml"
        risultato = check_pptx(specimen(carattere="Arial SemiBold", forme=tabella, parti={
            tema: '<a:majorFont><a:latin typeface="Arial SemiBold"/></a:majorFont>'
                  '<a:minorFont><a:latin typeface="Aptos"/></a:minorFont>',
        }))
        self.assertEqual(risultato["caratteri_dichiarati"], ["Aptos", "Arial SemiBold", "Consolas"])
        self.assertEqual(len(risultato["errori"]), 3)
        for errore, famiglia, percorsi in zip(risultato["errori"],
                                             risultato["caratteri_dichiarati"],
                                             [(tema,), (slide, tema), (slide,)]):
            self.assertIn(famiglia, errore["messaggio"])
            for percorso in percorsi:
                self.assertIn(percorso, errore["messaggio"])

    def test_rettangolo(self):
        result = check_pptx(specimen(x=1500,y=350))
        self.assertIn("avatar",result["rischi"][0]["messaggio"])
        self.assertEqual(check_pptx(specimen(x=1500,y=360))["rischi"],[])
        self.assertEqual(check_pptx(specimen(x=1500,y=350),altezza=330)["rischi"],[])

    def test_cerchi_nei_quattro_angoli(self):
        for avatar, area, dentro, margine_x, bordo_x, margine_y, bordo_y in (
            ("cerchio-basso-sx", (30, 780, 280, 1030), (100, 850), 303, 304, 717, 716),
            ("cerchio-basso-dx", (1640, 780, 1890, 1030), (1690, 850), 1517, 1516, 717, 716),
            ("cerchio-alto-sx", (30, 50, 280, 300), (100, 100), 303, 304, 323, 324),
            ("cerchio-alto-dx", (1640, 50, 1890, 300), (1690, 100), 1517, 1516, 323, 324),
        ):
            x, y = dentro
            for px, py, entra in (
                (x, y, True), (margine_x, y, True), (bordo_x, y, False),
                (x, margine_y, True), (x, bordo_y, False), (900, y, False),
            ):
                with self.subTest(avatar=avatar, x=px, y=py):
                    result = check_pptx(specimen(x=px, y=py), avatar)
                    self.assertEqual(result["avatar_px"], area)
                    self.assertEqual(result["errori"], [])
                    self.assertEqual(any("zona avatar" in r["messaggio"] for r in result["rischi"]), entra)
            with self.subTest(avatar=avatar, scena="Benvenuto"):
                result = check_pptx(specimen(x=x, y=y, title="Benvenuto", notes=True), avatar)
                self.assertEqual(result["errori"] + result["rischi"], [])

    def test_cerchi_precedenti_e_sottotitoli(self):
        for x, sinonimo, avatar in (
            (100, "cerchio-sx", "cerchio-basso-sx"),
            (1690, "cerchio-dx", "cerchio-basso-dx"),
        ):
            with self.subTest(sinonimo=sinonimo):
                result = check_pptx(specimen(x=x, y=950), sinonimo)
                self.assertEqual(result, check_pptx(specimen(x=x, y=950), avatar))
                self.assertEqual(len(result["rischi"]), 2)
                self.assertTrue(any("sottotitoli" in r["messaggio"] for r in result["rischi"]))

    def test_fasce_laterali_e_margine(self):
        for avatar, casi in (
            ("fascia-destra", [(1500, True), (1317, True), (1316, False), (1300, False)]),
            ("fascia-sinistra", [(100, True), (503, True), (504, False), (520, False)]),
        ):
            for x, entra in casi:
                with self.subTest(avatar=avatar, x=x):
                    errori = check_pptx(specimen(x=x, notes=True), avatar)["errori"]
                    self.assertEqual(len(errori), int(entra))
                    if entra:
                        self.assertIn("fascia avatar", errori[0]["messaggio"])

    def test_copertina_e_slide_senza_parlato(self):
        for avatar, x in (("fascia-destra", 1500), ("fascia-sinistra", 100)):
            self.assertEqual(check_pptx(specimen(x=x, nome="Copertina", notes=True), avatar)["errori"], [])
            result = check_pptx(specimen(x=x, dopo_copertina=True), avatar)
            self.assertEqual(result["errori"], [])
            self.assertFalse(any("zona avatar" in r["messaggio"] for r in result["rischi"]))
            result = check_pptx(specimen(x=x, y=950, notes=True), avatar)
            self.assertTrue(any("sottotitoli" in r["messaggio"] for r in result["rischi"]))

        for avatar, x, y in (("rettangolo", 1500, 100), ("cerchio-basso-sx", 100, 850),
                             ("cerchio-alto-dx", 1690, 100)):
            for kwargs in ({"nome": "Copertina"}, {"dopo_copertina": True}):
                result = check_pptx(specimen(x=x, y=y, **kwargs), avatar)
                self.assertTrue(any("zona avatar" in r["messaggio"] for r in result["rischi"]))

    def test_fascia_con_campitura_tabella_e_logo(self):
        campitura = (f'<p:sp><p:spPr>{ingombro(1440, 0, 480, 1080)}'
                     '<a:prstGeom prst="rect"/><a:solidFill/></p:spPr></p:sp>')
        logo = f'<p:pic><p:spPr>{ingombro(1500, 100, 50, 50)}</p:spPr></p:pic>'
        tabella = (f'<p:graphicFrame>{ingombro(1300, 240, 150, 100, "p:xfrm")}'
                   '<a:graphic><a:graphicData><a:tbl/></a:graphicData></a:graphic></p:graphicFrame>')
        self.assertEqual(check_pptx(specimen(notes=True, forme=campitura), "fascia-destra")["errori"], [])
        result = check_pptx(specimen(notes=True, forme=campitura + tabella, layout=logo), "fascia-destra")
        self.assertEqual(len(result["errori"]), 2)

    def test_titolo_ereditato_nella_fascia(self):
        titolo = ('<p:sp><p:nvSpPr><p:nvPr><p:ph type="title"/></p:nvPr></p:nvSpPr>'
                  f'<p:spPr>{ingombro(450, 100, 400, 40)}</p:spPr></p:sp>')
        result = check_pptx(specimen(notes=True, layout=titolo, titolo_ereditato=True), "fascia-sinistra")
        self.assertEqual(len(result["errori"]), 1)

    def test_testo_raggruppato_nella_zona_centrale(self):
        gruppo = ('<p:grpSp><p:grpSpPr><a:xfrm><a:off x="2540000" y="0"/>'
                  '<a:ext cx="3810000" cy="2540000"/>'
                  '<a:chOff x="0" y="0"/><a:chExt cx="3810000" cy="2540000"/></a:xfrm></p:grpSpPr>'
                  f'<p:sp><p:spPr>{ingombro(200, 200, 200, 40)}</p:spPr>'
                  '<p:txBody><a:p><a:r><a:rPr sz="2000"/><a:t>Esempio</a:t></a:r></a:p></p:txBody>'
                  '</p:sp></p:grpSp>')
        result = check_pptx(specimen(notes=True, title="Benvenuto", forme=gruppo), "fascia-destra")
        self.assertEqual(len(result["errori"]), 1)
        self.assertIn("zona centrale", result["errori"][0]["messaggio"])

    def test_scene_al_centro_e_sui_bordi(self):
        for avatar in ("fascia-destra", "fascia-sinistra", "rettangolo", "cerchio-basso-sx",
                       "cerchio-basso-dx", "cerchio-alto-sx", "cerchio-alto-dx"):
            for title in ("Benvenuto", "Conclusione"):
                for x, entra in ((404, False), (405, True), (1415, True), (1416, False)):
                    with self.subTest(avatar=avatar, title=title, x=x):
                        result = check_pptx(specimen(x=x, notes=True, title=title), avatar)
                        self.assertEqual(len(result["errori"]), int(entra))
                        if entra:
                            self.assertIn("zona centrale", result["errori"][0]["messaggio"])
                        self.assertFalse(any("copertina" in r["messaggio"] or "zona avatar" in r["messaggio"]
                                             for r in result["rischi"]))

        result = check_pptx(specimen(x=600, title="Benvenuto"), "fascia-destra")
        self.assertEqual(len(result["errori"]), 1)
        self.assertTrue(any("Note assenti" in r["messaggio"] for r in result["rischi"]))

    def test_titolo_originale_uguale_a_quello_di_una_scena(self):
        slide = specimen(x=1500, notes=True, title="Conclusione", nome="Ricalco", dopo_copertina=True)
        errori = check_pptx(slide, "fascia-destra")["errori"]
        self.assertEqual(len(errori), 1)
        self.assertIn("fascia avatar", errori[0]["messaggio"])

    def test_note_e_testo_provvisorio(self):
        warnings = check_pptx(specimen(title="TODO", notes=True))["rischi"]
        self.assertEqual(len(warnings), 2)
        self.assertIn("La copertina deve avere le note vuote.", [x["messaggio"] for x in warnings])
        self.assertNotIn("Fonti riservate", json.dumps(warnings))

    def test_parametri(self):
        with self.assertRaises(ValueError):
            check_pptx(specimen(),altezza=-1)


if __name__ == "__main__":
    unittest.main()
