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
| `01 Fonti` | Documenti di riferimento, testi puliti ed elenchi versionati delle slide del relatore. Mantenere slide, video, trascrizioni e appunti originali nelle posizioni di partenza con gli accessi già stabiliti. |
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

Dopo l’approvazione dello staff, consegnare una cartella versionata per lezione, per esempio `04 Archivio/M01-L02-v02`. Copiare le versioni approvate del PowerPoint e del copione Word, conservandone il contenuto. Aggiungere un documento Word di una pagina intitolato «Come proseguire su Presenta». Indicare codice, versione e durata stimata della videolezione, includendo il parlato delle scene scelte e le pause previste. Indicare il nome e l’identificativo della posizione dell’avatar e i numeri nel PowerPoint delle scene scelte. Elencare le slide di Prova con pausa, indicando per ciascuna il numero nel PowerPoint e i secondi di pausa stabiliti nella scaletta approvata. Presentare la nota come guida al percorso manuale per chi prosegue senza il connettore Presenta. Se il PowerPoint è già stato importato con il connettore, indicare di aprire il progetto esistente e partire dal punto 2.

1. Caricare il PowerPoint della cartella in Presenta.
2. Usare il parlato approvato delle note e lasciare disattivata la rigenerazione automatica. Controllare il testo per slide e, se serve, incollare il parlato dal blocco corrispondente del copione, anche nelle scene già presenti nel PowerPoint.
3. Impostare in Presenta le pause elencate, se previste.
4. Scegliere avatar e voce in Presenta se sono ancora da impostare. Nell’editor verificare la posizione concordata e «Avatar a tutto schermo» sulle slide di scena elencate. Impostarle a mano se mancano. Per cambiare la posizione su una singola slide, usare l’editor di Presenta. Creare le domande in Presenta.

Condividere con lo staff il link alla cartella e registrarlo in `stato-corso`. Se la consegna si interrompe, completare i file mancanti nella stessa cartella, verificando le versioni esatte prima di segnarla come consegnata. Se il connettore è in sola lettura, fornire i tre file scaricabili indicando nome e destinazione della cartella. Annotare la consegna in Drive dopo che lo staff conferma il salvataggio dei file e indica il collegamento.

### Creare il progetto in Presenta

Avviare questo passo di `redazione` dopo l’approvazione e la consegna della lezione e solo con un sì esplicito dello staff alla creazione del progetto. Se lo staff preferisce proseguire a mano, rimandare a «Come proseguire su Presenta».

1. Verificare la disponibilità degli strumenti Presenta `elenca_formati`, `elenca_avatar`, `elenca_voci`, `prepara_progetto` e `stato_progetto`. Se mancano, dire «In Claude, vai in Impostazioni → Connettori → Aggiungi connettore personalizzato e usa l’indirizzo fornito da IRIDIA». Rimandare alla nota di consegna per il percorso manuale.
2. Chiamare `elenca_formati` ed `elenca_avatar`. Mostrare allo staff i formati, gli avatar e le opzioni in `durate_minuti`. Proporre la stima del copione in minuti se coincide con una durata disponibile. Altrimenti indicare le opzioni più vicine, mantenendo la stima nel copione. Nel ricalco, rispettare la durata e l’unità della presentazione approvata anche se il valore indicato nel connettore è diverso. Per cercare altri avatar usare `ricerca` o passare `prossimo_offset` come `offset` per ottenere la pagina seguente.
3. Dopo la scelta dell’avatar, chiamare `elenca_voci` con `avatar_id` per un avatar di galleria o `photo_avatar_look_id` per un look da foto, passando `heygen_api_version` come restituito da `elenca_avatar`. Mostrare le voci compatibili e usare solo formato, durata, avatar e voce confermati dallo staff, anche quando il catalogo offre una sola opzione.
4. Chiamare `prepara_progetto` con i dati seguenti. Usare solo contenuti della lezione privi di dati personali. Se occorre correggere titolo, copione o PowerPoint prima di inviarli, ottenere l’approvazione della nuova versione e consegnarla prima di riprendere.
   - Impostare `nome` al titolo della videolezione e passare `formato`, `durata_obiettivo_minuti`, gli stessi riferimenti all’avatar usati per `elenca_voci` e `voce_id` della voce scelta.
   - Passare sempre `profilo_narrazione` con `destinatari` dal programma approvato o dal registro. Se mancano in entrambi, chiederli allo staff prima di creare il progetto, così Presenta non usa «Professionisti aziendali». Passare gli altri campi del profilo solo se scelti dallo staff.
   - Passare `posizione_avatar` con l’identificativo scelto per la lezione. Per i cerchi usare gli identificativi della tabella «Scelte per l’avatar» in «Slide e infografiche» anche quando si riprende una scelta da un registro precedente. Se lo strumento disponibile non accetta il parametro o il valore scelto, creare il progetto senza quel campo e dire allo staff di impostare a mano la posizione scelta nell’editor.
   - In `slide` inviare un elemento per ogni slide del PowerPoint approvato, in ordine, con `numero` a partire da 1, `titolo` della slide e `parlato` copiato dal corrispondente blocco approvato del copione. Per una slide priva di titolo usare «Slide N». Usare `parlato: ""` per la copertina e le eventuali altre slide senza parlato. Inviare solo testo destinato alla lettura.
   - Per ogni slide di scena scelta, inviare il suo parlato e aggiungere alla sua voce in `slide` il campo `scena: "avatar_intero"`. Se lo strumento non accetta quel campo, inviare comunque la slide con il parlato e dire allo staff di scegliere «Avatar a tutto schermo» nell’editor sulle slide indicate per numero.
5. Mostrare `link_caricamento` e chiedere allo staff di aprirlo e caricare il PowerPoint `.pptx` della consegna, identificato per nome e versione, con le note che contengono solo il parlato approvato. Usare il `project_id` ricevuto per le verifiche successive sullo stesso progetto.
6. Dopo il caricamento chiamare `stato_progetto(project_id)`.
   - Con `in_attesa`, riproporre il link di caricamento.
   - Con `errori`, spiegare il campo `errore` in parole semplici e indicare come riprovare dal link del progetto.
   - Solo con `importato`, confermare l’importazione, riportare gli `avvisi` con il numero delle slide e indicare quali controllare quando il parlato differisce dal copione. Per gli avvisi di parlato assente, indicare se il silenzio è previsto, come in copertina. Mostrare `link_editor` e dire «Il progetto è pronto in Presenta, da qui si prosegue a mano (controllo testo, domande, video)». Rimandare alla nota per le pause e ricordare le eventuali impostazioni da completare nell’editor.

Per un errore 401 o un’autorizzazione scaduta o revocata, dire «Ricollega Presenta dalle impostazioni dei connettori» e riprendere dal progetto esistente se è già stato creato. Se l’esito di `prepara_progetto` è incerto, chiedere allo staff di verificare in Presenta se è già stato creato prima di ripetere la chiamata. Usare solo i cinque strumenti indicati e limitare le risposte sul connettore alle scelte del wizard, al caricamento e all’esito dell’importazione. Audio e video spettano allo staff nell’editor.
