#!/usr/bin/env python3
"""Precontrollo del PowerPoint in sola lettura. Non sostituisce la revisione visiva."""

import argparse
import json
import math
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from zipfile import BadZipFile, ZipFile

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
CARATTERI_PRESENTA = {
    nome.casefold(): nome
    for nome in ("Calibri", "Cambria", "Arial", "Times New Roman", "Courier New")
}
RIFERIMENTI_TEMA = {"+mj-lt", "+mj-ea", "+mj-cs", "+mn-lt", "+mn-ea", "+mn-cs"}
FASCE_AVATAR = {
    "fascia-destra": (1440, 0, 1920, 1080),
    "fascia-sinistra": (0, 0, 480, 1080),
}
FASCE_CON_MARGINE = {
    "fascia-destra": (1416, 0, 1920, 1080),
    "fascia-sinistra": (0, 0, 504, 1080),
}
CERCHI_AVATAR = {
    "cerchio-basso-sx": (30, 780, 280, 1030),
    "cerchio-basso-dx": (1640, 780, 1890, 1030),
    "cerchio-alto-sx": (30, 50, 280, 300),
    "cerchio-alto-dx": (1640, 50, 1890, 300),
}
SINONIMI_AVATAR = {
    "cerchio-sx": "cerchio-basso-sx",
    "cerchio-dx": "cerchio-basso-dx",
}
SCENE_AVATAR = {"benvenuto", "conclusione"}
COLONNA_SCENE = (48, 480)
# PowerPoint salva misure intere: un oggetto sul bordo può risultare fuori di una frazione di pixel.
TOLLERANZA_PX = 0.5
TIPI_OGGETTO = {"sp", "pic", "grpSp", "graphicFrame", "cxnSp"}
MANUALE = [
    "Aprire e ispezionare ogni pagina a dimensione reale e in miniatura con le riserve video.",
    "Verificare contrasto, testo tagliato, sovrapposizioni, icone, lettura e testi alternativi.",
    "Verificare il margine del testo nelle forme non rettangolari e che nessuna freccia lo copra.",
    "Controllare la resa dei caratteri ereditati, dei titoli e degli stili del tema.",
    "Confrontare con scaletta e copione. Verificare che le note contengano solo il parlato corrispondente.",
]


def xml(z, path):
    if z.getinfo(path).file_size > 32 * 1024 * 1024:
        raise ValueError("Parte XML troppo grande per il controllo.")
    root = ET.fromstring(z.read(path))
    # Anche gli elementi della variante OOXML Strict sono leggibili per questi controlli.
    for el in root.iter():
        el.tag = el.tag.replace("http://purl.oclc.org/ooxml/presentationml/main", NS["p"])
        el.tag = el.tag.replace("http://purl.oclc.org/ooxml/drawingml/main", NS["a"])
    return root


def inventario_caratteri(z):
    nomi = {}
    parti = defaultdict(set)
    for percorso in sorted(z.namelist()):
        if not percorso.startswith("ppt/") or not percorso.endswith(".xml"):
            continue
        for elemento in xml(z, percorso).iter():
            nome = elemento.get("typeface", "").strip()
            if not nome or nome in RIFERIMENTI_TEMA:
                continue
            chiave = nome.casefold()
            nomi.setdefault(chiave, CARATTERI_PRESENTA.get(chiave, nome))
            parti[chiave].add(percorso)
    return nomi, parti


def relazioni(z, part):
    directory, name = posixpath.split(part)
    rels = posixpath.join(directory, "_rels", name + ".rels")
    if rels not in z.NameToInfo:
        return {}
    return {
        r.attrib["Id"]: (
            r.attrib["Type"].rsplit("/", 1)[-1],
            posixpath.normpath(posixpath.join(directory, r.attrib["Target"])).lstrip("/"),
        )
        for r in xml(z, rels) if r.get("TargetMode") != "External"
    }


def testo(node):
    return " ".join((t.text or "").strip() for t in node.findall(".//a:t", NS)).strip()


def conta_parole(node):
    parole = 0
    for paragrafo in node.findall(".//a:p", NS):
        # Un cambio di stile può dividere la stessa parola fra più segmenti.
        contenuto = "".join(
            " " if elemento.tag == f"{{{NS['a']}}}br" else elemento.findtext("a:t", "", NS)
            for elemento in paragrafo
        )
        parole += sum(any(carattere.isalnum() for carattere in parola)
                      for parola in contenuto.split())
    return parole


def segnaposto(node):
    ph = node.find("./*/p:nvPr/p:ph", NS)
    return ph.get("type", "obj") if ph is not None else ""


def trasformazione(node):
    matrix = node.find("./p:spPr/a:xfrm", NS)
    if matrix is None:
        matrix = node.find("./p:xfrm", NS)
    return matrix


def rettangolo(node, width, height):
    matrix = trasformazione(node)
    if matrix is None or int(matrix.get("rot", 0)) % 21600000:
        return None
    off, ext = matrix.find("a:off", NS), matrix.find("a:ext", NS)
    if off is None or ext is None:
        return None
    x, y = int(off.attrib["x"]), int(off.attrib["y"])
    w, h = int(ext.attrib["cx"]), int(ext.attrib["cy"])
    return x * 1920 / width, y * 1080 / height, (x + w) * 1920 / width, (y + h) * 1080 / height


def parte_collegata(z, legami, tipo):
    part = next((part for tp, part in legami.values() if tp == tipo), None)
    if part is None:
        return None, {}
    return xml(z, part), relazioni(z, part)


def geometria_ereditata(node, layout, master):
    ph = node.find("./*/p:nvPr/p:ph", NS)
    if ph is None:
        return None
    indice = ph.get("idx", "0")
    tipo = ph.get("type", "obj")
    for origine, attributo, predefinito in ((layout, "idx", "0"), (master, "type", "obj")):
        if origine is None:
            continue
        valore = indice if attributo == "idx" else {"ctrTitle": "title"}.get(tipo, tipo)
        for forma in origine.findall("./p:cSld/p:spTree/p:sp", NS):
            ph_origine = forma.find("./*/p:nvPr/p:ph", NS)
            if ph_origine is None:
                continue
            if ph_origine.get(attributo, predefinito) == valore:
                matrix = trasformazione(forma)
                if matrix is not None:
                    return matrix
                tipo = ph_origine.get("type", tipo)
                break
    return None


def punti_oggetti(node, layout, master):
    """Restituisce gli angoli di ogni oggetto, in coordinate della slide."""
    gruppo = node.tag == f"{{{NS['p']}}}grpSp"
    matrix = node.find("./p:grpSpPr/a:xfrm", NS) if gruppo else trasformazione(node)
    if matrix is None:
        matrix = geometria_ereditata(node, layout, master)
    if matrix is None:
        return
    off, ext = matrix.find("a:off", NS), matrix.find("a:ext", NS)
    if off is None or ext is None:
        return
    x, y = int(off.attrib["x"]), int(off.attrib["y"])
    w, h = int(ext.attrib["cx"]), int(ext.attrib["cy"])
    cx, cy = x + w / 2, y + h / 2
    angolo = math.radians(int(matrix.get("rot", 0)) / 60000)
    coseno, seno = math.cos(angolo), math.sin(angolo)
    segno_x = -1 if matrix.get("flipH") in {"1", "true"} else 1
    segno_y = -1 if matrix.get("flipV") in {"1", "true"} else 1

    def ruota(px, py):
        dx, dy = (px - cx) * segno_x, (py - cy) * segno_y
        return cx + coseno * dx - seno * dy, cy + seno * dx + coseno * dy

    if not gruppo:
        yield node, [ruota(px, py) for px in (x, x + w) for py in (y, y + h)]
        return

    origine, scala = matrix.find("a:chOff", NS), matrix.find("a:chExt", NS)
    if origine is None or scala is None:
        return
    ox, oy = int(origine.attrib["x"]), int(origine.attrib["y"])
    lx, ly = int(scala.attrib["cx"]), int(scala.attrib["cy"])
    if lx <= 0 or ly <= 0:
        return
    for figlio in node:
        if figlio.tag.rsplit("}", 1)[-1] in TIPI_OGGETTO:
            for forma, punti in punti_oggetti(figlio, None, None):
                yield forma, [ruota(x + (px - ox) * w / lx, y + (py - oy) * h / ly)
                              for px, py in punti]


def campitura(node):
    if node.tag != f"{{{NS['p']}}}sp" or testo(node) or segnaposto(node):
        return False
    forma = node.find("./p:spPr/a:prstGeom", NS)
    return (forma is not None and forma.get("prst") == "rect"
            and any(node.find(f"./p:spPr/a:{riempimento}", NS) is not None
                    for riempimento in ("solidFill", "gradFill", "pattFill")))


def invade_zona(punti, zona, w, h):
    xs, ys = zip(*punti)
    x1, y1, x2, y2 = zona
    # La tolleranza vale anche per gli arrotondamenti delle rotazioni.
    return (max(xs) * 1920 / w > x1 + TOLLERANZA_PX and min(xs) * 1920 / w < x2 - TOLLERANZA_PX
            and max(ys) * 1080 / h > y1 + TOLLERANZA_PX and min(ys) * 1080 / h < y2 - TOLLERANZA_PX)


def ingombro_non_consentito(node, layout, master, zona, scena, w, h):
    for forma, punti in punti_oggetti(node, layout, master):
        if scena:
            if testo(forma) and any(
                not COLONNA_SCENE[0] - TOLLERANZA_PX <= x * 1920 / w <= COLONNA_SCENE[1] + TOLLERANZA_PX
                for x, _ in punti
            ):
                return True
        elif not campitura(forma) and invade_zona(punti, zona, w, h):
            return True
    return False


def check_pptx(filename, avatar="rettangolo", altezza=360):
    """Controlla i cerchi sul rettangolo circoscritto con 24 px di margine."""
    avatar = SINONIMI_AVATAR.get(avatar, avatar)
    zones = {
        "rettangolo": (1440, 0, 1920, altezza),
        **CERCHI_AVATAR,
        **FASCE_AVATAR,
    }
    if avatar not in zones or not 1 <= altezza <= 1080:
        raise ValueError("Parametri avatar non validi.")
    report = {"errori": [], "rischi": [], "da_verificare": MANUALE,
              "avatar_px": zones[avatar], "sottotitoli_px": (0, 960, 1920, 1080)}
    zona_avatar = zones[avatar]
    if avatar in CERCHI_AVATAR:
        x1, y1, x2, y2 = zona_avatar
        zona_avatar = (x1 - 24, y1 - 24, x2 + 24, y2 + 24)
    zone_di_rischio = {"avatar": zona_avatar, "sottotitoli": report["sottotitoli_px"]}

    def issue(kind, msg, num=0, obj=None):
        data = {"messaggio": msg}
        if num:
            data["slide"] = num
        if obj:
            data["oggetto"] = obj
        report[kind].append(data)

    with ZipFile(filename) as z:
        path = "ppt/presentation.xml"
        pres = xml(z, path)
        sz = pres.find("./p:sldSz", NS)
        if sz is None:
            raise ValueError("Misure della presentazione assenti.")
        w, h = int(sz.attrib["cx"]), int(sz.attrib["cy"])
        if w <= 0 or h <= 0:
            raise ValueError("Misure della presentazione non valide.")
        if abs(w / h - 16 / 9) > 0.001:
            issue("errori", "Formato diverso da 16:9.")
        if abs(w / 914400 - 13.33333) > 0.01 or abs(h / 914400 - 7.5) > 0.01:
            issue("rischi", "Dimensioni diverse dal formato video 13,333 × 7,5 pollici.")
        links = relazioni(z, path)
        refs = pres.findall("./p:sldIdLst/p:sldId", NS)
        report["slide"] = len(refs)
        if not refs:
            issue("errori", "Nessuna diapositiva attiva.")
        titles, sizes, fonts = set(), set(), set()
        dimensioni_con_limite = set()
        for n, ref in enumerate(refs, 1):
            rid = next((v for k, v in ref.attrib.items() if k.endswith("}id")), None)
            kind, target = links[rid]
            if kind != "slide":
                raise ValueError("Riferimento a una slide non valido.")
            page = xml(z, target)
            tree = page.find("p:cSld/p:spTree", NS)
            if tree is None:
                issue("errori", "Struttura della slide mancante.", n)
                continue
            legami_slide = relazioni(z, target)
            notes = [part for tp, part in legami_slide.values() if tp == "notesSlide"]
            ha_note = any(testo(sp) for part in notes for sp in xml(z, part).findall(".//p:sp", NS)
                          if segnaposto(sp) in ("body", "", "obj"))
            nome = page.find("p:cSld", NS).get("name", "").strip().casefold()
            titolo_scena = next((
                node for node in tree
                if nome != "ricalco" and segnaposto(node) in ("title", "ctrTitle")
                and "".join(t.text or "" for t in node.findall(".//a:t", NS)).strip().casefold()
                in SCENE_AVATAR
            ), None)
            scena = titolo_scena is not None
            zona_fascia = FASCE_CON_MARGINE.get(avatar)
            layout = master = None
            if scena or (ha_note and (zona_fascia or n == 1)):
                layout, legami_layout = parte_collegata(z, legami_slide, "slideLayout")
                if zona_fascia or scena:
                    master, _ = parte_collegata(z, legami_layout, "slideMaster")
            copertina = n == 1 and not scena and (
                nome == "copertina"
                or (layout is not None and layout.get("type") == "title")
                or any(segnaposto(node) == "ctrTitle" for node in tree)
            )
            avatar_in_slide = ha_note and not copertina and not scena
            if copertina and ha_note:
                issue("rischi", "La copertina deve avere le note vuote.", n)
            elif scena and not ha_note:
                issue("rischi", "Note assenti o vuote nella scena con avatar a tutto schermo.", n)
            elif n > 1 and not ha_note:
                issue("rischi", "Note assenti o vuote. Verificare nel copione se la slide è senza parlato.", n)
            parole_messaggio = 0
            if scena or (zona_fascia and avatar_in_slide):
                msg = ("Testo della scena fuori dalla colonna x=48–480 px." if scena
                       else "Contenuto nella fascia avatar o nel margine di 24 px.")
                for obj, node in enumerate(tree, 1):
                    if node.tag.rsplit("}", 1)[-1] not in TIPI_OGGETTO:
                        continue
                    if ingombro_non_consentito(node, layout, master, zona_fascia, scena, w, h):
                        issue("errori", msg, n, obj)
                if page.get("showMasterSp") not in {"0", "false"}:
                    origini = [layout]
                    if layout is None or layout.get("showMasterSp") not in {"0", "false"}:
                        origini.append(master)
                    for origine in origini:
                        if origine is None:
                            continue
                        for node in origine.findall("./p:cSld/p:spTree/*", NS):
                            if node.tag.rsplit("}", 1)[-1] not in TIPI_OGGETTO or segnaposto(node):
                                continue
                            if ingombro_non_consentito(node, None, None, zona_fascia, scena, w, h):
                                issue("errori", msg + " Controllare il modello.", n)
                            if scena:
                                parole_messaggio += conta_parole(node)
            title = ""
            if page.get("show") in ("0", "false"):
                issue("rischi", "Slide nascosta. Verificare la numerazione.", n)
            inherited = 0
            for obj, node in enumerate(tree, 1):
                tag = node.tag.rsplit("}", 1)[-1]
                if tag not in TIPI_OGGETTO:
                    continue
                text = testo(node)
                ph = segnaposto(node)
                if ph in ("title", "ctrTitle"):
                    if title:
                        issue("rischi", "Più segnaposto di titolo.", n, obj)
                    title = text.casefold() or title
                elif scena:
                    parole_messaggio += conta_parole(node)
                if not text and ph in ("title","ctrTitle","body","subTitle"):
                    issue("rischi", "Segnaposto di testo vuoto.", n, obj)
                if re.search(r"lorem ipsum|coming soon|layout sconosciuto|clicca per inserire|"
                             r"click to (add|edit)|\{\{[^}]+\}\}|\bTODO\b", text, re.I):
                    issue("rischi", "Possibile testo provvisorio o segnaposto.", n, obj)
                small = set()
                for run in node.findall(".//a:r", NS) + node.findall(".//a:fld", NS):
                    if not testo(run):
                        continue
                    size = run.find("a:rPr", NS)
                    if size is None or not size.get("sz"):
                        inherited += 1
                    else:
                        value = int(size.get("sz")) / 100
                        sizes.add(value)
                        if node is not titolo_scena or value != 40:
                            dimensioni_con_limite.add(value)
                        if value < 20:
                            small.add(value)
                    latin = run.find("a:rPr/a:latin", NS)
                    font = latin.get("typeface", "").strip() if latin is not None else ""
                    if font and font not in RIFERIMENTI_TEMA:
                        fonts.add(font.casefold())
                if small:
                    issue("errori", f"Testo esplicito da {min(small):g} pt, minimo 20 pt.", n, obj)
                box = rettangolo(node, w, h)
                if box is None:
                    if text or tag != "sp":
                        issue("rischi", "Geometria ereditata, raggruppata o ruotata da verificare.", n, obj)
                    continue
                x, y, x2, y2 = box
                if min(x,y) < -0.5 or x2 > 1920.5 or y2 > 1080.5:
                    issue("rischi", "Ingombro oltre i bordi.", n, obj)
                if not text and tag == "sp" and x <= 0 and y <= 0 and x2 >= 1919 and y2 >= 1079:
                    continue
                for zona, (a, b, c, d) in zone_di_rischio.items():
                    if zona == "avatar" and (zona_fascia or not avatar_in_slide):
                        continue
                    if min(x2,c) > max(x,a) + 0.1 and min(y2,d) > max(y,b) + 0.1:
                        issue("rischi", "Ingombro nella zona " + zona + ". Controllare se è decorativo.", n, obj)
            if scena and parole_messaggio > 12:
                issue("rischi", f"Messaggio della scena di {parole_messaggio} parole, massimo 12.", n)
            if inherited:
                issue("rischi", f"Dimensione da verificare per {inherited} segmenti con stile ereditato.", n)
            if not title:
                issue("rischi", "Nessun titolo nativo esplicito rilevato.", n)
            elif title in titles:
                issue("rischi", "Titolo già utilizzato.", n)
            titles.add(title)
        report.update(dimensioni_esplicite_pt=sorted(sizes), famiglie_esplicite=len(fonts))
        if len(dimensioni_con_limite) > 4:
            issue("errori", "Più di quattro dimensioni esplicite.")
        if len(fonts) > 2:
            issue("rischi", "Oltre due famiglie esplicite nelle slide.")
        nomi, parti = inventario_caratteri(z)
        report["caratteri_dichiarati"] = [nomi[chiave] for chiave in sorted(nomi)]
        for chiave in sorted(nomi.keys() - CARATTERI_PRESENTA.keys()):
            percorsi = ", ".join(sorted(parti[chiave]))
            issue("errori", f"Carattere fuori elenco Presenta «{nomi[chiave]}» in {percorsi}.")
    report["esito"] = "errori bloccanti" if report["errori"] else "revisione visiva necessaria"
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx")
    parser.add_argument("--avatar", choices=[*FASCE_AVATAR, "rettangolo", *CERCHI_AVATAR, *SINONIMI_AVATAR],
                        default="rettangolo")
    parser.add_argument("--altezza", type=int, default=360, help="Altezza del rettangolo in px a 1920×1080")
    args = parser.parse_args()
    try:
        report = check_pptx(args.pptx, args.avatar, args.altezza)
    except (OSError, KeyError, ValueError, RuntimeError, BadZipFile, ET.ParseError, TypeError) as err:
        report = {"esito":"non concluso", "errori":[{"messaggio": "File non analizzabile o parametri errati.",
                  "tipo": type(err).__name__}], "rischi": [], "da_verificare": MANUALE}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report["errori"]))


if __name__ == "__main__":
    sys.exit(main())
