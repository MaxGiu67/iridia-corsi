# Cartella del corso su Google Drive

Sul Drive del cliente salvare i materiali del corso nelle rispettive cartelle, il registro `stato-corso` e i file di `00 Modelli` concordati con lo staff. Conservare il tema del cliente in `00 Modelli/tema.md` nella cartella Drive che raccoglie i corsi.

Lavorare solo nello spazio di lavoro della sessione di Claude. Tenere lì le copie di lavoro dei materiali del cliente, gli estratti, i PDF intermedi e le immagini di anteprima. Mostrare le anteprime in chat. Non creare file o cartelle di servizio nel Drive del cliente. A fine consegna, appena i file da consegnare sono disponibili allo staff, cancellare dallo spazio della sessione soltanto le copie temporanee dei materiali del cliente e i loro derivati di lavoro. Conservare i file finali scaricabili e lasciare intatti tutti i file su Drive. Se un’operazione è bloccata, descrivere in una frase l’effetto sul lavoro e chiedere allo staff il file o l’accesso necessario.

```text
[Titolo del corso]
├── 01 Fonti
├── 02 Lavoro
├── 04 Archivio
│   └── M01-L02-v02
└── stato-corso
```

| Posizione | Contenuto |
| --- | --- |
| `01 Fonti` | Documenti di riferimento e testi puliti versionati. Mantenere video, trascrizioni e appunti originali nelle posizioni di partenza con gli accessi già stabiliti. |
| `02 Lavoro` | Documento unico di programma e syllabus, scalette, copioni e PowerPoint in preparazione o in attesa di approvazione. Raggruppare per modulo e lezione se utile. |
| `04 Archivio` | Cartelle versionate delle lezioni approvate. Conservare le versioni precedenti con il relativo stato nel registro. |
| `stato-corso` | Registro alla radice con fonti, fasi, approvazioni e collegamenti. Tenere qui anche le revisioni datate se occorre creare un nuovo file. |

Usare nomi che mostrino l’ambito, il tipo di materiale e la versione, per esempio `M01-L02-slide-v02.pptx` o `F03-L02-fonte-pulita-v02.md`. Salvare e consegnare programma e syllabus sempre in un unico file Word, `<codice>-programma-e-syllabus-v0n.docx`, con il codice del corso e la versione. Usare Word (`.docx`) anche per scalette e copioni. Assegnare una nuova versione anche alle correzioni ricevute dallo staff e conservare i collegamenti alle versioni registrate.

Se il connettore è in sola lettura, fornire i file scaricabili indicando per ciascuno la cartella di destinazione. Prima di usare un file in una fase successiva, verificare dal collegamento Drive o dalla conferma dello staff che il nome e la versione salvati corrispondano a quelli registrati.

## Strumenti nell’app Claude

Usare il connettore Google Drive per ottenere i file di origine. Se il connettore restituisce soltanto un estratto e occorre leggere la struttura del file originale, chiedere allo staff di allegarlo in chat. Usare la funzione di creazione e modifica dei file nell’app Claude e le skill integrate disponibili nella sessione.

- **Word (`.docx`)** · Usare `docx` per leggere il testo, le tabelle e le intestazioni dei file ricevuti e per creare o aggiornare i documenti Word. Riaprire il file salvato con la stessa skill e verificarne sezioni, testo e tabelle.
- **PowerPoint (`.pptx`)** · Usare `pptx` per leggere le slide, i modelli e le note del relatore e per creare o aggiornare il PowerPoint. Riaprire il file salvato con la stessa skill per verificare ordine, testo e note. Usare le anteprime disponibili nella sessione per il controllo visivo.

Usare solo gli strumenti e le librerie già disponibili nella sessione, senza installazioni. Evitare comandi di sistema superflui e saltare `pandoc`, `npm install`, `jq`, `sips` e `fc-list`. Se manca una funzione necessaria, indicare il controllo che resta da fare e chiedere, se utile, un allegato o un’anteprima leggibile.

## Consegna della lezione

Dopo l’approvazione dello staff, consegnare una cartella versionata per lezione, per esempio `04 Archivio/M01-L02-v02`. Copiare le versioni approvate del PowerPoint e del copione Word, conservandone il contenuto. Aggiungere un documento Word di una pagina intitolato «Come proseguire su Presenta». Indicare codice, versione e durata stimata della videolezione, includendo il parlato di «Benvenuto» e «Conclusione» e le pause previste. Elencare le slide di Prova con pausa, indicando per ciascuna il numero nel PowerPoint e i secondi di pausa stabiliti nella scaletta approvata. Riportare queste istruzioni.

1. Caricare il PowerPoint della cartella in Presenta.
2. «Non usare la rigenerazione automatica del parlato: il testo approvato è nelle note». Controllare il testo per slide e, se serve, incollare il parlato dal blocco corrispondente del copione. Completare «Benvenuto» e «Conclusione» con i rispettivi blocchi del copione.
3. Impostare in Presenta le pause elencate, se previste.
4. Scegliere avatar e voce in Presenta. Creare le domande in Presenta.

Condividere con lo staff il link alla cartella e registrarlo in `stato-corso`. Se la consegna si interrompe, completare i file mancanti nella stessa cartella, verificando le versioni esatte prima di segnarla come consegnata. Se il connettore è in sola lettura, fornire i tre file scaricabili indicando nome e destinazione della cartella. Annotare la consegna in Drive dopo che lo staff conferma il salvataggio dei file e indica il collegamento.
