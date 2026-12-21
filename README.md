# iridia-corsi

Catalogo di plugin per Claude di IRIDIA S.R.L.

Con la versione 0.5.0, `preparazione-corsi` chiede allo staff il tipo di avatar e le scene a tutto schermo prima di scegliere le composizioni. Propone la fascia laterale e le scene «Benvenuto» e «Conclusione». Chiede il lato della fascia o uno dei quattro angoli del cerchio solo se manca. Le scene scelte entrano nel PowerPoint con il parlato nelle note.

Il plugin ricalca per impostazione predefinita le slide del relatore disponibili su Drive. Prepara una slide nuova per ogni originale incluso, mantenendo ordine, voci didattiche e spiegazioni del webinar. Conserva sulla slide le parole originali quando il testo entra a 20 pt nelle zone libere. L’intero incontro diventa una presentazione anche oltre i 20 minuti. Quando lo staff conferma che le slide mancano, Claude prepara la scaletta dalla trascrizione e dagli eventuali «Appunti di Gemini». Lo staff approva programma con syllabus, scaletta e lezione con copione Word e PowerPoint.

Dopo la consegna della lezione approvata, Claude propone di creare il progetto con il connettore Presenta. Se lo staff conferma, sceglie formato, avatar e voce tra le opzioni disponibili e riceve il link per caricare il PowerPoint. La nota «Come proseguire su Presenta» guida chi importa il file a mano. Dopo l’importazione, lo staff controlla il testo delle slide, crea le domande e si occupa di audio, video e SCORM. [README del plugin](plugins/preparazione-corsi/README.md)

I modelli grafici dei clienti si consegnano a parte. Il profilo `editoriale-v1` usa le tredici composizioni del catalogo, tra cui **Ciclo** e **Flusso con frecce**. Le scalette collegano gli esempi quando il campionario è in `00 Modelli` su Drive.

## Installazione

Il comando seguente in Claude Code recupera la versione del catalogo remoto. Per provare le modifiche locali dalla radice del progetto usa `claude --plugin-dir ./plugins/preparazione-corsi` in una nuova sessione.

```text
/plugin install preparazione-corsi --marketplace MaxGiu67/iridia-corsi
```

L’installazione nell’app Claude è ancora da verificare.

## Manutenzione dei riferimenti

Modifica i documenti comuni in [riferimenti](plugins/preparazione-corsi/riferimenti). Dalla radice del catalogo, rigenera i blocchi in coda agli `SKILL.md` e verificane la corrispondenza con gli originali.

```sh
python3 scripts/sincronizza.py
python3 scripts/verifica.py
```

## Verifica della grafica delle videolezioni

Il profilo `editoriale-v1` usa il confronto diretto con la scaletta e la revisione del file. Le quattro [utilità grafiche facoltative](scripts/grafica/README.md) sono disponibili ai manutentori fuori dal plugin. Per lo ZIP si distribuisce solo il contenuto della cartella del plugin con la licenza del progetto. I dettagli sono nelle [specifiche del modulo grafico](plugins/preparazione-corsi/riferimenti/specifiche-grafica.md). Per le prove usare Python 3.11 e jsonschema da 4.18.

```sh
python3 -B -m unittest discover -s scripts -p 'test_*.py'
claude plugin validate ./plugins/preparazione-corsi --strict
claude plugin validate . --strict
```
