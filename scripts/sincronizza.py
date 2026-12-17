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
TITOLO = re.compile(r"^(#{1,5})(?=[ \t])", re.MULTILINE)


def genera_blocco():
    sezioni = [INIZIO_BLOCCO]
    for nome in RIFERIMENTI:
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
    try:
        blocco = genera_blocco()
    except (OSError, ValueError) as errore:
        print(f"Regole comuni: {errore}", file=sys.stderr)
        return 1

    skill = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    for file in skill:
        try:
            sincronizza_skill(file, blocco)
        except (OSError, ValueError) as errore:
            print(f"{file.relative_to(RADICE)}: {errore}", file=sys.stderr)
            return 1
    print(f"Blocchi sincronizzati: {len(skill)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
