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
             layout='', titolo_ereditato=False, tipo_layout="obj"):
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
                       f'<p:sldLayout {ns} type="{tipo_layout}"><p:cSld><p:spTree>{layout}</p:spTree>'
                       '</p:cSld></p:sldLayout>')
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


def casella(segmenti, x=48, y=200, larghezza=432):
    return (f'<p:sp><p:spPr>{ingombro(x, y, larghezza, 40)}</p:spPr>'
            f'<p:txBody><a:p>{segmenti}</a:p></p:txBody></p:sp>')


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
            tema: '<a:majorFont><a:latin typeface="Arial SemiBold"/>'
                  '<a:font script="Jpan" typeface="Yu Gothic"/></a:majorFont>'
                  '<a:minorFont><a:latin typeface="Aptos"/></a:minorFont>',
        }))
        self.assertEqual(risultato["caratteri_dichiarati"], ["Aptos", "Arial SemiBold", "Consolas", "Yu Gothic"])
        self.assertEqual(len(risultato["errori"]), 4)
        for errore, famiglia, percorsi in zip(risultato["errori"],
                                             risultato["caratteri_dichiarati"],
                                             [(tema,), (slide, tema), (slide,), (tema,)]):
            self.assertIn(famiglia, errore["messaggio"])
            for percorso in percorsi:
                self.assertIn(percorso, errore["messaggio"])

    def test_rettangolo(self):
        result = check_pptx(specimen(x=1500, y=350, notes=True))
        self.assertIn("avatar",result["rischi"][0]["messaggio"])
        self.assertEqual(check_pptx(specimen(x=1500, y=360, notes=True))["rischi"], [])
        self.assertEqual(check_pptx(specimen(x=1500, y=350, notes=True), altezza=330)["rischi"], [])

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
                    result = check_pptx(specimen(x=px, y=py, notes=True), avatar)
                    self.assertEqual(result["avatar_px"], area)
                    self.assertEqual(result["errori"], [])
                    self.assertEqual(any("zona avatar" in r["messaggio"] for r in result["rischi"]), entra)
            with self.subTest(avatar=avatar, scena="Benvenuto"):
                result = check_pptx(specimen(x=100, y=y, title="Benvenuto", notes=True), avatar)
                self.assertEqual(result["errori"] + result["rischi"], [])

    def test_cerchi_precedenti_e_sottotitoli(self):
        for x, sinonimo, avatar in (
            (100, "cerchio-sx", "cerchio-basso-sx"),
            (1690, "cerchio-dx", "cerchio-basso-dx"),
        ):
            with self.subTest(sinonimo=sinonimo):
                result = check_pptx(specimen(x=x, y=950, notes=True), sinonimo)
                self.assertEqual(result, check_pptx(specimen(x=x, y=950, notes=True), avatar))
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
        for avatar, x, y in (
            ("fascia-destra", 1500, 100), ("fascia-sinistra", 100, 100), ("rettangolo", 1500, 100),
            ("cerchio-basso-sx", 100, 850), ("cerchio-basso-dx", 1690, 850),
            ("cerchio-alto-sx", 100, 100), ("cerchio-alto-dx", 1690, 100),
        ):
            for kwargs in ({}, {"nome": "Copertina", "notes": True}, {"dopo_copertina": True},
                           {"layout": "<p:sp/>", "tipo_layout": "title", "notes": True}):
                with self.subTest(avatar=avatar, kwargs=kwargs):
                    result = check_pptx(specimen(x=x, y=y, **kwargs), avatar)
                    self.assertEqual(result["errori"], [])
                    self.assertFalse(any("zona avatar" in r["messaggio"] for r in result["rischi"]))
        result = check_pptx(specimen(x=1500, y=950, dopo_copertina=True), "fascia-destra")
        self.assertTrue(any("sottotitoli" in r["messaggio"] for r in result["rischi"]))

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

    def test_testo_raggruppato_fuori_dalla_colonna(self):
        gruppo = ('<p:grpSp><p:grpSpPr><a:xfrm><a:off x="2540000" y="0"/>'
                  '<a:ext cx="3810000" cy="2540000"/>'
                  '<a:chOff x="0" y="0"/><a:chExt cx="3810000" cy="2540000"/></a:xfrm></p:grpSpPr>'
                  f'<p:sp><p:spPr>{ingombro(200, 200, 200, 40)}</p:spPr>'
                  '<p:txBody><a:p><a:r><a:rPr sz="2000"/><a:t>Esempio</a:t></a:r></a:p></p:txBody>'
                  '</p:sp></p:grpSp>')
        result = check_pptx(specimen(notes=True, title="Benvenuto", forme=gruppo), "fascia-destra")
        self.assertEqual(len(result["errori"]), 1)
        self.assertIn("x=48–480 px", result["errori"][0]["messaggio"])

    def test_titolo_delle_scene_dentro_e_fuori_dalla_colonna(self):
        for avatar in ("fascia-destra", "fascia-sinistra", "rettangolo", "cerchio-basso-sx",
                       "cerchio-basso-dx", "cerchio-alto-sx", "cerchio-alto-dx"):
            for title in ("Benvenuto", "Conclusione"):
                for x, fuori in ((47, True), (48, False), (380, False), (381, True), (1500, True)):
                    with self.subTest(avatar=avatar, title=title, x=x):
                        result = check_pptx(specimen(x=x, notes=True, title=title), avatar)
                        self.assertEqual(len(result["errori"]), int(fuori))
                        if fuori:
                            self.assertIn("x=48–480 px", result["errori"][0]["messaggio"])
                        self.assertFalse(any("copertina" in r["messaggio"] or "zona avatar" in r["messaggio"]
                                             for r in result["rischi"]))

        result = check_pptx(specimen(x=600, title="Benvenuto"), "fascia-destra")
        self.assertEqual(len(result["errori"]), 1)
        self.assertTrue(any("Note assenti" in r["messaggio"] for r in result["rischi"]))

    def test_messaggio_della_scena_fuori_dalla_colonna(self):
        forma = casella('<a:r><a:rPr sz="2000"/><a:t>Esempio</a:t></a:r>', x=49)
        for origine in ("forme", "layout"):
            with self.subTest(origine=origine):
                result = check_pptx(specimen(title="Benvenuto", pt=40, notes=True, **{origine: forma}))
                self.assertEqual(len(result["errori"]), 1)
                self.assertIn("x=48–480 px", result["errori"][0]["messaggio"])

    def test_messaggio_della_scena_conta_le_parole_senza_il_titolo(self):
        segmenti = ('<a:r><a:rPr sz="2000"/><a:t>Ricon</a:t></a:r>'
                    '<a:r><a:rPr sz="2000"/><a:t>osci il criterio</a:t></a:r><a:br/>'
                    '<a:r><a:rPr sz="2000"/><a:t>e applicalo al tuo caso con un esempio</a:t></a:r>')
        for testo, parole in (("nuovo", 12), ("nuovo concreto", 13)):
            with self.subTest(parole=parole):
                forme = casella(segmenti) + casella(f'<a:r><a:rPr sz="2000"/><a:t>{testo}</a:t></a:r>', y=260)
                result = check_pptx(specimen(title="Conclusione", pt=40, notes=True, forme=forme))
                self.assertEqual(result["errori"], [])
                rischi = [r["messaggio"] for r in result["rischi"]]
                self.assertEqual(rischi, [] if parole == 12 else
                                 ["Messaggio della scena di 13 parole, massimo 12."])

    def test_solo_i_40_pt_del_titolo_della_scena_sono_esenti(self):
        def messaggio(dimensioni):
            return casella("".join(f'<a:r><a:rPr sz="{pt*100}"/><a:t> Testo</a:t></a:r>' for pt in dimensioni))

        for titolo, pt, dimensioni, oltre_limite in (
            ("Conclusione", 40, (20, 26, 46, 72), False),
            ("Conclusione", 40, (20, 26, 40, 46, 72), True),
            ("Conclusione", 44, (20, 26, 46, 72), True),
            ("Lezione", 40, (20, 26, 46, 72), True),
        ):
            with self.subTest(titolo=titolo, pt=pt, dimensioni=dimensioni):
                result = check_pptx(specimen(title=titolo, pt=pt, notes=True, forme=messaggio(dimensioni)))
                self.assertEqual(result["dimensioni_esplicite_pt"], sorted({pt, *dimensioni}))
                self.assertEqual([e["messaggio"] for e in result["errori"]],
                                 ["Più di quattro dimensioni esplicite."] if oltre_limite else [])

    def test_titolo_originale_uguale_a_quello_di_una_scena(self):
        slide = specimen(x=1500, notes=True, title="Conclusione", nome="Ricalco", dopo_copertina=True)
        errori = check_pptx(slide, "fascia-destra")["errori"]
        self.assertEqual(len(errori), 1)
        self.assertIn("fascia avatar", errori[0]["messaggio"])

    def test_note_e_testo_provvisorio(self):
        warnings = check_pptx(specimen(title="TODO", nome="Copertina", notes=True))["rischi"]
        self.assertEqual(len(warnings), 2)
        self.assertIn("La copertina deve avere le note vuote.", [x["messaggio"] for x in warnings])
        self.assertNotIn("Fonti riservate", json.dumps(warnings))

    def test_parametri(self):
        with self.assertRaises(ValueError):
            check_pptx(specimen(),altezza=-1)


class TolleranzaArrotondamenti(unittest.TestCase):
    def test_mezzo_pixel_sui_bordi(self):
        from check_pptx import invade_zona
        zona = (1416, 0, 1920, 1080)
        for bordo, atteso in ((1416, False), (1416.4, False), (1417, True)):
            punti = [(100, 100), (bordo, 100), (100, 200), (bordo, 200)]
            self.assertIs(invade_zona(punti, zona, 1920, 1080), atteso)


if __name__ == "__main__":
    unittest.main()
