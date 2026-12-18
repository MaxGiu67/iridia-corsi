#!/usr/bin/env python3
"""Seleziona un archetipo per il corso. Python 3.11+, senza rete o dipendenze.

Uso: python3 classify_topic.py "Titolo" --objectives "Obiettivi" --index "Indice"
     python3 classify_topic.py --json -  # oggetto JSON da stdin, oppure un file
Il risultato riporta solo codici, conteggi e motivazione, mai il materiale letto.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


# Ordine di precedenza solo per punteggi ravvicinati. Ogni espressione conta
# una sola volta per campo, anche se compare sia al singolare sia al plurale.
KEYWORDS = {
    "sicurezza": (
        "sicurezza (?:sul lavoro|nei luoghi di lavoro|dei lavoratori|in cantiere)",
        "81 (?:08|2008)", "dvr", "rspp", "rls", "prepost[oi]", "antincendio",
        "incendi[o]?", "evacuazion[ei]", "primo soccorso", "dpi",
        "dispositiv[io] di protezione", "rischi[o]? (?:chimic[oi]|elettric[oi])",
        "movimentazione (?:manuale )?(?:dei )?carichi", "carrellist[ai]",
        "mulett[oi]", "ple", "lavor[oi] in quota", "spazi[o]? confinat[oi]",
        "infortuni[o]?", "segnaletica", "emergenz[ae]", "videoterminal[ei]",
    ),
    "sanita": (
        "pazient[ei]", "assistenza (?:sanitaria|domiciliare|alla persona)",
        "infermier[a-z]*", "oss", "clinic[aoih][a-z]*", "sanitar[a-z]*",
        "igiene (?:delle mani|alimentare)", "infezion[ei]", "sterilizzazione",
        "haccp", "aliment[io]", "farmac[oi]", "somministrazione (?:di |dei )?farmaci",
        "rsa", "blsd", "rianimazione", "triage", "ospedal[ei]", "sanita",
    ),
    "normativa": (
        "gdpr", "privacy", "protezione dei dati", "231", "modell[oi] organizzativ[oi]",
        "odv", "ai act", "nis ?2", "antiriciclaggio", "anticorruzione",
        "whistleblowing", "compliance", "codice etico", "trasparenza", "d ?lgs",
        "regolament[oi]", "direttiv[ae]", "normativ[ae]", "adempiment[oi]", "sanzion[ei]",
    ),
    "didattica": (
        "scuol[ae]", "scolastic[aoih][a-z]*", "insegnant[ei]", "docent[ei]",
        "educazion[ei]", "educativ[aoie]", "educator[ei]", "educatric[ei]",
        "didattic[aoih][a-z]*", "pedagog[a-z]+", "osservazion[ei]", "osservativ[aoie]",
        "0 6(?: anni)?", "infanzia", "asil[oi] nido", "apprendimento", "uda",
        "alunn[aoie]", "inclusione scolastica", "valutazione formativa", "insegnare", "valutare per apprendere", "pei", "bisogni educativi speciali",
        "personale ata", "concorso (?:per )?(?:i )?dirigenti scolastici", "gestione della classe",
    ),
    "produzione": (
        "iso 9001", "qualita", "lean", "5s", "kaizen", "process[oi] (?:produttiv[oi]|industriali)",
        "produzione", "manutenzione", "tpm", "non conformita", "audit", "magazzin[oi]",
        "logistica", "linea di (?:montaggio|assemblaggio)", "repart[oi]", "ciclo di lavoro",
        "standard operativ[oi]", "sop", "istruzion[ei] operativ[ae]",
    ),
    "tecnico": (
        "software", "excel", "word", "power ?point", "office", "programmazione",
        "python", "sql", "database", "cloud", "cyber ?security", "phishing", "password",
        "ret[ei] informatic(?:a|he)", "sistem[ai] informatic[oi]", "erp", "crm", "intelligenza artificiale",
        "siglaia", "prompt", "(?:analisi|gestione|scienza) dei dati", "dashboard",
        "digital[ei]", "informatic[aoih][a-z]*", "dattilografia", "videoscrittura", "tastiera",
    ),
    "soft-skills": (
        "comunicazione", "leadership", "team", "lavoro di squadra", "negoziazione",
        "gestione del tempo", "public speaking", "feedback", "conflitt[oi]", "motivazione",
        "intelligenza emotiva", "problem solving", "customer care", "vendita consulenziale",
        "ascolto", "assertivita", "delega", "benessere", "soft skills",
    ),
}
PATTERNS = {
    group: tuple(re.compile(r"\b(?:" + expr + r")\b") for expr in expressions)
    for group, expressions in KEYWORDS.items()
}


def _normalize(value):
    # La preposizione italiana "ai" non è la sigla AI. Riconosci anche IA.
    value = re.sub(r"\b(?:AI|IA)\b(?!\s+(?i:act)\b)", "siglaia", value)
    value = unicodedata.normalize("NFKD", value.casefold())
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def _explicit(title):
    """Privilegia la materia espressa nel titolo rispetto al pubblico del corso."""
    if re.search(r"\b81 (?:08|2008)\b", title):
        return "sicurezza", "Riferimento esplicito alla sicurezza sul lavoro."
    if re.search(r"\bprepost[oi]\b", title) and re.search(r"\bobbligator(?:io|ia|i|ie)\b", title):
        return "sicurezza", "Modulo obbligatorio per preposti."
    if re.search(r"\b(?:gdpr|ai act|nis ?2|(?:d ?lgs|modello) (?:n )?231)\b", title):
        return "normativa", "La norma indicata nel titolo prevale sul pubblico."
    if re.search(r"\b(?:emergenz[ae]|evacuazione)\b", title) and re.search(r"\bospedal[ei]\b", title):
        return "sicurezza", "Procedure di emergenza in ambito ospedaliero."
    if re.search(r"\bhaccp\b", title):
        return "sanita", "Materia specifica di igiene alimentare."
    if re.search(r"\biso 9001\b", title):
        return "produzione", "Riferimento esplicito alla gestione della qualità."
    # Alcuni titoli contengono una seconda materia che specifica solo il destinatario.
    subject = title.split(" per ", 1)[0]
    if re.search(r"\bleadership\b", subject) and re.search(r"\bprepost[oi]\b", title):
        return "soft-skills", "Il destinatario è il preposto, il tema è relazionale."
    if re.search(r"\b(?:excel|word|power ?point|phishing|sicurezza informatica|dattilografia|cyber ?security)\b", subject):
        return "tecnico", "Lo strumento o la competenza digitale è l’oggetto del titolo."
    if re.search(r"\b(?:didattic[ao]|insegnare|valutazione formativa|osservazione educativa|concorso (?:per )?(?:i )?docenti)\b", subject):
        return "didattica", "Obiettivo educativo esplicito nel titolo."
    return None


def classify(title, objectives="", index="", text=""):
    """Restituisce l'archetipo, i punteggi e la motivazione senza dati identificativi."""
    if not all(isinstance(s, str) for s in (title, objectives, index, text)):
        raise ValueError("title, objectives, index e text devono essere stringhe")
    fields = tuple(map(_normalize, (title, objectives, index, text[:2000])))
    scores = {}
    for group, patterns in PATTERNS.items():
        scores[group] = sum(
            weight * sum(bool(pattern.search(field)) for pattern in patterns)
            for field, weight in zip(fields, (3, 2, 2, 1))
        )
    scores["generale"] = 0

    def result(group, reason):
        return {"archetype": group, "scores": scores, "reason": reason}

    explicit = _explicit(fields[0])
    if explicit:
        return result(*explicit)
    best = max(scores.values())
    if best < 4:
        # Un titolo breve può bastare (ad esempio "Comunicazione efficace").
        # Una sola parola negli obiettivi e nel testo, invece, non è un titolo.
        matches = [group for group, patterns in PATTERNS.items()
                   if any(pattern.search(fields[0]) for pattern in patterns)]
        if len(matches) == 1 and scores[matches[0]] == 3:
            return result(matches[0], "Titolo univoco a tre punti.")
        return result("generale", "Nessuna materia sufficientemente riconoscibile.")
    # Un distacco esattamente del 25% è sufficiente. Altrimenti vale la
    # precedenza fra i soli candidati vicini al massimo, inclusi i pari merito.
    close = [group for group in KEYWORDS if 5 * scores[group] > 4 * best]
    return result(close[0], "Priorità fra materie vicine." if len(close) > 1
                  else "Punteggio ponderato prevalente.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", nargs="?")
    for flag in ("objectives", "index", "text"):
        parser.add_argument("--" + flag)
    parser.add_argument("--json", metavar="FILE", help="oggetto JSON in un file o su stdin (-)")
    args = parser.parse_args()
    fields = {k: v for k, v in vars(args).items() if k != "json" and v is not None}
    if args.json is not None:
        if fields:
            parser.error("--json non si combina con i campi singoli")
        try:
            fields = json.loads(sys.stdin.read() if args.json == "-" else Path(args.json).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            parser.error("JSON assente, illeggibile o non valido")
    if not isinstance(fields, dict) or "title" not in fields or set(fields) - {"title", "objectives", "index", "text"}:
        parser.error("richiesto title, opzionali objectives, index, text")
    try:
        print(json.dumps(classify(**fields), ensure_ascii=False))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
