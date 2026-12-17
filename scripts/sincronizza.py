#!/usr/bin/env python3
"""Copia in ogni skill i riferimenti Markdown che cita."""

import sys
from shutil import copyfile

from verifica import PLUGIN, fonte_riferimento, leggi_frontmatter, nome_relativo, percorsi_citati


def sincronizza_skill(file):
    campi, corpo = leggi_frontmatter(file.read_text(encoding="utf-8").splitlines())
    riferimenti = set(percorsi_citati([campi.get("description", ""), *corpo]))
    copiate = 0
    for percorso in sorted(riferimenti):
        if ".." in percorso.parts:
            raise ValueError(f"percorso con «../» vietato «{percorso}»")
        fonte = fonte_riferimento(percorso)
        if fonte is None:
            continue
        copia = file.parent / percorso
        if copia.is_symlink() or not copia.resolve().is_relative_to(file.parent):
            raise ValueError(f"destinazione non valida «{nome_relativo(copia)}»")
        copia.parent.mkdir(parents=True, exist_ok=True)
        copyfile(fonte, copia)
        copiate += 1
    return copiate


def main():
    totale = 0
    for file in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
        try:
            totale += sincronizza_skill(file)
        except (OSError, ValueError) as errore:
            print(f"{nome_relativo(file)}: {errore}", file=sys.stderr)
            return 1
    print(f"Copie sincronizzate: {totale}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
