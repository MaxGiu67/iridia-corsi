#!/usr/bin/env python3
"""Rigenera il blocco delle regole comuni in ogni skill."""

import re
import sys
from pathlib import Path


RADICE = Path(__file__).resolve().parents[1]
PLUGIN = RADICE / "plugins" / "preparazione-corsi"
INIZIO_BLOCCO = "<!-- inizio regole comuni: generato da scripts/sincronizza.py -->"
FINE_BLOCCO = "<!-- fine regole comuni -->"
RIFERIMENTI = ("stato-corso.md", "cartella-corso.md", "regole-di-scrittura.md")
SKILL_CON_WEBINAR = {"regia-corso", "fonti-da-webinar", "programma", "scalette", "redazione"}
SKILL_CON_SLIDE = {"regia-corso", "scalette", "redazione"}
TITOLO = re.compile(r"^(#{1,5})(?=[ \t])", re.MULTILINE)


def genera_blocco(nome_skill):
    riferimenti = RIFERIMENTI
    if nome_skill in SKILL_CON_WEBINAR:
        riferimenti += ("ricalco-del-webinar.md",)
    if nome_skill in SKILL_CON_SLIDE:
        riferimenti += ("slide-e-infografiche.md",)
    sezioni = [INIZIO_BLOCCO]
    for nome in riferimenti:
        fonte = PLUGIN / "riferimenti" / nome
        testo = fonte.read_text(encoding="utf-8").rstrip("\n")
        sezioni.append(TITOLO.sub(r"#\1", testo))
    sezioni.append(FINE_BLOCCO)
    return "\n\n".join(sezioni).splitlines()


def sincronizza_skill(file, blocco):
    if file.is_symlink() or not file.resolve().is_relative_to(PLUGIN / "skills"):
        raise ValueError("destinazione non valida")

    testo = file.read_text(encoding="utf-8")
    righe = testo.splitlines()
    if INIZIO_BLOCCO in righe or FINE_BLOCCO in righe:
        if righe.count(INIZIO_BLOCCO) != 1 or righe.count(FINE_BLOCCO) != 1 or righe[-1] != FINE_BLOCCO:
            raise ValueError("marcatori delle regole comuni non validi o blocco fuori coda")
        righe = righe[:righe.index(INIZIO_BLOCCO)]

    corpo = "\n".join(righe).rstrip("\n")
    aggiornato = corpo + "\n\n" + "\n".join(blocco) + "\n"
    if aggiornato != testo:
        file.write_text(aggiornato, encoding="utf-8")


def main():
    skill = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    try:
        blocchi = {file: genera_blocco(file.parent.name) for file in skill}
    except (OSError, ValueError) as errore:
        print(f"Regole comuni: {errore}", file=sys.stderr)
        return 1

    for file, blocco in blocchi.items():
        try:
            sincronizza_skill(file, blocco)
        except (OSError, ValueError) as errore:
            print(f"{file.relative_to(RADICE)}: {errore}", file=sys.stderr)
            return 1
    print(f"Blocchi sincronizzati: {len(skill)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
