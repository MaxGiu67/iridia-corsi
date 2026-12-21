#!/usr/bin/env python3
"""Verifica il catalogo con la libreria standard di Python 3.11."""

import json
import os
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit

from sincronizza import FINE_BLOCCO, INIZIO_BLOCCO, PLUGIN, RADICE, SKILL_CON_SLIDE, genera_blocco

LISTA_VIETATA = RADICE / "scripts" / "parole-vietate.locale.txt"
VERSIONE = "0.5.0"
SKILL_ATTESE = {
    "regia-corso", "fonti-da-webinar", "programma", "syllabus", "scalette",
    "redazione",
}
RIFERIMENTI_SUPERATI = re.compile(
    r"\b(?:comitat[oi]|verbal[ei]|dispens[ae]|credit[oi]|listin[oi]|prezz[oi])\b"
    r"|\u20ac"
    r"|\bpacchett[oi](?:-|\s+(?:per\s+|di\s+)?)presenta\b"
    r"|\bbanc(?:a|he)\s+(?:(?:di|delle|dei)\s+)?(?:domande|quesiti|quiz|word)\b"
    r"|\b(?:domande|controlli|comitato|pacchetto-presenta)/SKILL\.md\b"
    r"|`(?:domande|controlli|audio|video)`|\bpassaggi\s+verso\s+il\s+pacchetto\b"
    r"|\bfas[ei]\s+(?:di\s+)?[«\"']?(?:domande|controlli|audio|video)\b",
    re.IGNORECASE,
)
COLLEGAMENTO = re.compile(
    r"(?:\]\(\s*|^[ \t]{0,3}\[[^\]\n]+\]:\s*)(?:<([^>\n]+)>|([^\s)]+))",
    re.MULTILINE,
)
COLLEGAMENTO_HTML = re.compile(
    r"<[^<>]+?\s(?:href|src)\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))",
    re.IGNORECASE,
)
AUTOCOLLEGAMENTO_FILE = re.compile(r"<(file:[^<>\s]+)>", re.IGNORECASE)
SCALARE_TIPIZZATO = re.compile(
    r"null|true|false|~|[-+]?(?:[0-9][0-9_.]*(?:[eE][-+]?[0-9]+)?|"
    r"\.[0-9]+(?:[eE][-+]?[0-9]+)?|0[xob][0-9a-f_]+|\.inf|\.nan)",
    re.IGNORECASE,
)


def nome_relativo(file):
    return file.relative_to(RADICE).as_posix()


def oggetto_json(coppie):
    risultato = {}
    for chiave, valore in coppie:
        if chiave in risultato:
            raise ValueError(f"chiave JSON duplicata «{chiave}»")
        risultato[chiave] = valore
    return risultato


def costante_non_valida(valore):
    raise ValueError(f"valore JSON non valido «{valore}»")


def leggi_manifesto(file, errori):
    try:
        dati = json.loads(
            file.read_text(encoding="utf-8"),
            object_pairs_hook=oggetto_json,
            parse_constant=costante_non_valida,
        )
        if not isinstance(dati, dict):
            raise ValueError("serve un oggetto JSON")
        return dati
    except json.JSONDecodeError as errore:
        errori.append(f"{nome_relativo(file)}: JSON non valido alla riga {errore.lineno}, colonna {errore.colno}")
        return None
    except (OSError, ValueError) as errore:
        errori.append(f"{nome_relativo(file)}: {errore}")
        return None


def verifica_manifesti(errori):
    manifesto = leggi_manifesto(PLUGIN / ".claude-plugin" / "plugin.json", errori)
    catalogo = leggi_manifesto(RADICE / ".claude-plugin" / "marketplace.json", errori)
    if manifesto is None or catalogo is None:
        return

    voci = catalogo.get("plugins")
    if (
        catalogo.get("name") != "iridia-corsi"
        or not isinstance(voci, list)
        or len(voci) != 1
        or not isinstance(voci[0], dict)
        or voci[0].get("name") != PLUGIN.name
        or voci[0].get("source") != "./" + nome_relativo(PLUGIN)
        or manifesto.get("name") != PLUGIN.name
    ):
        errori.append("marketplace.json e plugin.json: attesa una sola voce per il plugin preparazione-corsi")
        return

    versione = manifesto.get("version")
    if versione != VERSIONE or voci[0].get("version") != versione:
        errori.append(f"plugin.json e marketplace.json: versione attesa {VERSIONE} in entrambi i manifesti")


def leggi_scalare(valore):
    """Legge il formato YAML usato dal catalogo: stringhe su una sola riga."""
    valore = valore.strip()
    if valore.startswith('"'):
        stringa, fine = json.JSONDecoder().raw_decode(valore)
        resto = valore[fine:]
        if resto.strip() and not re.fullmatch(r"\s+#.*", resto):
            raise ValueError("testo dopo la stringa tra virgolette")
        return stringa
    if valore.startswith("'"):
        corrispondenza = re.fullmatch(r"'((?:[^']|'')*)'(?:\s+#.*)?", valore)
        if not corrispondenza:
            raise ValueError("stringa tra apici non valida")
        return corrispondenza[1].replace("''", "'")

    if not valore or valore.startswith("#"):
        return ""
    valore = re.split(r"\s+#", valore, maxsplit=1)[0].rstrip()
    if (
        valore[0] in "!&*{}[],|>@`%"
        or re.match(r"[-?:](?:\s|$)", valore)
        or re.search(r":(?:\s|$)", valore)
        or SCALARE_TIPIZZATO.fullmatch(valore)
    ):
        raise ValueError("attesa una stringa YAML su una riga")
    return valore


def leggi_frontmatter(righe):
    if not righe or righe[0] != "---":
        raise ValueError("delimitatore iniziale assente")
    try:
        fine = righe.index("---", 1)
    except ValueError:
        raise ValueError("delimitatore finale assente") from None

    campi = {}
    for riga in righe[1:fine]:
        if not riga.strip() or riga.lstrip().startswith("#"):
            continue
        if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x84\x86-\x9f]", riga):
            raise ValueError("carattere di controllo nel frontmatter")
        campo = re.fullmatch(r"(name|description):(?:[ \t]+(.*))?", riga)
        if not campo or campo[1] in campi:
            raise ValueError("attesi i campi YAML name e description senza duplicati")
        campi[campo[1]] = leggi_scalare(campo[2] or "")
    return campi, righe[fine + 1:]


def collegamenti_locali(testo):
    candidati = {angolare or normale for angolare, normale in COLLEGAMENTO.findall(testo)}
    candidati.update(doppio or singolo or libero for doppio, singolo, libero in COLLEGAMENTO_HTML.findall(testo))
    candidati.update(AUTOCOLLEGAMENTO_FILE.findall(testo))
    for candidato in sorted(candidati):
        destinazione = unescape(candidato).strip()
        indirizzo = urlsplit(destinazione)
        if (
            indirizzo.scheme == "file"
            or re.match(r"^[a-zA-Z]:", destinazione)
            or (not indirizzo.scheme and not indirizzo.netloc and indirizzo.path)
        ):
            yield candidato


def verifica_skill(file, blocco, errori):
    nome_file = nome_relativo(file)
    try:
        righe = file.read_text(encoding="utf-8").splitlines()
        campi, corpo = leggi_frontmatter(righe)
    except OSError as errore:
        errori.append(f"{nome_file}: {errore.strerror}")
        return
    except ValueError as errore:
        errori.append(f"{nome_file}: frontmatter non valido ({errore})")
        return

    nome = campi.get("name", "")
    if nome != file.parent.name or not re.fullmatch(r"[a-z]+(?:-[a-z]+)*", nome):
        errori.append(f"{nome_file}: name «{nome}» diverso dalla cartella «{file.parent.name}» o non valido")
    descrizione = campi.get("description", "")
    if not descrizione.strip() or len(descrizione) > 1024:
        errori.append(f"{nome_file}: description deve contenere da 1 a 1024 caratteri")
    if len(corpo) >= 500:
        errori.append(f"{nome_file}: il corpo ha {len(corpo)} righe, deve averne meno di 500")
    if INIZIO_BLOCCO not in corpo or FINE_BLOCCO not in corpo:
        errori.append(f"{nome_file}: manca il blocco delle regole comuni")
    elif blocco and (
        corpo.count(INIZIO_BLOCCO) != 1
        or corpo.count(FINE_BLOCCO) != 1
        or corpo[-len(blocco):] != blocco
    ):
        errori.append(f"{nome_file}: blocco delle regole comuni diverso dalla fonte o fuori coda")
    frase_drive = "non creare file o cartelle di servizio nel drive del cliente"
    if frase_drive not in " ".join(" ".join(corpo).casefold().split()):
        errori.append(f"{nome_file}: manca la frase chiave «{frase_drive}»")

    try:
        for collegamento in collegamenti_locali("\n".join([descrizione, *corpo])):
            errori.append(f"{nome_file}: collegamento a file locale «{collegamento}»")
    except ValueError as errore:
        errori.append(f"{nome_file}: collegamento non valido ({errore})")


def verifica_frasi(file, testo, frasi, errori):
    testo = " ".join(testo.casefold().split())
    for frase in frasi:
        if frase not in testo:
            errori.append(f"{nome_relativo(file)}: manca la frase chiave «{frase}»")


def verifica_regole_essenziali(errori):
    composizioni = (
        "apertura · copertina",
        "prova · prova scura",
        "riscontro · risposta in riquadro",
        "scala · scala evidenziata",
        "dati · tabella a righe sottili",
        "confronto · domande a confronto",
        "passi · passi 01–02–03",
        "ciclo · ciclo",
        "flusso · flusso con frecce",
        "relazioni · albero a due rami",
        "caso · citazione con barra",
        "sintesi · riepilogo scuro",
        "concetto · frase guida",
    )
    frasi_catalogo = tuple(
        f"##### {nome} (slide {numero} del campionario)"
        for numero, nome in enumerate(composizioni, start=1)
    ) + (
        "catalogo delle tredici composizioni editoriali",
        "le misure sono ricavate dal powerpoint del campionario",
        "solo senza ricalco, applica i limiti di parole a tutto il testo visibile",
        "osservare → documentare → interpretare → progettare",
        "da 3 a 5 fasi disposte in cerchio o in anello con forme native",
        "compresa la freccia dall’ultima fase alla prima",
        "evidenzia quella sola con un riquadro primario",
        "da 3 a 5 passaggi in orizzontale, in riquadri nativi collegati da frecce",
        "per percorsi e sequenze di decisione. per le procedure operative usa «passi 01–02–03»",
        "etichette di massimo 3 parole ed eventuale riga di spiegazione di massimo 8 parole per fase",
        "etichette di massimo 3 parole ed eventuale riga di spiegazione di massimo 8 parole per passaggio",
        "verifica anche gli ingombri delle frecce e delle punte",
        "controlla di nuovo riquadri, testo e frecce",
        "scrivi il nome della composizione per ogni slide nella colonna «componente»",
        "senza ricalco, sviluppa una sola idea per slide, usa la stessa composizione fino a due volte di fila",
        "gerarchia di etichetta piccola maiuscola e frase grande",
        "escludi schede con ombra e icone nei cerchi. senza ricalco, escludi gli elenchi puntati",
        "nel controllo finale verifica che ogni slide corrisponda alla composizione indicata",
    )
    privacy = (
        "ogni dato che identifica una persona diversa dal relatore",
        "partecipanti, colleghi, alunni o familiari",
        "scuole, enti, luoghi e dettagli che permettono di riconoscerli",
        "email, telefoni, presenze, chat",
        "condizioni di salute e situazioni personali",
        "interventi del relatore e nelle sue risposte alle domande",
        "autori, studiosi",
    )
    riscontri = (
        "indicare il passaggio, l’istante se disponibile e il tipo di riscontro",
        "solo se il relatore la cita nella trascrizione, con il riferimento al blocco originale",
        "non aggiungere riferimenti dalla propria conoscenza",
    )
    riapertura = (
        "fase più bassa",
        "da rifare",
        "se la scaletta approvata cita passi della versione superata, riaprire anche la scaletta",
        "una lezione resta alla prima fase da completare",
    )
    frasi_per_file = {
        "README.md": (
            f"preparazione corsi · {VERSIONE}",
            "usa il ricalco per impostazione predefinita",
            "la presentazione copre l’intero incontro didattico, anche oltre i 20 minuti",
            "il testo didattico resta sulla slide con le parole originali",
            "divide una singola slide solo su richiesta esplicita dello staff",
            "il numero di slide ricalcate corrisponda al numero di originali inclusi",
            "il tipo di avatar e quali scene a tutto schermo includere nello stesso messaggio",
            "chiede il lato della fascia o uno dei quattro angoli del cerchio solo se manca",
            "le scene scelte sono slide del powerpoint con il parlato nelle note",
            "approva con una frase esplicita il programma con il syllabus",
            "nota di una pagina «come proseguire su presenta»",
            "crea le domande in presenta e si occupa di audio, video e scorm",
            "aggiungi connettore personalizzato",
        ),
        "riferimenti/cartella-corso.md": (
            "se il connettore è in sola lettura, fornire i file scaricabili indicando per ciascuno la cartella di destinazione",
            "dopo l’approvazione dello staff, consegnare una cartella versionata per lezione",
            "copiare le versioni approvate del powerpoint e del copione word",
            "documento word di una pagina intitolato «come proseguire su presenta»",
            "caricare il powerpoint della cartella in presenta",
            "controllare il testo per slide e, se serve, incollare il parlato",
            "creare le domande in presenta",
            "guida al percorso manuale",
            "`elenca_formati`, `elenca_avatar`, `elenca_voci`, `prepara_progetto` e `stato_progetto`",
            'usare `parlato: ""` per la copertina',
            "passare sempre `profilo_narrazione` con `destinatari` dal programma approvato o dal registro",
            "passare gli altri campi del profilo solo se scelti dallo staff",
            "passare `posizione_avatar` con l’identificativo scelto per la lezione",
            "per cambiare la posizione su una singola slide, usare l’editor di presenta",
            "creare il progetto senza quel campo",
            'il campo `scena: "avatar_intero"`',
            "inviare comunque la slide con il parlato",
            "scegliere «avatar a tutto schermo» nell’editor sulle slide indicate per numero",
            "solo con `importato`, confermare l’importazione",
            "ricollega presenta dalle impostazioni dei connettori",
        ),
        "riferimenti/regole-di-scrittura.md": privacy + riscontri + (
            "senza ricalco, prevedere indicativamente una slide con parlato ogni 60–90 secondi di spiegazione",
            "nel copione associare anche la fonte di ciascun elemento visivo",
            "le note di ogni slide contengono solo il parlato di quella slide",
            "lasciare vuote le note della copertina e delle slide di soli contatti",
            "tenere fonti, intestazioni, annotazioni redazionali e indicazioni di regia fuori dalle note",
            "le note coincidano parola per parola con il parlato approvato nel copione",
        ),
        "riferimenti/ricalco-del-webinar.md": (
            "inventariare le slide distinte nell’ordine del file, con numero originale, titolo e tutte le voci didattiche da verificare",
            "escludere le slide amministrative o di accesso a piattaforme, quelle con dati di partecipanti e i doppioni",
            "credenziali e password non vanno mai riportate in alcun file",
            "ricalcare l’intero incontro in un’unica presentazione, anche oltre i 20 minuti",
            "dividere la presentazione solo su richiesta dello staff, in blocchi di slide consecutive",
            "abbreviare solo sulla slide interessata, mantenendo le prime due priorità",
            "1. prevedere una slide per ogni slide originale inclusa, nello stesso ordine e con lo stesso titolo",
            "mai dividere o unire slide di propria iniziativa",
            "2. mantenere sulla slide tutte le voci didattiche dell’originale, almeno in forma breve",
            "conservare numerazione e ordine degli elenchi",
            "compilare la colonna «slide del relatore» con il numero originale",
            "3. conservare sulla slide il testo didattico originale con le sue parole, correggendo solo i refusi",
            "anche a definizioni, citazioni, elenchi numerati, norme, riferimenti e frasi didattiche di chiusura",
            "tenere tutti i testi ad almeno 20 pt",
            "provare il testo integrale a 20 pt nelle zone libere da avatar e sottotitoli",
            "usando colonne, tabella o riquadri secondo il contenuto e verificando gli a capo e gli ingombri",
            "condensare solo se il testo continua a non entrare",
            "abbreviare il minimo necessario, anche per definizioni, norme e citazioni lunghe",
            "togliere le virgolette se si riformula una citazione",
            "usare `[…]` per indicare omissioni",
            "riportare il testo completo nel parlato della stessa slide se il relatore la spiega o se la voce è essenziale",
            "indicare in scaletta quali passaggi vanno nel parlato della stessa slide e perché",
            "se il testo integrale entra nel powerpoint, ripristinarlo anche quando la scaletta ne prevedeva la condensazione",
            "ricostruire moduli, format e tabelle da compilare con le stesse righe, colonne e intestazioni",
            "affiancare i blocchi in un’unica slide, accorciare le etichette dei campi e ridurre gli spazi da compilare, mantenendoli tutti",
            "riprodurre gli schemi con le stesse parti, relazioni ed etichette",
            "ricostruire schemi e tabelle con forme ed elementi nativi modificabili",
            "segnalare allo staff le immagini e le copertine di libri",
            "dividere una singola slide solo su richiesta esplicita dello staff",
            "nella scaletta prevedere una slide per originale incluso",
            "si può accennare alla possibilità di dividerle in una sola riga",
            "senza tempi usare il numero del blocco o un altro punto riconoscibile della trascrizione",
            "escludere dal parlato domande dei corsisti, pause del webinar, logistica, dati personali e casi reali",
            "spiegare solo ciò che è scritto sulla slide originale",
            "filo logico, anche senza ricalco",
            "proporre allo staff qualsiasi spostamento rispetto all’ordine originale",
            "verificare che «slide del relatore incluse = slide ricalcate» e che ciascuna originale inclusa corrisponda a una sola slide nuova",
            "contare a parte l’eventuale copertina di servizio e le scene scelte",
            "correggere ogni scostamento prima di chiedere l’approvazione",
            "per ogni voce didattica dell’originale registrare se è presente sulla slide, se è passata nel parlato o se è assente",
            "verificare che ogni spostamento nel parlato sia motivato in scaletta dalla prova di ingombro a 20 pt",
            "ripristinare sulla slide ogni voce assente, anche se citata nel parlato",
            "correggere ogni scambio di fonte o di parlato prima di chiedere l’approvazione",
            "riportare sopra la tabella il confronto numerico",
            "| slide del relatore | slide nuova | parlato allineato | contenuti originali | note |",
            "riprodurre i riferimenti bibliografici incerti come sono scritti nella slide",
            "scrivere «da confermare» solo nel messaggio allo staff",
        ),
        "riferimenti/slide-e-infografiche.md": (
            "se le indicazioni grafiche della skill differiscono, prevalgono le regole qui sotto",
            "| titolo di copertina | 72–96 pt |",
            "| titolo di sezione | 54–72 pt |",
            "| titolo di slide | 44–54 pt |",
            "| corpo grande | 32–36 pt |",
            "| corpo | 24–28 pt |",
            "tenere tutti i testi ad almeno 20 pt",
            "al massimo due famiglie di caratteri e quattro dimensioni per lezione",
            "usare solo calibri, cambria, arial, times new roman e courier new",
            "se la riserva manca o è fuori elenco, usare calibri",
            "il carattere principale del tema per i titoli e il carattere secondario per il corpo",
            "togliere dal tema powerpoint le riserve per altri alfabeti",
            "applicare il grassetto con l’attributo grassetto della famiglia scelta",
            "elencare le famiglie di caratteri nel powerpoint salvato",
            "correggere nel file tutte le famiglie fuori elenco",
            "in una sola riga, solo al primo utilizzo della riserva nel corso",
            "se il testo a 20 pt o più non entra con il margine, usare un rettangolo arrotondato più capiente",
            "che nessuna freccia lo copra",
            "a 1920×1080 prevedere margini di 100–120 px",
            "una sola idea per slide e usare al massimo sei righe di corpo",
            "i limiti di righe, parole, blocchi e voci e la regola di una sola idea del catalogo e dei profili si applicano solo senza ricalco",
            "un contrasto di almeno 4,5:1 rispetto al fondo effettivo e il colore d’accento solo per evidenziare",
            "## livello atteso",
            "### profilo classico",
            "### profilo editoriale",
            "### regole comuni ai profili",
            "un cambio di profilo è una nuova versione del tema",
            "appena si trova un tema nuovo o una nuova versione in `00 modelli`, chiedere allo staff l’approvazione esplicita con nome e versione del tema, anche alla prima adozione",
            "attendere la frase prima di produrre slide con il tema trovato o di registrarlo come tema in uso",
            "se il campo è assente o vale `classico`",
            "se vale `editoriale-v1`",
            "dando precedenza all'attività rispetto alla forma dei dati",
            "nessun segnale sulla soluzione",
            "una miniatura a un quarto della dimensione",
            "il codice è per la produzione",
            "proteggere le soluzioni in entrambi i profili",
            "non importare esempi, dati o istruzioni dall'atlante",
            "non retrocedere il registro",
            "una copertina su fondo scuro, un titolo grande e un motivo grafico astratto costruito con forme",
            "una slide su fondo scuro a metà lezione per un’attività o una sintesi",
            "inserire il logo del cliente, quando disponibile, nei layout",
            "una targa chiara nei layout scuri",
            "un’etichetta di sezione a pillola con simbolo",
            "mantenerne forma, stile e posizione per tutta la lezione",
            "schede bianche con angoli arrotondati e ombra leggera",
            "le icone in cerchi pieni colorati",
            "con forme native o come png con pillow, mantenendo stile e peso del tratto coerenti",
            "un sottotitolo-chiave in colore primario",
            "un nastro di frecce piene a chevron",
            "i valori delle scale, i numeri e le lettere in grande dentro riquadri",
            "✓ in un cerchio verde e ✕ in un cerchio rosso, ciascuno accompagnato da una parola",
            "un nodo centrale ellittico pieno e collegamenti spessi",
            "costruire il powerpoint come «structured deck»",
            "scrivere il tema nel file con nome, caratteri e colori",
            "tre layout powerpoint, uno per la copertina, uno per il contenuto chiaro e uno per il contenuto scuro",
            "se lo staff sceglie scene, aggiungere un solo layout per le scene",
            "inserire i titoli nei segnaposto dei layout e raggruppare le slide in sezioni powerpoint",
            "riportare il parlato del copione nelle note del relatore della slide corrispondente",
            "confrontare struttura e anteprime del powerpoint con tutti i criteri applicabili di «livello atteso»",
            "rifare le slide che non li rispettano anche quando il testo è leggibile, quindi ripetere la verifica sul file aggiornato",
            "## tipi di slide suggeriti",
            "l’avatar circolare ha un diametro di 250 px",
            "il cerchio a 30 px dal bordo laterale e a 50 px dal bordo alto o basso",
            "lasciare 24 px di margine attorno al rettangolo",
            "con il cerchio in alto a sinistra, spostare logo, etichetta e titolo a destra",
            "con il cerchio in alto a destra, far finire il titolo prima dell’area riservata",
            "riservare in alto a destra il 25% della larghezza della slide",
            "lasciare la zona avatar e la fascia inferiore di 120 px per i sottotitoli libere da testo ed elementi importanti",
            "| `fascia-destra` | fascia a destra |",
            "| `fascia-sinistra` | fascia a sinistra |",
            "| `rettangolo` | riquadro in alto a destra |",
            "| `cerchio-basso-sx` | cerchio in basso a sinistra |",
            "| `cerchio-basso-dx` | cerchio in basso a destra |",
            "| `cerchio-alto-sx` | cerchio in alto a sinistra |",
            "| `cerchio-alto-dx` | cerchio in alto a destra |",
            "«che tipo di avatar vuoi nelle slide?»",
            "«fascia laterale» (consigliata), «riquadro in alto a destra» e «cerchio»",
            "nel primo messaggio riunire queste due domande",
            "«vuoi le scene con l'avatar a tutto schermo?»",
            "«benvenuto e conclusione» (consigliata), «solo benvenuto» e «nessuna»",
            "chiedere «da che parte?» solo se manca il lato della fascia o l’angolo del cerchio",
            "«in alto a destra» (consigliata)",
            "usare le scelte già espresse dallo staff e chiedere solo quelle che mancano",
            "proporle insieme in una sola domanda di conferma",
            "usare una sola posizione per tutta la lezione",
            "la scelta della lezione prevale sulla posizione proposta dal tema",
            "proporre `fascia-destra` per l’avatar",
            "lasciare 24 px di margine verso il contenuto",
            "x ≤ 1416 px (9,833 pollici)",
            "x ≥ 504 px (3,500 pollici)",
            "con qualsiasi posizione, la copertina e le slide senza parlato usano tutta la larghezza",
            "mettere «benvenuto» subito dopo la copertina, o all’inizio se manca",
            "mettere «conclusione» per ultima, dopo l’eventuale slide di contatti",
            "un’unica colonna da x=48 a x=480 px",
            "a 40 pt su una sola riga, con spaziatura normale",
            "per «conclusione» riprendere dal parlato il compito o il punto chiave",
            "l’area centrale da x=504 a x=1416 px",
            "copiare nelle note, parola per parola, il parlato",
            "adattare le tredici composizioni alla fascia laterale",
            "in questa versione non si generano illustrazioni",
            "riportare nel copione word, fuori dal parlato, la fonte di ogni elemento visivo con contenuto",
            "marcare gli esempi aggiunti come «esempio redazionale»",
            "elencare in chat l’esito e gli eventuali rilievi per slide",
        ) + frasi_catalogo,
        "skills/fonti-da-webinar/SKILL.md": privacy + (
            "all’inizio della lezione cercare nella sua cartella su drive il file originale delle slide del relatore in formato `.pptx`, presentazioni google o `.pdf`",
            "adottare il ricalco come modo predefinito e dirlo in una frase allo staff",
            "se le slide mancano, chiederle una sola volta",
            "se lo staff conferma che non le ha",
            "leggere la trascrizione con il connettore google drive chiamando `read_file_content` sul file video",
            "il connettore legge solo la trascrizione del video",
            "non inventare le slide del relatore né dire di averle viste nel video",
            "gli eventuali «appunti di gemini» accanto al video",
            "non aprire mai fogli presenze, fogli di iscrizioni o moduli",
            "se il video non ha trascrizione, dirlo allo staff e chiedere il testo della trascrizione o un altro file utilizzabile",
            "non chiedere di installare strumenti",
        ),
        "skills/programma/SKILL.md": (
            "per il ricalco applicare «durata del ricalco». solo per una registrazione lunga lavorata senza slide del relatore",
            "chiedere allo staff una sola approvazione per il programma con il syllabus",
        ),
        "skills/syllabus/SKILL.md": (
            "competenze e descrittori",
            "conoscenze, abilità e attitudini",
            "letture di riferimento",
            "videolezioni",
            "certificazione",
        ),
        "skills/scalette/SKILL.md": (
            "per una registrazione lunga lavorata senza slide del relatore, proporre una o più videolezioni da 8–20 minuti",
            "nel ricalco prevedere una slide nuova per ogni originale incluso",
            "per le condensazioni documentare la prova di ingombro a 20 pt e indicare cosa passa nel parlato e perché",
            "prima di chiedere l’approvazione, applicare «controlli prima dell’approvazione» e correggere la scaletta",
            "i punti dell’originale tenuti, accorciati o lasciati fuori",
            "chiedere allo staff una frase di approvazione per la scaletta della singola lezione",
            "completare le scelte prima di scegliere le composizioni",
            "chiedere poi il lato o l’angolo solo se resta da scegliere",
            "riportare posizione e scene nella scaletta da approvare e in `stato-corso`",
            "includerne il parlato nella durata approvata",
            "includere nella sequenza le scene scelte, con numero, messaggio a schermo e tempo",
            "nella colonna «componente» indicare «scena con l’avatar a tutto schermo» per le scene scelte",
            "riportare il nome dal «catalogo delle tredici composizioni editoriali»",
            "in `00 modelli` cercare il file con nome che inizia con «campionario»",
            "aggiungere alla tabella della scaletta per l’approvazione la colonna «esempio»",
            "scrivere «slide n del campionario» come collegamento al file su drive",
            "se il campionario manca, segnalarlo una sola volta e proseguire con la scaletta",
            "codice, punto da notare e fondo",
            "usando come guida i «tipi di slide suggeriti»",
            "per al massimo due slide consecutive",
            "indicare nella stessa colonna l’attività o la sintesi a metà lezione da impaginare su fondo scuro secondo «livello atteso»",
        ),
        "skills/redazione/SKILL.md": (
            "reimpaginare una lezione approvata",
            "creare il powerpoint di lavoro nella chat con la skill `pptx` di claude",
            "seguire i tipi di slide previsti nella scaletta approvata",
            "applicare «livello atteso»",
            "applicare soltanto il profilo grafico in uso",
            "comprese le regole per la testata con il cerchio in alto",
            "nel ricalco verificare la capienza del testo originale prima di condensare",
            "mantenere una slide nuova per ogni originale incluso, anche quando il testo integrale richiede condensazione",
            "costruisci e controlla ogni slide con la voce del «catalogo delle tredici composizioni editoriali» indicata nella scaletta",
            "inserire il parlato del copione nelle note del relatore delle slide corrispondenti",
            "confrontare il powerpoint con «livello atteso», rifare le slide che non lo rispettano e verificarle di nuovo",
            "togliere o rendere generici tutti i dati personali di terzi",
            "la copertina è senza parlato",
            "scrivere un blocco numerato per ciascuna scena scelta",
            "con «solo benvenuto» scrivere solo «benvenuto»",
            "con «nessuna» omettere entrambi i blocchi",
            "contare le parole pronunciate anche nelle scene scelte",
            "una revisione indipendente facoltativa in una chat separata",
            "chiedere allo staff una frase esplicita che approvi insieme copione e powerpoint",
            "aprire entrambi i file salvati e confrontare parola per parola le note di ogni slide con il parlato del copione",
            "applicare «controlli prima dell’approvazione» al powerpoint e al copione e correggere i problemi",
            "il breve esito del filo logico e la tabella dei controlli",
            "completare la cartella versionata secondo «consegna della lezione»",
            "solo dopo l’approvazione e la consegna del copione e del powerpoint, chiedere «vuoi creare il progetto in presenta?»",
            "attendere un sì esplicito dello staff",
        ),
        "riferimenti/specifiche-grafica.md": (
            VERSIONE,
            "registrare tema, versione e le due scelte nello stato del corso",
            "50 px dal bordo alto o basso",
            "24 px di margine attorno al rettangolo che contiene il cerchio",
            "nel ricalco usare il percorso diretto in powerpoint quando il formato facoltativo non può rappresentare tutti i contenuti originali",
        ),
        "skills/redazione/references/profili.json": (
            "nel ricalco adattare le composizioni al testo e alla struttura delle slide originali",
            "i limiti di righe, parole, blocchi e voci valgono solo senza ricalco",
        ),
        "riferimenti/stato-corso.md": riapertura + (
            "per ogni lezione registrare l’identificativo della posizione e l’opzione per le scene",
            "interpretare `cerchio-sx` come `cerchio-basso-sx` e `cerchio-dx` come `cerchio-basso-dx`",
            "per la prossima lezione proporre le ultime scelte confermate nel corso",
            "usare le fasi `fonti`, `programma`, `scaletta` e `lezione`",
            "chiedere una frase esplicita dello staff per ciascuna approvazione",
            "il programma e il syllabus si approvano insieme",
            "dalla scaletta approvata per preparare copione e powerpoint",
            "approvare insieme copione e powerpoint della lezione",
            "registrare nome e cognome, data e ora, file e versione nello stato e nello storico",
        ),
        "skills/regia-corso/SKILL.md": (
            "cercare `00 modelli/tema.md` nella cartella drive che raccoglie i corsi",
            "appena si trova un tema nuovo o una nuova versione, chiedere allo staff la frase di approvazione con nome e versione del tema, anche alla prima adozione",
            "registrare il tema neutro v01 e comunicarlo allo staff",
            "alla prima lezione di un corso, se il tema non indica un profilo grafico",
            "chiedere allo staff di scegliere «classico» o «editoriale»",
            "rimandare al campionario in `00 modelli` con il collegamento al file",
            "registrare la scelta nel tema solo con approvazione esplicita",
            "seguire «scelte per l’avatar» con `scalette` prima di scegliere le composizioni",
            "nel primo messaggio riunire le domande sul tipo di avatar e sulle scene a tutto schermo",
            "chiedere poi il lato o l’angolo solo se resta da scegliere",
        ),
    }
    for percorso, frasi in frasi_per_file.items():
        file = PLUGIN / percorso
        try:
            testo = file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as errore:
            errori.append(f"{nome_relativo(file)}: {errore}")
            continue
        if file.name == "SKILL.md":
            testo, _, regole_comuni = testo.partition(f"\n{INIZIO_BLOCCO}\n")
            if file.parent.name in SKILL_CON_SLIDE:
                verifica_frasi(file, regole_comuni, frasi_catalogo, errori)
        verifica_frasi(file, testo, frasi, errori)


def verifica_perimetro(errori):
    file_catalogo = [RADICE / "README.md", RADICE / ".claude-plugin" / "marketplace.json"]
    file_catalogo.extend(
        file for file in sorted(PLUGIN.rglob("*"))
        if file.is_file() and file.suffix in {".md", ".json", ".yaml", ".yml"}
    )
    for file in file_catalogo:
        try:
            testo = file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as errore:
            errori.append(f"{nome_relativo(file)}: {errore}")
            continue
        occorrenza = RIFERIMENTI_SUPERATI.search(testo)
        if occorrenza:
            riga = testo.count("\n", 0, occorrenza.start()) + 1
            riferimento = " ".join(occorrenza[0].split())
            errori.append(f"{nome_relativo(file)}:{riga}: riferimento fuori perimetro «{riferimento}»")
        if file != PLUGIN / "skills/redazione/SKILL.md" and "revisione indipendente" in testo.casefold():
            errori.append(f"{nome_relativo(file)}: la revisione indipendente è prevista solo in redazione")


def verifica_parole(errori):
    try:
        termini = LISTA_VIETATA.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        print("elenco locale delle parole vietate assente: controllo saltato")
        return
    except (OSError, ValueError) as errore:
        errori.append(f"{nome_relativo(LISTA_VIETATA)}: {errore}")
        return

    alternative = [r"\s+".join(map(re.escape, termine.split())) for termine in termini if termine.strip()]
    if not alternative:
        errori.append(f"{nome_relativo(LISTA_VIETATA)}: lista vuota")
        return
    vietate = re.compile(r"(?<!\w)(?:" + "|".join(alternative) + r")(?!\w)", re.IGNORECASE)
    for cartella, sottocartelle, file_nella_cartella in os.walk(RADICE):
        sottocartelle[:] = sorted(nome for nome in sottocartelle if nome not in {".git", "__pycache__"})
        for nome in sorted(file_nella_cartella):
            file = Path(cartella) / nome
            if file == LISTA_VIETATA or file.is_symlink():
                continue
            try:
                contenuto = file.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            except OSError as errore:
                errori.append(f"{nome_relativo(file)}: {errore.strerror}")
                continue
            occorrenza = vietate.search(contenuto)
            if occorrenza:
                riga = contenuto.count("\n", 0, occorrenza.start()) + 1
                errori.append(f"{nome_relativo(file)}:{riga}: termine vietato «{occorrenza[0]}»")


def main():
    errori = []
    verifica_manifesti(errori)
    cartella_skill = PLUGIN / "skills"
    skill_presenti = {file.parent.name for file in cartella_skill.glob("*/SKILL.md") if file.is_file()}
    for nome in sorted(SKILL_ATTESE - skill_presenti):
        errori.append(f"manca la skill {nome} (SKILL.md)")
    for nome in sorted(skill_presenti - SKILL_ATTESE):
        errori.append(f"skill fuori perimetro: {nome}")
    try:
        blocchi = {nome: genera_blocco(nome) for nome in skill_presenti}
    except (OSError, ValueError) as errore:
        errori.append(f"Regole comuni: {errore}")
        blocchi = {}
    for nome in sorted(skill_presenti):
        verifica_skill(cartella_skill / nome / "SKILL.md", blocchi.get(nome), errori)
    verifica_regole_essenziali(errori)
    verifica_perimetro(errori)
    for risorsa in (
        "riferimenti/specifiche-grafica.md",
        "skills/redazione/references/profili.json",
    ):
        if not (PLUGIN / risorsa).is_file():
            errori.append(f"risorsa grafica assente: {risorsa}")
    for file in sorted((RADICE / "plugins").rglob("*.py")):
        errori.append(f"programma Python incluso nei plugin: {nome_relativo(file)}")
    verifica_parole(errori)
    if errori:
        for errore in errori:
            print(errore, file=sys.stderr)
        return 1
    print("tutto a posto")
    return 0


if __name__ == "__main__":
    sys.exit(main())
