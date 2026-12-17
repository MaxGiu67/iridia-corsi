# Preparazione corsi

Il plugin accompagna lo staff nella preparazione di un corso online, a partire da PDF e documenti Word oppure da webinar già svolti. In Claude puoi preparare il programma, il syllabus, le dispense, le slide, i copioni per l’avatar e le verifiche. Il file `stato-corso` su Google Drive indica quali versioni sono state approvate e da chi.

## Installazione

In Claude Code esegui il comando seguente.

```text
/plugin install preparazione-corsi --marketplace MaxGiu67/iridia-corsi
```

L’installazione nell’app Claude è ancora da verificare.

### Configurazione nell’app Claude

1. Se il plugin è nel catalogo della tua organizzazione, apri **Personalizza → Plugin** in Claude sul web o nell’app desktop, cerca `preparazione-corsi` e aggiungilo. Se lo staff ti ha fornito lo ZIP del plugin, usa il caricamento dei plugin personalizzati nella stessa sezione. [Guida ai plugin di Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
2. Attiva il connettore Google Drive e verifica di poter accedere alla cartella di lavoro del corso. Abilita l’esecuzione di codice e la creazione di file per ottenere documenti Word e PowerPoint. [Guida a Google Drive](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) · [Guida alla creazione di file](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
3. Tieni a disposizione le fonti. Se il cliente ha un tema, salvalo in `00 Modelli/tema.md` nella cartella Drive che raccoglie i corsi e indica lì il modello PowerPoint quando disponibile. Per ogni lezione di un webinar, indica il video e il relativo documento «Appunti di Gemini». Individua chi approva le attività dello staff e chi approva i contenuti per il comitato scientifico.

Per chi prepara lo ZIP, comprimi il **contenuto** della cartella del plugin. Lo ZIP deve avere `.claude-plugin/plugin.json` e `skills` alla radice. Ogni `SKILL.md` contiene le regole comuni in coda. [Formato del pacchetto](https://platform.claude.com/docs/en/manage-claude/plugins-api)

## Primo corso

Nella chat scrivi «Nuovo corso», indica il titolo, la modalità di partenza e la cartella di Drive. Puoi poi chiedere «A che punto siamo?» o «Riprendiamo il corso» anche da una nuova chat, indicando la cartella. Per scegliere una skill nella chat puoi anche aprire il menu **+** o digitare `/`.

Quando il materiale è pronto, Claude ti chiede di approvare una versione precisa. Se sei la persona incaricata, puoi rispondere «Approvo il programma v01 del corso [titolo]. Sono [nome e cognome]». Attendi che Claude ti indichi dove ha registrato l’approvazione. Se la tua configurazione di Drive consente solo la lettura, Claude ti consegna il file da caricare e attende la conferma del salvataggio prima di usare la nuova versione.

## Limiti

- La lettura di un PDF lungo su Drive può fermarsi a 80 pagine. Claude indica quanto ha letto e può chiederti di condividere il resto a capitoli. Per il webinar lavora su una lezione alla volta.
- Claude segnala problemi nelle fonti e nei materiali. La correttezza dei contenuti resta responsabilità del comitato scientifico.
- Lo staff carica il PowerPoint e usa il copione per configurare il parlato su Presenta. Al caricamento, Presenta aggiunge le scene con avatar «Benvenuto» e «Conclusione».
- Il portale non consente di caricare il JSON delle verifiche. Il JSON è caricato da chi gestisce il collegamento tecnico a Presenta. In alternativa, lo staff inserisce le domande a mano nel portale partendo dalla banca Word.
- Lo staff conferma nel portale la generazione dell’audio di prova e del video, che consumano crediti.

I formati di lavoro sono descritti in [Stato del corso](riferimenti/stato-corso.md), [Cartella del corso](riferimenti/cartella-corso.md), [Regole di scrittura](riferimenti/regole-di-scrittura.md) e [Slide e infografiche](riferimenti/slide-e-infografiche.md).
