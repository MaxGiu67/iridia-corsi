# Preparazione corsi

Il plugin accompagna lo staff nella preparazione di un corso online, a partire da PDF e documenti Word oppure da webinar già svolti. In Claude puoi preparare il programma, il syllabus, le dispense, le slide, i copioni per l’avatar e le verifiche. Il file `stato-corso` su Google Drive indica quali versioni sono state approvate e da chi.

La versione 0.1.11 prepara una copia del PowerPoint per Presenta con il solo parlato approvato nelle note. Richiede l’approvazione esplicita dello staff per i nuovi temi e le nuove versioni, ricalcola la durata a ogni correzione e porta al comitato i nuovi rilievi minori emersi dopo la prima correzione. Aggiorna le diciture di stato nei file archiviati e semplifica i messaggi sui blocchi dell’ambiente.

## Installazione

Il comando seguente in Claude Code recupera la versione del catalogo remoto. Per provare le modifiche locali dalla radice del progetto usa `claude --plugin-dir ./plugins/preparazione-corsi` in una nuova sessione.

```text
/plugin install preparazione-corsi --marketplace MaxGiu67/iridia-corsi
```

L’installazione nell’app Claude è ancora da verificare.

### Configurazione nell’app Claude

1. Se il plugin è nel catalogo della tua organizzazione, apri **Personalizza → Plugin** in Claude sul web o nell’app desktop, cerca `preparazione-corsi` e aggiungilo. Se lo staff ti ha fornito lo ZIP del plugin, usa il caricamento dei plugin personalizzati nella stessa sezione. [Guida ai plugin di Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
2. Attiva il connettore Google Drive e verifica di poter accedere alla cartella di lavoro del corso. Abilita l’esecuzione di codice e la creazione di file per ottenere documenti Word e PowerPoint. [Guida a Google Drive](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) · [Guida alla creazione di file](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
3. Tieni a disposizione le fonti. Se il cliente ha un tema, salvalo in `00 Modelli/tema.md` nella cartella Drive che raccoglie i corsi e indica lì il modello PowerPoint quando disponibile. Per ogni lezione di un webinar, indica il video e il relativo documento «Appunti di Gemini». Individua chi approva le attività dello staff e chi approva i contenuti per il comitato scientifico.

Per chi prepara lo ZIP, comprimi il **contenuto** della cartella del plugin. Lo ZIP deve avere `.claude-plugin/plugin.json` e `skills` alla radice. Ogni `SKILL.md` contiene le regole comuni in coda. [Formato del pacchetto](https://platform.claude.com/docs/en/manage-claude/plugins-api)

## Attivazione del profilo editoriale

I temi senza un profilo indicato usano il profilo classico. Per provare l’alternativa in una cartella di prova, aggiungi la riga `| Profilo grafico | editoriale-v1 |` alla tabella di una **nuova versione** del tema. Prima di produrre slide con quel tema, fai approvare allo staff il nome e la versione. Lo staff può chiedere «Prepara la scaletta della lezione. Per ogni passaggio scegli la composizione più chiara per il corsista». Una volta approvata la scaletta usa la normale richiesta di redazione. Il profilo guida il lavoro della skill PowerPoint dell'ambiente. Il docente può concentrarsi sul contenuto.

La materia orienta la presentazione del corso. Il compito del corsista determina la composizione di ogni pagina. Claude applica le regole direttamente nella chat, senza avviare programmi grafici supplementari o chiedere nuovi permessi. La redazione parte dalla scaletta approvata. Il controllo si svolge sul PowerPoint e sulle anteprime. Le utilità di manutenzione sono facoltative e restano fuori dal pacchetto del docente. La normale creazione e ispezione dei file richiede comunque le funzionalità documentali dell’ambiente. La descrizione per chi mantiene il plugin è in `riferimenti/specifiche-grafica.md`. Il tema privato rimane su Drive. L’installazione del solo plugin non modifica i corsi già registrati.

## Primo corso

Nella chat scrivi «Nuovo corso», indica il titolo, la modalità di partenza e la cartella di Drive. Puoi poi chiedere «A che punto siamo?» o «Riprendiamo il corso» anche da una nuova chat, indicando la cartella. Per scegliere una skill nella chat puoi anche aprire il menu **+** o digitare `/`.

Quando il materiale è pronto, Claude ti chiede di approvare una versione precisa. Se sei la persona incaricata, puoi rispondere «Approvo il programma v01 del corso [titolo]. Sono [nome e cognome]». Attendi che Claude ti indichi dove ha registrato l’approvazione. Se la tua configurazione di Drive consente solo la lettura, Claude ti consegna il file da caricare e attende la conferma del salvataggio prima di usare la nuova versione.

## Limiti

- La lettura di un PDF lungo su Drive può fermarsi a 80 pagine. Claude indica quanto ha letto e può chiederti di condividere il resto a capitoli. Per il webinar lavora su una lezione alla volta.
- Claude segnala problemi nelle fonti e nei materiali. La correttezza dei contenuti resta responsabilità del comitato scientifico.
- Lo staff carica la copia del PowerPoint per Presenta e incolla il copione approvato slide per slide, anche nelle scene con avatar «Benvenuto» e «Conclusione» che il portale aggiunge al caricamento. La generazione automatica del parlato riscrive il testo approvato dal comitato.
- Il portale non consente di caricare il JSON delle verifiche. Il JSON è caricato da chi gestisce il collegamento tecnico a Presenta. In alternativa, lo staff inserisce le domande a mano nel portale partendo dalla banca Word.
- Lo staff conferma nel portale la generazione dell’audio di prova e del video, che consumano crediti.

I formati di lavoro sono descritti in [Stato del corso](riferimenti/stato-corso.md), [Cartella del corso](riferimenti/cartella-corso.md), [Regole di scrittura](riferimenti/regole-di-scrittura.md) e [Slide e infografiche](riferimenti/slide-e-infografiche.md).
