"""Verifica il JSON didattico prima della generazione del file PowerPoint.

Python 3.11 e jsonschema >= 4.18. Nessuna chiamata di rete.
L'autorizzazione, la fedeltà all'originale e la verifica visiva restano controlli distinti.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

SCHEMA = json.loads(Path(__file__).with_name("deck.schema.json").read_text(encoding="utf-8"))
DECK = Draft202012Validator(SCHEMA)
OUTLINE = Draft202012Validator({"$defs": SCHEMA["$defs"], "$ref": "#/$defs/outline"})
OBBLIGO = re.compile(
    r"\b(obblig[oi]|obbligatori[oaie]|dev[eo]|devono|(?:è|sono) tenut[oaie]|must|mandatory|required)\b",
    re.IGNORECASE,
)


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("chiave JSON duplicata")
        result[key] = value
    return result


def _finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("numero non finito")
    return number


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=_unique_pairs,
                      parse_float=_finite, parse_constant=_finite)


def _flatten(error):
    """Nelle alternative mostra solo gli errori del tipo selezionato, mai il contenuto."""
    if error.validator == "oneOf" and isinstance(error.instance, dict):
        for discriminator in ("slide_type", "type", "kind"):
            tag = error.instance.get(discriminator)
            if not isinstance(tag, str):
                continue
            for i, opt in enumerate(error.validator_value):
                name = opt["$ref"].split("/")[-1]
                const = SCHEMA["$defs"][name]["properties"].get(discriminator, {}).get("const")
                if const == tag:
                    for nested in error.context:
                        if nested.schema_path[0] == i:
                            yield from _flatten(nested)
                    return
    yield error


def _problems(validator, data, prefix):
    for base in validator.iter_errors(data):
        for err in _flatten(base):
            path = list(err.absolute_path)
            if path[:1] == ["slides"] and len(path) >= 2 and isinstance(path[1], int):
                location = f"{prefix} slide {path[1]+1}"
                path = path[2:]
            else:
                location = prefix
            field = ".".join(str(k) for k in path)
            key, limit = err.validator, err.validator_value
            msg = {
                "additionalProperties": "campo non ammesso. Rimuovere stile o campi estranei",
                "maxItems": f"massimo {limit} elementi", "minItems": f"minimo {limit} elementi",
                "maxLength": f"massimo {limit} caratteri", "minLength": "testo vuoto",
                "pattern": "testo privo di contenuto", "type": f"tipo atteso {limit}",
                "enum": "valore fuori catalogo", "const": f"valore atteso {limit}",
                "uniqueItems": "valori duplicati", "oneOf": "tipo assente o non previsto",
                "anyOf": "indicare testo, blocchi o schema del concetto",
            }.get(key, "valore fuori dai limiti dello schema")
            if key == "required":
                msg = "campi mancanti " + ", ".join(k for k in limit if k not in err.instance)
            code = "V02" if key == "additionalProperties" else "V03"
            if field == "meta.archetype":
                code = "V01"
            elif field == "meta.language":
                code = "V20"
            elif field in {"items", "steps"} and key in {"minItems", "maxItems"}:
                code = "V05"
            yield f"{location} [{code}] {field or 'oggetto'} — {msg}"


def _texts(value):
    if isinstance(value, dict):
        for key, val in value.items():
            if key not in {"answer", "notes", "sources", "reference", "source", "slide_type", "type"}:
                yield from _texts(val)
    elif isinstance(value, list):
        for element in value:
            yield from _texts(element)
    elif isinstance(value, str):
        yield value


def _fold(s):
    return " ".join(s.casefold().split())


def validate(deck, outline=None):
    """Restituisce (errori, avvisi). Passare la trascrizione della scaletta approvata a parte."""
    errors = list(dict.fromkeys(_problems(DECK, deck, "deck")))
    warnings = []
    if outline is not None:
        errors.extend(dict.fromkeys(_problems(OUTLINE, outline, "scaletta")))
    else:
        warnings.append("Solo struttura. Corrispondenza alla scaletta non verificata.")
    if errors:
        return errors, warnings

    slides, meta = deck["slides"], deck["meta"]
    if outline is not None:
        if outline["version"] != meta["outline_version"]:
            errors.append("[S01] versione della scaletta diversa")
        if len(outline["slides"]) != len(slides):
            errors.append("[S02] numero di slide diverso dalla scaletta")
        for i, (s, planned) in enumerate(zip(slides, outline["slides"]), 1):
            if s["slide_type"] != planned["slide_type"] or s["title"] != planned["title"]:
                errors.append(f"slide {i} [S03] tipo, titolo o ordine diverso dalla scaletta")

    last_alert = 0
    run_length = 0
    previous = None
    for i, s in enumerate(slides, 1):
        kind = s["slide_type"]
        blocks = s.get("blocks", [])
        p = f"slide {i}"
        if (kind == "copertina") != (i == 1) or (kind == "chiusura" and i != len(slides)):
            errors.append(f"{p} [V13] copertina solo all’inizio e chiusura solo alla fine")
        if kind == "chiusura" and "contacts" in s and "notes" in s:
            errors.append(f"{p} [S04] chiusura con contatti senza parlato")
        run_length = run_length + 1 if kind == previous else 1
        previous = kind
        if run_length > 2:
            warnings.append(f"{p} [V15] verificare la motivazione in scaletta per il tipo ripetuto")
        if not s.get("sources") and kind not in {"copertina", "sezione", "chiusura"}:
            warnings.append(f"{p} [S05] verificare i rimandi puntuali alle fonti nel copione")

        alerts = sum(b["type"] == "attenzione" for b in blocks)
        if alerts:
            if alerts > 1 or (last_alert and i - last_alert < 3):
                errors.append(f"{p} [V09] al massimo una segnalazione di attenzione ogni tre slide")
            last_alert = i
        has_reference = "reference" in s or any(b["type"] == "riferimento_normativo" for b in blocks)
        if meta["archetype"] == "normativa" and not has_reference:
            if any(OBBLIGO.search(t) for t in _texts(s)) or OBBLIGO.search(s.get("notes", "")):
                errors.append(f"{p} [V12] possibile obbligo privo di riferimento normativo")

        if kind == "grafico":
            chart = s["chart"]
            if any(len(ser["values"]) != len(chart["categories"]) for ser in chart["series"]):
                errors.append(f"{p} [D01] valori e categorie non corrispondono")
            if chart["type"] == "pie":
                values = chart["series"][0]["values"]
                if len(chart["series"]) != 1 or min(values) < 0 or max(values) <= 0:
                    errors.append(f"{p} [D02] la torta richiede una sola serie non negativa con totale positivo")
        if kind == "tabella" and any(len(r) != len(s["headers"]) for r in s["rows"]):
            errors.append(f"{p} [D03] colonne diverse dalle intestazioni")
        diagram = s.get("diagram") or s.get("visual", {})
        if "nodes" in diagram and any(max(edge) >= len(diagram["nodes"]) for edge in diagram["edges"]):
            errors.append(f"{p} [V19] indice di nodo inesistente, numerazione da zero")
        if kind == "riscontro":
            n = s["exercise_slide"]
            if n >= i or slides[n - 1]["slide_type"] != "verifica":
                errors.append(f"{p} [Q01] il riscontro richiede una prova precedente con il numero indicato")
        if kind == "scala" or "scale" in s:
            entries = s.get("categories", s.get("scale"))
            codes = [_fold(o["code"]) for o in entries]
            if len(set(codes)) != len(codes) or len({_fold(o["label"]) for o in entries}) != len(entries):
                errors.append(f"{p} [Q02] codici ed etichette della scala devono essere univoci")
            if "selected" in s and _fold(s["selected"]) not in codes:
                errors.append(f"{p} [Q03] categoria selezionata assente dalla scala")
        if kind == "verifica":
            exercise = blocks[0]
            options = exercise.get("options", [])
            if "scale" in s and options:
                errors.append(f"{p} [Q04] scegliere una scala oppure opzioni, mai entrambe")
            if len(set(map(_fold, options))) != len(options):
                errors.append(f"{p} [Q05] alternative duplicate")
            if any(re.search(r"[✓✔✅✗❌]|\b(?:soluzione|risposta corretta|correct answer)\s*[:=]", t, re.I)
                   for t in _texts(s)):
                errors.append(f"{p} [Q06] possibile soluzione visibile nella prova")
            if "answer" in exercise:
                warnings.append(f"{p} [Q07] risposta riservata al docente. Verificare anche la copia corsisti")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", type=Path)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--scaletta", type=Path, help="Trascrizione JSON indipendente della scaletta approvata")
    modes.add_argument("--solo-struttura", action="store_true", help="Esclude il controllo della scaletta")
    args = parser.parse_args()
    try:
        deck = load(args.deck)
        outline = load(args.scaletta) if args.scaletta else None
        if args.scaletta and outline is None:
            raise ValueError("scaletta nulla")
        errors, warnings = validate(deck, outline)
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Errore di lettura JSON: {exc}", file=sys.stderr)
        return 2
    for warning in warnings:
        print("AVVISO", warning, file=sys.stderr)
    for problem in errors:
        print("ERRORE", problem, file=sys.stderr)
    if errors:
        return 1
    print(f"Struttura valida, {len(deck['slides'])} slide. Controlli di merito e resa visiva separati.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
