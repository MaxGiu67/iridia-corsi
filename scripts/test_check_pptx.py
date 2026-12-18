"""Verifica in memoria con parti OOXML minime e dati sintetici."""
import io
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent / "grafica"))
from check_pptx import check_pptx, NS


def specimen(x=100, y=100, pt=20, notes=False, title="Esempio riservato", h=1080):
    file = io.BytesIO()
    ns = " ".join(f'xmlns:{k}="{v}"' for k,v in NS.items())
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
            f'</a:xfrm></p:spPr><p:txBody><a:p><a:r><a:rPr sz="{pt*100}"/>'
            f'<a:t>{title}</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>')
        if notes:
            z.writestr("ppt/slides/_rels/slide7.xml.rels",
                '<Relationships><Relationship Id="n" Type="notesSlide" Target="../notesSlides/n.xml"/></Relationships>')
            z.writestr("ppt/notesSlides/n.xml",f'<p:notes {ns}><p:sp><a:t>Fonti riservate</a:t></p:sp></p:notes>')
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
