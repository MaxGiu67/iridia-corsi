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
             carattere='', parti=None, forme=''):
    file = io.BytesIO()
    ns = " ".join(f'xmlns:{k}="{v}"' for k,v in NS.items())
    latin = f'<a:latin typeface="{carattere}"/>' if carattere else ''
    with ZipFile(file,"w") as z:
        z.writestr("ppt/presentation.xml",
            f'<p:presentation {ns}><p:sldIdLst><p:sldId r:id="r1"/></p:sldIdLst>'
            f'<p:sldSz cx="{1920*6350}" cy="{h*6350}"/></p:presentation>')
        z.writestr("ppt/_rels/presentation.xml.rels",
            '<Relationships><Relationship Id="r1" Type="slide" Target="slides/slide7.xml"/></Relationships>')
        z.writestr("ppt/slides/slide7.xml",
            f'<p:sld {ns}><p:cSld><p:spTree><p:sp><p:nvSpPr><p:nvPr>'
            f'<p:ph type="title"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm>'
            f'<a:off x="{x*6350}" y="{y*6350}"/><a:ext cx="635000" cy="254000"/>'
            f'</a:xfrm></p:spPr><p:txBody><a:p><a:r><a:rPr sz="{pt*100}">{latin}</a:rPr>'
            f'<a:t>{title}</a:t></a:r></a:p></p:txBody></p:sp>{forme}</p:spTree></p:cSld></p:sld>')
        if notes:
            z.writestr("ppt/slides/_rels/slide7.xml.rels",
                '<Relationships><Relationship Id="n" Type="notesSlide" Target="../notesSlides/n.xml"/></Relationships>')
            z.writestr("ppt/notesSlides/n.xml",f'<p:notes {ns}><p:sp><a:t>Fonti riservate</a:t></p:sp></p:notes>')
        for percorso, contenuto in (parti or {}).items():
            z.writestr(percorso, f'<radice {ns}>{contenuto}</radice>')
    file.seek(0)
    return file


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

    def test_cerchi_e_sottotitoli(self):
        for x,avatar in [(100,"cerchio-sx"),(1690,"cerchio-dx")]:
            result=check_pptx(specimen(x=x,y=950),avatar)
            self.assertEqual(len(result["rischi"]),2)
            self.assertEqual(check_pptx(specimen(x=x,y=910),avatar)["errori"],[])
            self.assertEqual(check_pptx(specimen(x=x,y=910))["rischi"],[])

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
