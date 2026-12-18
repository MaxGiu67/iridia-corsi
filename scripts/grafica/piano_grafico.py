"""Converte il contenuto verificato in un piano di impaginazione senza testo di lezione."""
import argparse
import json
from pathlib import Path
import sys
import validate_deck as contract

CATALOG = (Path(__file__).resolve().parents[2] /
           "plugins/preparazione-corsi/skills/redazione/references/profili.json")
LAYOUT = {
    "copertina": "APERTURA", "sezione": "APERTURA", "obiettivi": "CONCETTO",
    "concetto": "CONCETTO", "elenco": "CONCETTO", "procedura": "PASSI",
    "confronto": "CONFRONTO", "confronto_neutro": "CONFRONTO", "dato": "DATI",
    "grafico": "DATI", "tabella": "DATI", "schema": "RELAZIONI", "caso": "CASO",
    "scala": "SCALA", "verifica": "PROVA", "riscontro": "RISCONTRO",
    "riepilogo": "SINTESI", "chiusura": "SINTESI",
}


def plan(deck, outline, archetype):
    if outline is None:
        raise ValueError("È richiesta la trascrizione indipendente della scaletta.")
    errors, warnings = contract.validate(deck, outline)
    if errors:
        raise ValueError("\n".join(errors))
    catalog = contract.load(CATALOG)
    if deck["meta"]["archetype"] != archetype or archetype not in catalog["profiles"]:
        raise ValueError("Archetipo assente o diverso da quello registrato.")
    pages = []
    for i, slide in enumerate(deck["slides"], 1):
        kind = slide["slide_type"]
        roles = [b["type"] for b in slide.get("blocks", [])]
        if "reference" in slide:
            roles.append("riferimento_normativo")
        if kind == "confronto":
            roles += ["scorretto", "corretto"]
        pages.append({"number": i, "slide_type": kind, "composition": LAYOUT[kind],
                      "roles": roles, "neutral": kind in ("confronto_neutro", "verifica"),
                      "scale_in_test": kind == "verifica" and "scale" in slide})
    return {"archetype": archetype, "profile": catalog["profiles"][archetype],
            "catalog_version": catalog["version"], "policy": catalog["policy"],
            "type_scale": catalog["type_scale"], "roles": catalog["roles"],
            "slides": pages}, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", type=Path)
    parser.add_argument("--scaletta", required=True, type=Path)
    parser.add_argument("--archetipo", required=True)
    args = parser.parse_args()
    try:
        result, warnings = plan(contract.load(args.deck), contract.load(args.scaletta), args.archetipo)
    except (OSError, ValueError, RecursionError, KeyError) as exc:
        print("Piano non prodotto.", exc, file=sys.stderr)
        return 1
    for warning in warnings:
        print("AVVISO", warning, file=sys.stderr)
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
