---
name: redazione
description: Prepara copione Word per l’avatar e PowerPoint da una scaletta approvata. Si usa quando lo staff chiede «crea il PowerPoint», «prepara il copione per l’avatar», «fammi le slide del corso» o «aggiorna la grafica della lezione». Dopo la consegna propone di creare il progetto in Presenta.
---

# Redazione della lezione

1. Leggere `stato-corso`, il programma con il syllabus, la scaletta approvata e le fonti usate dalla lezione. Lavorare su una lezione alla volta. Usare la versione del tema registrata e il relativo modello PowerPoint, se previsto. Se il modello concordato è inaccessibile, chiederlo allo staff. Se la scaletta approvata è priva della colonna «Componente» o delle scelte per l’avatar, riprendere `scalette` per completarla e sottoporla allo staff prima di creare il PowerPoint.
2. Preparare il copione dell’avatar in Word con i blocchi numerati delle slide del PowerPoint. Nel ricalco applicare «Parlato del ricalco» e riportare il numero della slide originale accanto alla fonte della spiegazione. La copertina è senza parlato, come l’eventuale slide di soli contatti. Scrivere un blocco numerato per ciascuna scena scelta. Con «Solo benvenuto» scrivere solo «Benvenuto». Con «Nessuna» omettere entrambi i blocchi. Riservare il saluto iniziale al blocco «Benvenuto» e i saluti finali al blocco «Conclusione» quando previsti. Contare le parole pronunciate anche nelle scene scelte, stimare la durata per blocco e totale a circa 130–140 parole per minuto parlato e confrontarla con la durata approvata. Riportare fonti, indicazioni di regia e punti da verificare fuori dal parlato, seguendo la regola specifica del ricalco per la bibliografia incerta.
3. Creare il PowerPoint di lavoro nella chat con la skill `pptx` di Claude, seguire i tipi di slide previsti nella scaletta approvata e applicare «Livello atteso» e «Dalla scaletta alla verifica del PowerPoint». Applicare soltanto il profilo grafico in uso. Impaginare nello spazio libero secondo «Formato e aree riservate», comprese le regole per la testata con il cerchio in alto. Seguire «Adattare le tredici composizioni alla fascia laterale» per il catalogo editoriale. Costruire le slide di servizio secondo «Scene con l’avatar a tutto schermo». Nel ricalco verificare la capienza del testo originale prima di condensare e riprodurre le strutture secondo «Scaletta di ricalco». Mantenere una slide nuova per ogni originale incluso, anche quando il testo integrale richiede condensazione. Seguire «Scaletta di ricalco» per le eventuali divisioni chieste dallo staff. Inserire il parlato del copione nelle note del relatore delle slide corrispondenti. Lasciare vuote le note delle slide senza parlato.
4. Togliere o rendere generici tutti i dati personali di terzi dal PowerPoint e dal copione. Confrontare i materiali con la scaletta, le fonti e il tema. Controllare obiettivi e durata. Eseguire il controllo finale dei caratteri e delle anteprime secondo «Dalla scaletta alla verifica del PowerPoint». Confrontare il PowerPoint con «Livello atteso», rifare le slide che non lo rispettano e verificarle di nuovo. Applicare «Controlli prima dell’approvazione» al PowerPoint e al copione e correggere i problemi. Togliere le diciture provvisorie come «bozza» e «da approvare» dai due documenti e salvare PowerPoint e copione in `02 Lavoro` con la stessa versione di lezione. Aprire entrambi i file salvati e confrontare parola per parola le note di ogni slide con il parlato del copione. Se si modifica un solo file, mantenere il contenuto dell’altro nella coppia versionata. Ricalcolare la durata quando cambia il testo. Se il parlato necessario a coprire il ricalco cambia la durata approvata, seguirne le regole di revisione del programma. Senza ricalco, proporre tagli se occorre rientrare nella durata approvata.
5. Prima di chiedere l’approvazione, offrire allo staff una revisione indipendente facoltativa in una chat separata. Se la sceglie, sospendere il lavoro nella chat del corso e indicare quali versioni della scaletta, delle fonti, del copione e del PowerPoint la chat di revisione deve consultare in sola lettura. Riprendere il lavoro nella chat del corso quando terminano i controlli e valutare i rilievi restituiti dallo staff. Lo staff può approvare direttamente la lezione.
6. Mostrare entrambi i file, il breve esito del filo logico e la tabella dei controlli. Con la fascia, mostrare l’anteprima con l’area dell’avatar disegnata. Chiedere allo staff una frase esplicita che approvi insieme copione e PowerPoint. Registrare l’approvazione secondo «Approvazioni e versioni» e completare la cartella versionata secondo «Consegna della lezione». Se prima della consegna emerge una differenza tra note e parlato, correggere e sottoporre una nuova versione allo staff.
7. Solo dopo l’approvazione e la consegna del copione e del PowerPoint, chiedere «Vuoi creare il progetto in Presenta?». Attendere un sì esplicito dello staff prima di seguire «Creare il progetto in Presenta».

Per il profilo `editoriale-v1`, lavora nello spazio di lavoro della sessione. Confronta direttamente la scaletta approvata con le slide e verifica numero, ordine, titoli, tipi, fonti e corrispondenza tra attività e composizione. Senza ricalco, escluse le scene con l’avatar a tutto schermo, costruisci e controlla ogni slide con la voce del «Catalogo delle tredici composizioni editoriali» indicata nella scaletta. Nel ricalco usa l’impaginazione prevista per conservare i contenuti originali secondo «Scaletta di ricalco». Non occorre trascrivere la lezione in JSON. Se è disponibile, consulta come testo il solo profilo pertinente in `references/profili.json` per le proprietà lasciate libere dal tema. Usa il catalogo nello SKILL.md e il tema registrato anche se il profilo di materia o l’atlante non è leggibile. Crea il file con `pptx`, controlla i colori e i caratteri effettivi e verifica ogni anteprima.

## Reimpaginare una lezione approvata

Per cambiare avatar o scene, partire dai file approvati e salvare una nuova versione di PowerPoint e copione. Aggiornare la numerazione delle slide e dei blocchi, spostando il parlato tra le note se serve e conservandolo parola per parola. Far approvare allo staff i nuovi messaggi a schermo insieme alla nuova versione.

<!-- inizio regole comuni: generato da scripts/sincronizza.py -->

## Stato del corso

Conservare `stato-corso` alla radice della cartella del corso su Drive come documento leggibile o file Markdown. Leggere il registro più recente quando si apre o si riprende il lavoro.

### Apertura e riallineamento

Usare una sola chat alla volta per corso. Prima di aggiornare il registro rileggere la revisione più recente.

All’apertura o alla ripresa, controllare se le righe sono state aggiornate da più chat. Una revisione ferma a fronte di nuove modifiche o uno storico fuori ordine sono segnali da correggere. Riallineare il registro prima di proseguire. Conservare le righe e le approvazioni valide, riordinare gli eventi dello storico per data e ora in ordine crescente e incrementare di uno la revisione più recente, aggiornandone data, ora e fuso. Salvare la revisione secondo «Approvazioni e versioni». Comunicare allo staff il riallineamento in una frase, per esempio «Ho riordinato lo storico per data e ora e portato il registro alla revisione r004».

### Modello

- **Corso** · Titolo e collegamento alla cartella di Drive
- **Partenza** · `testi` oppure `webinar`
- **Revisione del registro** · Numero progressivo, data e ora con fuso orario
- **Chi approva** · Persone incaricate dallo staff
- **Tema slide in uso** · Nome, file o link Drive, versione e posizione dell’avatar proposta dal tema. Tenere qui anche il modello PowerPoint concordato e, per il profilo editoriale, la materia.
- **Destinatari** · Riprendere i destinatari dal programma con il syllabus approvati.
- **Scelte per l’avatar** · Per ogni lezione registrare l’identificativo della posizione e l’opzione per le scene («Benvenuto e conclusione», «Solo benvenuto» o «Nessuna»). Annotare la conferma nello storico con codice della lezione, data e ora. Per la prossima lezione proporre le ultime scelte confermate nel corso. Conservare quelle delle lezioni precedenti con le rispettive scalette. In lettura interpretare `cerchio-sx` come `cerchio-basso-sx` e `cerchio-dx` come `cerchio-basso-dx`, anche nella posizione proposta dal tema. Nei nuovi aggiornamenti usare gli identificativi della tabella «Scelte per l’avatar» in «Slide e infografiche».

#### Fonti

| Codice | Titolo e versione | File o link | Pagine, sezioni o intervalli letti | Esito e punti da verificare |
| --- | --- | --- | --- | --- |
| F01 | [titolo, v01] | [file o link] | [intervalli esatti] | [integrale o parziale, lacune] |

Assegnare un codice stabile a ogni fonte. Per una versione corretta conservare il codice e aggiungere la nuova versione alla tabella. Per un webinar annotare anche il codice della registrazione `L<n>`, il suo collegamento e la versione. Per ogni lezione da webinar, registrare il modo scelto (`ricalco` o `da trascrizione`) e, per il ricalco, la versione delle slide originali e il collegamento al loro elenco. Se le slide mancano, annotare la richiesta in attesa oppure la conferma dello staff che non le ha. In caso di divisione, registrare per ogni blocco le slide originali che comprende.

#### Avanzamento

| Ambito | Fase | Esito | Ultima approvazione valida per l’ambito | Fonti e versioni | Attività o consegna |
| --- | --- | --- | --- | --- | --- |
| Corso | `programma` | Approvata | [staff, data e ora, file unico di programma e syllabus v01 con link] | F01 v01, F02 v01 | — |
| M01-L01 · [titolo] | `scaletta` | Da approvare | [approvazione del programma con syllabus] | F01 v01 | [link alla scaletta v01] |
| M01-L02 · [titolo] | `lezione` | Approvata | [staff, data e ora, copione e PowerPoint v02 con link] | F02 v01 | [link alla cartella della consegna v02] |

Tenere una riga per il corso e una per ogni lezione, con il codice del modulo nel codice della lezione. Usare le fasi `fonti`, `programma`, `scaletta` e `lezione`. In `fonti` annotare ciò che è disponibile e ciò che manca con esito «In preparazione». Per i materiali usare «In preparazione», «Da approvare», «Approvata» o «Da rifare». Riportare nell’ultima approvazione valida la fase, chi ha approvato, quando e quali file e versioni. Registrare le fonti effettivamente usate e i punti in sospeso. Dopo l’approvazione della lezione, annotare il link alla consegna appena disponibile.

#### Storico

| Data e ora | Ambito e fase | Evento | Persona | File e versione | Nota |
| --- | --- | --- | --- | --- | --- |
| [data e ora] | [corso o lezione e fase] | [approvazione, correzione, riapertura o consegna] | [nome e cognome] | [file o cartella e versione] | [eventuale motivazione] |

### Approvazioni e versioni

1. **Programma con syllabus, scaletta, lezione.** Chiedere una frase esplicita dello staff per ciascuna approvazione, indicando ambito e versioni dei file. Il programma e il syllabus si approvano insieme sullo stesso documento Word. Per ogni lezione, partire dal programma con syllabus approvati per fare la scaletta, poi dalla scaletta approvata per preparare copione e PowerPoint. Approvare insieme copione e PowerPoint della lezione. Le fonti si inventariano e si chiariscono con lo staff durante la preparazione.
2. Proporre la frase da scrivere, per esempio «Approvo il programma con syllabus [versione] del corso [titolo]», «Approvo la scaletta [versione] di [codice lezione]» o «Approvo la lezione [codice], copione e PowerPoint [versione]». Mostrare prima i file cui si riferisce la frase. Identificare lo staff dall’elenco «Chi approva» e chiedere nome e cognome o ambito se sono incerti. Una richiesta di modifica lascia la versione in preparazione. Registrare nome e cognome, data e ora, file e versione nello stato e nello storico prima di proseguire.
3. Riusare i materiali esistenti dopo aver individuato nello storico o con lo staff i file e le versioni esatte. Se la conferma per l’insieme dei file richiesti è incompleta o dubbia, chiederla allo staff per intero. Se un registro precedente usa altre fasi o colonne, ricostruire l’avanzamento dalle approvazioni valide per programma con syllabus, scaletta e lezione. Per le versioni precedenti con programma e syllabus in file separati, identificare tutti i file approvati che coprono i moduli e riunirli nel documento Word unico per la prossima consegna. Per una nuova proposta, chiedere l’approvazione sul file unico. Prima di riconoscere una lezione come approvata, verificare che entrambi i file siano identificati e che le note del PowerPoint rispettino «Note del PowerPoint». Conservare la revisione precedente come storico consultabile.
4. Quando cambia una fonte, registrare la nuova versione e individuare le lezioni che usano quella superata. Riportarle alla fase più bassa fra quella corrente e `lezione`, con esito «Da rifare» se la lezione va riscritta. Se la scaletta approvata cita passi della versione superata, riaprire anche la scaletta. Una lezione resta alla prima fase da completare. Se cambiano titoli, obiettivi o durate approvati, sottoporre anche la nuova versione del programma con syllabus. Per ogni modifica conservare le vecchie versioni, indicare nello storico quali approvazioni e consegne sono superate e aggiornare l’ultima approvazione valida.
5. Se Claude può scrivere su Drive, aggiornare il registro. In sola lettura consegnare un nuovo file come `stato-corso-20261218-153000-r003.md`, con data, ora e revisione progressiva, e chiedere allo staff di salvarlo nella cartella e confermarlo. Usare la revisione più recente verificata prima di avanzare. Se due copie divergono, chiedere allo staff quale adottare.

## Cartella del corso su Google Drive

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

### Strumenti nell’app Claude

Usare il connettore Google Drive per ottenere i file di origine. Se il connettore restituisce soltanto un estratto e occorre leggere la struttura del file originale, chiedere allo staff di allegarlo in chat. Usare la funzione di creazione e modifica dei file nell’app Claude e le skill integrate disponibili nella sessione.

- **Word (`.docx`)** · Usare `docx` per leggere il testo, le tabelle e le intestazioni dei file ricevuti e per creare o aggiornare i documenti Word. Riaprire il file salvato con la stessa skill e verificarne sezioni, testo e tabelle.
- **PowerPoint (`.pptx`)** · Usare `pptx` per leggere le slide, i modelli e le note del relatore e per creare o aggiornare il PowerPoint. Riaprire il file salvato con la stessa skill per verificare ordine, testo e note. Usare le anteprime disponibili nella sessione per il controllo visivo.

Usare solo gli strumenti e le librerie già disponibili nella sessione, senza installazioni. Evitare comandi di sistema superflui e saltare `pandoc`, `npm install`, `jq`, `sips` e `fc-list`. Se manca una funzione necessaria, indicare il controllo che resta da fare e chiedere, se utile, un allegato o un’anteprima leggibile.

### Consegna della lezione

Dopo l’approvazione dello staff, consegnare una cartella versionata per lezione, per esempio `04 Archivio/M01-L02-v02`. Copiare le versioni approvate del PowerPoint e del copione Word, conservandone il contenuto. Aggiungere un documento Word di una pagina intitolato «Come proseguire su Presenta». Indicare codice, versione e durata stimata della videolezione, includendo il parlato delle scene scelte e le pause previste. Indicare il nome e l’identificativo della posizione dell’avatar e i numeri nel PowerPoint delle scene scelte. Elencare le slide di Prova con pausa, indicando per ciascuna il numero nel PowerPoint e i secondi di pausa stabiliti nella scaletta approvata. Presentare la nota come guida al percorso manuale per chi prosegue senza il connettore Presenta. Se il PowerPoint è già stato importato con il connettore, indicare di aprire il progetto esistente e partire dal punto 2.

1. Caricare il PowerPoint della cartella in Presenta.
2. Usare il parlato approvato delle note e lasciare disattivata la rigenerazione automatica. Controllare il testo per slide e, se serve, incollare il parlato dal blocco corrispondente del copione, anche nelle scene già presenti nel PowerPoint.
3. Impostare in Presenta le pause elencate, se previste.
4. Scegliere avatar e voce in Presenta se sono ancora da impostare. Nell’editor verificare la posizione concordata e «Avatar a tutto schermo» sulle slide di scena elencate. Impostarle a mano se mancano. Per cambiare la posizione su una singola slide, usare l’editor di Presenta. Creare le domande in Presenta.

Condividere con lo staff il link alla cartella e registrarlo in `stato-corso`. Se la consegna si interrompe, completare i file mancanti nella stessa cartella, verificando le versioni esatte prima di segnarla come consegnata. Se il connettore è in sola lettura, fornire i tre file scaricabili indicando nome e destinazione della cartella. Annotare la consegna in Drive dopo che lo staff conferma il salvataggio dei file e indica il collegamento.

#### Creare il progetto in Presenta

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

## Regole di scrittura

### Lingua e lunghezze

- Scrivere in italiano chiaro e professionale, con termini adatti ai destinatari. Spiegare i termini tecnici al primo uso e scegliere esempi coerenti con il contesto del corso.
- Senza ricalco, prevedere indicativamente una slide con parlato ogni 60–90 secondi di spiegazione. Calcolare a parte il tempo delle eventuali scene «Benvenuto» e «Conclusione» e sommarlo alla durata della videolezione. La copertina e le slide di soli contatti sono senza parlato.
- Nei copioni per l’avatar usare frasi brevi e circa 130–140 parole per minuto parlato. Sciogliere le sigle prima di usarle e trasformare gli elenchi in frasi che suonino naturali a voce. Contare solo il testo pronunciato, tenendo conto del tempo riservato a pause e attività. Posizionare titoli tecnici, riferimenti e indicazioni di regia fuori dal testo letto.

### Fonti e dati personali

- Ancorare ogni affermazione fattuale alla versione e al passo effettivamente consultato. Esempi di rimando sono `[F01 v02, p. 12]`, `[F02 v01, § 3.2]` e `[F03 v01, L2 00:14:32]`. Usare `[L<n> hh:mm:ss]` per i tempi dall’inizio del video riportati nella trascrizione del file video. Se sono disponibili solo gli «Appunti di Gemini», usare il loro orario di riunione con l’etichetta esplicita, per esempio `[L2 riunione 10:42]`. Dichiararlo una sola volta nella fonte pulita e conservare l’etichetta nei materiali che riprendono il rimando. Usare un blocco o un intervallo effettivamente consultato quando manca un istante preciso.
- Stimare la durata della registrazione originale dalla trascrizione e dichiararla come «durata originale stimata». Se la trascrizione è incompleta, indicare il limite dell’intervallo disponibile. Se mancano elementi per una stima, dichiarare la durata non stimabile.
- Nella scaletta e nel copione riportare i riferimenti fuori dal parlato, accanto ai blocchi pertinenti. Nel copione associare anche la fonte di ciascun elemento visivo con contenuto al suo nome o alla sua posizione sulla slide. Distinguere citazioni, parafrasi ed esempi didattici. Se il documento è privo di numeri di pagina, usare sezione e paragrafo o un breve estratto riconoscibile.
- Indicare nel copione, fuori dal parlato, gli apporti della redazione, come «spiegazione redazionale» ed «esempio redazionale». Per le eventuali affermazioni fattuali riportare il relativo riscontro.
- Quando manca un riscontro, scrivere «da verificare» e precisare quale fonte serve. Evitare di inventare valori, norme, autori, riferimenti e passi di una fonte.
- Per ogni affermazione del webinar priva di riscontro, indicare il passaggio, l’istante se disponibile e il tipo di riscontro che servirebbe. Nel ricalco conservare anche norme e opere che compaiono solo sulla slide, citandola come fonte. Senza ricalco, nominare una norma o un’opera solo se il relatore la cita nella trascrizione, con il riferimento al blocco originale. Non aggiungere riferimenti dalla propria conoscenza.
- Lavorare per capitolo o intervallo nei documenti lunghi. Dichiarare gli intervalli effettivamente letti e quelli mancanti. Se il connettore Drive restituisce una lettura parziale di un PDF, chiedere di ricevere a parte l’intervallo mancante prima di usarlo come fonte.
- Togliere o rendere generico ogni dato che identifica una persona diversa dal relatore, compresi nomi di partecipanti, colleghi, alunni o familiari, scuole, enti, luoghi e dettagli che permettono di riconoscerli, email, telefoni, presenze, chat, condizioni di salute e situazioni personali. Negli esempi usare formule come «un’insegnante» o «un bambino di quattro anni». Applicare la regola anche dentro gli interventi del relatore e nelle sue risposte alle domande.
- Conservare i nomi di autori, studiosi e figure pubbliche citati per le loro opere, teorie o posizioni pubbliche, e i riferimenti a norme ed enti istituzionali. Per la bibliografia delle slide ricalcate conservare la dicitura originale quando entra il testo integrale della slide e indicare eventuali dubbi solo nel messaggio allo staff. Nella lavorazione dalla sola trascrizione è ammesso correggere l’ortografia del nome di un autore trascritto male. Segnare la correzione «da confermare» nei materiali che la riportano, fuori dal parlato, e mantenere il rimando alla fonte. Non aggiungere riferimenti o contenuti assenti dalle fonti.
- Omettere nomi di clienti e relatori dai materiali didattici, anche quando appaiono su copertine o nei titoli. Nei webinar usare «relatore» per attribuire gli interventi.

### Note del PowerPoint

Le note di ogni slide contengono solo il parlato di quella slide. Lasciare vuote le note della copertina e delle slide di soli contatti. Tenere fonti, intestazioni, annotazioni redazionali e indicazioni di regia fuori dalle note. Copiare nelle note delle scene scelte il parlato dei blocchi «Benvenuto» e «Conclusione» del copione. Prima della consegna, verificare che le note coincidano parola per parola con il parlato approvato nel copione.

Tenere fuori dalle note anche le pause delle slide di Prova e qualsiasi segnaposto che le rappresenti. Riportare nella nota di consegna «Come proseguire su Presenta» il numero di ciascuna slide con pausa e la durata in secondi.

## Ricalco delle slide del relatore

### Elenco delle slide originali

- Inventariare le slide distinte nell’ordine del file, con numero originale, titolo e tutte le voci didattiche da verificare. Per un PDF usare la posizione della pagina nel file. Conservare file, versione e numeri originali anche dove la numerazione presenta salti.
- Escludere le slide amministrative o di accesso a piattaforme, quelle con dati di partecipanti e i doppioni. Per i doppioni tenere la prima occorrenza didattica ammessa e indicarne il numero nella motivazione. Elencare le esclusioni nella stessa sequenza, riportando solo numero originale e motivo quando titolo o contenuto possono rivelare dati riservati. Credenziali e password non vanno mai riportate in alcun file, nemmeno negli estratti di lavoro.
- Salvare l’elenco versionato in `01 Fonti` e richiamarlo in `stato-corso` e nella scaletta. Se nell’esame del file mancano slide o pagine, chiedere le parti mancanti prima di dichiarare la copertura completa.

### Durata del ricalco

Ricalcare l’intero incontro in un’unica presentazione, anche oltre i 20 minuti. Stimare il tempo dal parlato effettivo. Una durata inferiore a quella del webinar è prevista perché si conserva il contenuto didattico. Dividere la presentazione solo su richiesta dello staff, in blocchi di slide consecutive, mantenendo il numero complessivo e l’ordine delle slide ricalcate e i loro numeri originali. Se cambiano titoli, obiettivi, suddivisione o durate approvate, aggiornare il programma con il syllabus e farlo approvare prima di proseguire.

### Scaletta di ricalco

Rispettare queste priorità nell’ordine indicato. Se il testo integrale non entra, abbreviare solo sulla slide interessata, mantenendo le prime due priorità.

1. Prevedere una slide per ogni slide originale inclusa, nello stesso ordine e con lo stesso titolo. Mai dividere o unire slide di propria iniziativa.
2. Mantenere sulla slide tutte le voci didattiche dell’originale, almeno in forma breve. Conservare numerazione e ordine degli elenchi.
3. Conservare sulla slide il testo didattico originale con le sue parole, correggendo solo i refusi. Applicare la regola anche a definizioni, citazioni, elenchi numerati, norme, riferimenti e frasi didattiche di chiusura.

- Compilare la colonna «Slide del relatore» con il numero originale e tenere distinto il numero nel PowerPoint. Indicare il testo previsto sulla slide e applicare le esclusioni e le regole sui dati personali anche ai titoli.
- Se un originale si intitola «Benvenuto» o «Conclusione», mantenere il titolo nel segnaposto e impostare «Ricalco» come nome della slide nel file PowerPoint. Il nome distingue la slide ricalcata dalla scena con l’avatar a tutto schermo nel precontrollo.
- Applicare lo stile del tema e tenere tutti i testi ad almeno 20 pt. Provare il testo integrale a 20 pt nelle zone libere da avatar e sottotitoli, usando colonne, tabella o riquadri secondo il contenuto e verificando gli a capo e gli ingombri con i caratteri effettivamente scelti per Presenta. Condensare solo se il testo continua a non entrare. Abbreviare il minimo necessario, anche per definizioni, norme e citazioni lunghe. Togliere le virgolette se si riformula una citazione. Usare `[…]` per indicare omissioni in una citazione che conserva le parole originali.
- Per ogni voce abbreviata, riportare il testo completo nel parlato della stessa slide se il relatore la spiega o se la voce è essenziale. Indicare in scaletta quali passaggi vanno nel parlato della stessa slide e perché, con l’impaginazione provata e il problema di spazio riscontrato a 20 pt. Per i dettagli spostati che compaiono solo sulla slide, citare nel copione anche la slide esatta come fonte. Ripetere la prova di ingombro in redazione. Se il testo integrale entra nel PowerPoint, ripristinarlo anche quando la scaletta ne prevedeva la condensazione. Se cambia la distribuzione dei contenuti fra slide e parlato, sottoporre la scaletta aggiornata allo staff prima di usarla.
- Ricostruire moduli, format e tabelle da compilare con le stesse righe, colonne e intestazioni, mantenendo i campi e gli spazi da compilare. Per quelli grandi, affiancare i blocchi in un’unica slide, accorciare le etichette dei campi e ridurre gli spazi da compilare, mantenendoli tutti. Per esempio, un modello con tre colonne e due righe vuote mantiene le tre intestazioni e le due righe vuote, anche se queste sono più basse. Riprodurre gli schemi con le stesse parti, relazioni ed etichette, mantenendo la direzione dei collegamenti. Ricostruire schemi e tabelle con forme ed elementi nativi modificabili. Segnalare allo staff le immagini e le copertine di libri presenti negli originali, indicando il numero della slide, e lasciarle fuori dal PowerPoint.
- Dividere una singola slide solo su richiesta esplicita dello staff. Nella scaletta prevedere una slide per originale incluso. Per le slide più fitte, si può accennare alla possibilità di dividerle in una sola riga. Se lo staff chiede la divisione, documentare la variante indicando il numero originale e le slide nuove che gli corrispondono.
- Usare la copertina originale se è di sola apertura, applicando il controllo del filo logico se è fuori posizione. Se manca una copertina di apertura, anteporre una copertina di servizio della lezione e indicare «—» nella colonna «Slide del relatore». Contarla a parte dalle slide ricalcate. In una divisione per blocchi lasciare la copertina in apertura del primo blocco e proseguire con le slide consecutive nei blocchi successivi. Inserire le scene scelte «Benvenuto» e «Conclusione» nel PowerPoint come slide di servizio. Mettere «Benvenuto» subito dopo la copertina, o all’inizio se manca, e «Conclusione» per ultima, dopo l’eventuale slide di contatti. Numerarle con le altre slide e indicare «—» nella colonna «Slide del relatore».
- Riprodurre i riferimenti bibliografici incerti come sono scritti nella slide quando il testo integrale entra. Se occorre abbreviarli, mantenere riconoscibile la fonte. Scrivere «da confermare» solo nel messaggio allo staff, con il numero della slide originale e il riferimento interessato.

### Parlato del ricalco

- Per ogni slide didattica usare ciò che il relatore dice su quella slide. Individuare il passo per contenuto e ordine della spiegazione. Senza tempi usare il numero del blocco o un altro punto riconoscibile della trascrizione, numerando i blocchi della fonte pulita nell’ordine originale se serve. Annotare nel copione, fuori dal parlato, versione della fonte, posizione del passo e numero originale della slide.
- Escludere dal parlato domande dei corsisti, pause del webinar, logistica, dati personali e casi reali. Conservare le spiegazioni didattiche del relatore nelle risposte quando pertinenti alla slide e separabili da dati o vicende personali. Stimare la durata sul testo rimanente.
- Se dal tratto consultato risulta che il relatore non dice nulla di didattico su una slide, spiegare solo ciò che è scritto sulla slide originale, includendo il testo completo delle voci essenziali abbreviate nella nuova. Citare la slide come fonte nel copione e segnalare l’origine del parlato allo staff nella tabella in chat. Una lacuna nella trascrizione richiede di recuperare o chiarire il passo prima di confermare l’allineamento.

### Controlli prima dell’approvazione

1. **Filo logico, anche senza ricalco.** Leggere i titoli nell’ordine di presentazione. Mettere la copertina per prima, verificare che ogni slide segua dalla precedente, che ogni concetto sia introdotto prima dell’uso e che le spiegazioni non si ripetano. Correggere titoli, sequenza e transizioni dove il modo scelto lo consente. Nel ricalco correggere con passaggi supportati dalle fonti e proporre allo staff qualsiasi spostamento rispetto all’ordine originale. Attendere la conferma prima di applicarlo, poi ripetere il controllo.
2. **Allineamento del ricalco.** In scaletta confrontare i contenuti previsti e il passo del parlato con le fonti. In redazione ripetere il confronto sul PowerPoint, sul copione effettivo e sulle note.
   - Verificare che «slide del relatore incluse = slide ricalcate» e che ciascuna originale inclusa corrisponda a una sola slide nuova. Contare a parte l’eventuale copertina di servizio e le scene scelte. Contare la copertina originale se inclusa e, quando la presentazione è in più blocchi, sommare le slide di tutti i blocchi. Correggere ogni scostamento prima di chiedere l’approvazione, anche se i totali coincidono ma una slide è stata divisa o unita. Se lo staff ha chiesto di dividere una singola slide, verificare che l’aumento corrisponda esattamente alle divisioni richieste e correggere ogni altro scostamento.
   - Confrontare, per ogni slide ricalcata, tutto il parlato con il titolo, il contenuto e il relativo passo citato. Per le scene scelte confrontare slide e note con la scaletta e il copione. Verificare sull’originale i passaggi del parlato tratti dal solo testo della slide.
   - Per ogni voce didattica dell’originale registrare se è presente sulla slide, se è passata nel parlato o se è assente. Verificare che ogni voce sia visibile almeno in forma breve, con le parole originali quando il testo entra per intero. Per una voce abbreviata, verificare che il parlato della stessa slide riporti il testo completo se il relatore la spiega o se la voce è essenziale. Registrare ciò che resta visibile e ciò che passa nel parlato. Verificare che ogni spostamento nel parlato sia motivato in scaletta dalla prova di ingombro a 20 pt. Controllare la struttura, le intestazioni e gli spazi da compilare di moduli e tabelle, oltre alle parti, alle relazioni e alle etichette degli schemi.
   - Ripristinare sulla slide ogni voce assente, anche se citata nel parlato. Reintegrare il testo spostato senza motivo e correggere ogni scambio di fonte o di parlato prima di chiedere l’approvazione, poi ripetere il controllo. Se per correggere serve cambiare una scaletta approvata, sottoporre la versione aggiornata allo staff prima di usarla.

Nel messaggio allo staff usare la tabella qui sotto, una riga per slide nuova. Nel ricalco riportare sopra la tabella il confronto numerico «slide del relatore incluse = slide ricalcate», indicando a parte l’eventuale copertina di servizio e le scene scelte. Per la sola variante richiesta dallo staff, riportare i due totali e motivare lo scarto con le divisioni richieste. Riassumere nella colonna «Contenuti originali» le voci presenti, quelle passate nel parlato e l’esito per le assenti. Se tutte le voci sono presenti per intero, indicare «Presenti: tutte · Nel parlato: nessuno spostamento · Assenti: nessuna». Nelle «Note» riportare l’esito del filo logico, le eventuali voci ripristinate, il motivo di ogni spostamento, il parlato basato solo sul testo della slide e i riferimenti bibliografici da confermare. Per una slide senza parlato usare «Non previsto» nella colonna «Parlato allineato». Per una slide di servizio usare «—» nei campi senza originale. Nel percorso senza ricalco usare «—» nelle colonne «Slide del relatore», «Parlato allineato» e «Contenuti originali».

| Slide del relatore | Slide nuova | Parlato allineato | Contenuti originali | Note |
| --- | --- | --- | --- | --- |
| 4 | 4 | Sì | Presenti: punti 1–5 con numerazione originale, punto 2 abbreviato · Nel parlato: testo completo del punto 2 · Assenti: nessuna | Il testo integrale non entrava a 20 pt su due colonne. |

## Slide e infografiche

Per creare e verificare il PowerPoint, usare la skill `pptx` di Claude disponibile nell’ambiente. Se le indicazioni grafiche della skill differiscono, prevalgono le regole qui sotto.

### Scelte per l’avatar

Prima di scegliere le composizioni, usare le scelte già espresse dallo staff e chiedere solo quelle che mancano. Con una risposta completa come «Cerchio in alto a sinistra e solo benvenuto», passare direttamente alle composizioni. Nel primo messaggio riunire queste due domande, se entrambe servono.

1. «Che tipo di avatar vuoi nelle slide?» Mostrare «Fascia laterale» (consigliata), «Riquadro in alto a destra» e «Cerchio».
2. «Vuoi le scene con l'avatar a tutto schermo?» Proporre «Benvenuto e conclusione» (consigliata), «Solo benvenuto» e «Nessuna».

Se c’è già una posizione nel registro o nel tema, proporre quella del registro o, in mancanza, quella del tema in uso, dicendo che si può cambiare. Il Neutro propone «Fascia a destra».

Dopo la risposta, chiedere «Da che parte?» solo se manca il lato della fascia o l’angolo del cerchio. Per la fascia offrire «Destra» e «Sinistra», consigliando la destra. Per il cerchio offrire «In alto a sinistra», «In alto a destra» (consigliata), «In basso a sinistra» e «In basso a destra». Se la posizione proposta dal registro o dal tema è del tipo scelto, proporre il suo lato o angolo. Il riquadro ha già la sua posizione. Se lo staff indica tipo e posizione insieme, per esempio «Cerchio in alto a sinistra», usare direttamente quella posizione.

| Identificativo | Nome per lo staff |
| --- | --- |
| `fascia-destra` | Fascia a destra |
| `fascia-sinistra` | Fascia a sinistra |
| `rettangolo` | Riquadro in alto a destra |
| `cerchio-basso-sx` | Cerchio in basso a sinistra |
| `cerchio-basso-dx` | Cerchio in basso a destra |
| `cerchio-alto-sx` | Cerchio in alto a sinistra |
| `cerchio-alto-dx` | Cerchio in alto a destra |

Nelle lezioni successive dello stesso corso, se posizione e scene sono già registrate e lo staff deve ancora scegliere entrambe, proporle insieme in una sola domanda di conferma e dire che si possono cambiare. Nei registri precedenti i vecchi identificativi si leggono come indicato in «Stato del corso». Definire posizione e scene prima di scegliere le composizioni. Riportarle nella scaletta da approvare e registrarle in `stato-corso`. Usare una sola posizione per tutta la lezione. Per cambiare la posizione su una singola slide, usare l’editor di Presenta. La scelta della lezione prevale sulla posizione proposta dal tema.

### Formato e aree riservate

- Impostare il PowerPoint in formato 16:9, 13,333 × 7,5 pollici, e riservare la zona avatar scelta per la lezione. Per «Benvenuto» e «Conclusione» seguire «Scene con l’avatar a tutto schermo».
- A 1920×1080 ogni fascia laterale è larga 480 px (25%) e alta tutta la slide. La fascia destra va da x=1440 a x=1920, la sinistra da x=0 a x=480. Lasciare 24 px di margine verso il contenuto. Con `fascia-destra` ogni oggetto con contenuto deve finire a x ≤ 1416 px (9,833 pollici). Con `fascia-sinistra` deve partire da x ≥ 504 px (3,500 pollici). Includere nel controllo titolo, logo, tabelle ed elementi ereditati dal modello. Lasciare di norma solo il fondo nella fascia e nel margine. Mostrare l’area dell’avatar disegnata solo nell’anteprima per lo staff.
- Con qualsiasi posizione, la copertina e le slide senza parlato usano tutta la larghezza. Presenta non mostra l’avatar sulle slide mute. Indicare «Copertina» nel nome della slide di apertura nel file PowerPoint.
- A 1920×1080 l’avatar circolare ha un diametro di 250 px. Riservare il rettangolo che contiene il cerchio nell’angolo scelto, con il cerchio a 30 px dal bordo laterale e a 50 px dal bordo alto o basso. Lasciare 24 px di margine attorno al rettangolo.
- Con il cerchio in alto a sinistra, spostare logo, etichetta e titolo a destra dell’area riservata e del margine, da x ≥ 304 px. Con il cerchio in alto a destra, far finire il titolo prima dell’area riservata e del margine, a x ≤ 1616 px. Adattare anche gli elementi ereditati dal modello.
- Per l’avatar rettangolare riservare in alto a destra il 25% della larghezza della slide (480 px). Usare l’altezza indicata nel tema o, se assente, 360 px (rapporto 4:3).
- A 1920×1080 lasciare la zona avatar e la fascia inferiore di 120 px per i sottotitoli libere da testo ed elementi importanti. Applicare entrambe le riserve quando le aree si intersecano.

### Scene con l’avatar a tutto schermo

- Creare solo le scene scelte come slide del PowerPoint. Mettere «Benvenuto» subito dopo la copertina, o all’inizio se manca. Mettere «Conclusione» per ultima, dopo l’eventuale slide di contatti. Numerarle nella sequenza del PowerPoint. Se il ricalco è diviso in più blocchi della stessa lezione, inserire il benvenuto nel primo PowerPoint e la conclusione nell’ultimo.
- Usare un segnaposto di titolo con il testo «Benvenuto» o «Conclusione» a 40 pt su una sola riga, con spaziatura normale tra i caratteri. Mettere titolo e messaggio a schermo in un’unica colonna da x=48 a x=480 px, sopra i 120 px per i sottotitoli. Usare almeno 20 pt e al massimo 12 parole per il messaggio. Per «Benvenuto» usare il titolo breve della lezione. Per «Conclusione» riprendere dal parlato il compito o il punto chiave.
- Usare un fondo pieno nello stile e nei colori del tema, con elementi decorativi nativi e il logo, se disponibile. Tenere logo e decorazioni ai lati. Lasciare libera per l’avatar l’area centrale da x=504 a x=1416 px per tutta l’altezza a 1920×1080. Per queste scene valgono la riserva centrale e l’impaginazione di questa sezione.
- Copiare nelle note, parola per parola, il parlato del blocco corrispondente del copione. Nel ricalco contare le scene a parte come slide di servizio.

### Tipografia, spazio e composizione

| Ruolo | Dimensione |
| --- | --- |
| Titolo di copertina | 72–96 pt |
| Titolo di sezione | 54–72 pt |
| Titolo di slide | 44–54 pt |
| Corpo grande | 32–36 pt |
| Corpo | 24–28 pt |

- Tenere tutti i testi ad almeno 20 pt, comprese didascalie ed etichette. Usare al massimo due famiglie di caratteri e quattro dimensioni per lezione, esclusi i 40 pt del titolo delle scene. Riutilizzare la stessa dimensione per più ruoli quando gli intervalli lo consentono. Usare un’interlinea da 1,1 a 1,5.
- A 1920×1080 prevedere margini di 100–120 px, 60–80 px sotto il titolo, 40–60 px tra sezioni e 20–30 px di spazio interno agli elementi. Fanno eccezione la colonna delle scene da x=48 px e il bordo verso la fascia a x=1416 px a destra o x=504 px a sinistra. Adattare le spaziature alla composizione rispettando le aree riservate.
- Senza ricalco, sviluppare una sola idea per slide e usare al massimo sei righe di corpo, contando gli a capo effettivi. Accorciare il testo o distribuirlo su più slide nella scaletta mantenendo la durata approvata. Se la scaletta è già approvata, sottoporre la nuova versione allo staff prima di usarla.
- Usare un contrasto di almeno 4,5:1 rispetto al fondo effettivo e il colore d’accento solo per evidenziare. Accompagnare il colore con una parola, un simbolo o una forma quando comunica un significato.
- Variare il tipo di slide secondo l’obiettivo didattico. Evitare immagini scaricate. In questa versione non si generano illustrazioni. Per rappresentare relazioni o dati, costruire schemi con forme native basati sulle fonti.

#### Caratteri per Presenta

- Nei PowerPoint destinati a Presenta usare solo Calibri, Cambria, Arial, Times New Roman e Courier New. La conversione avviene sul server di Presenta. Applicare l’elenco anche se il carattere originale è installato nella sessione di Claude. Non chiedere allo staff di installare caratteri.
- Se un carattere del tema è fuori elenco, usare per quel ruolo la riserva indicata dal tema. Se la riserva manca o è fuori elenco, usare Calibri. Applicare la stessa scelta a titoli, corpo, tabelle ed etichette, anche quando il carattere è ereditato da uno schema diapositiva, un layout o uno stile. Impostare nel file anche il carattere principale del tema per i titoli e il carattere secondario per il corpo con le famiglie effettivamente scelte. Correggere le altre famiglie fuori elenco presenti nel modello con lo stesso criterio.
- Togliere dal tema PowerPoint le riserve per altri alfabeti. Nell’XML del tema lasciare vuoto l’attributo `typeface` di `a:ea` e `a:cs` e rimuovere le voci `a:font` per alfabeto da `a:majorFont` e `a:minorFont`.
- Applicare il grassetto con l’attributo grassetto della famiglia scelta. Evitare i nomi di famiglia con il peso incorporato, come «… SemiBold».

### Livello atteso

Nel ricalco applicare «Scaletta di ricalco» e adattare la composizione al testo e alla struttura originali. I limiti di righe, parole, blocchi e voci e la regola di una sola idea del catalogo e dei profili si applicano solo senza ricalco. Per il ricalco verificare la capienza del testo originale nelle zone libere a 20 pt e conservare anche elenchi, moduli e schemi. Mantenere sequenza e titoli originali. Applicare gli standard di leggibilità e seguire «Scaletta di ricalco» anche per copertina e bibliografia.

#### Applicare il profilo del tema

Leggere «Profilo grafico» nella versione del tema in uso. Alla prima lezione, se il campo è assente, seguire Regia del corso per chiedere la scelta allo staff. Se il campo è assente o vale `classico`, usare solo «Profilo classico» e «Regole comuni ai profili». Se vale `editoriale-v1`, usare solo «Profilo editoriale» e «Regole comuni ai profili». Se il valore è sconosciuto o incompatibile con un vincolo del modello, segnalare il problema e chiedere allo staff il riferimento corretto prima di produrre. Non retrocedere il registro né sostituire il tema di propria iniziativa. Non cambiare in autonomia il profilo. Se il tema è Neutro v01 usare il profilo classico. Un cambio di profilo è una nuova versione del tema e segue «Tema del cliente».

#### Profilo classico

- Aprire ogni lezione con una copertina su fondo scuro, un titolo grande e un motivo grafico astratto costruito con forme, per esempio cerchi concentrici, punti e linee. Senza ricalco, prevedere almeno una slide su fondo scuro a metà lezione per un’attività o una sintesi. Nel ricalco usare il fondo scuro per un’attività o una sintesi quando già presente a metà lezione.
- Inserire il logo del cliente, quando disponibile, nei layout. Tenerlo piccolo e collocarlo su una targa chiara nei layout scuri, copertina compresa. Accanto al logo, usare un’etichetta di sezione a pillola con simbolo. Mantenerne forma, stile e posizione per tutta la lezione e usare lo stesso testo e simbolo per le slide della stessa sezione. Se il tema è senza logo, mantenere la pillola nella stessa zona.
- Nei contenuti su fondo chiaro usare schede bianche con angoli arrotondati e ombra leggera. Inserire le icone in cerchi pieni colorati e disegnarle con forme native o come PNG con Pillow, mantenendo stile e peso del tratto coerenti. Sotto il titolo delle slide di contenuto, inserire un sottotitolo-chiave in colore primario. Se il primario non raggiunge il contrasto richiesto sul fondo, usare una sua variante che lo raggiunga.
- Rappresentare le sequenze con un nastro di frecce piene a chevron. Mettere i valori delle scale, i numeri e le lettere in grande dentro riquadri. Nei confronti tra esiti positivi e negativi, usare ✓ in un cerchio verde e ✕ in un cerchio rosso, ciascuno accompagnato da una parola che ne chiarisca il significato. Nelle mappe usare un nodo centrale ellittico pieno e collegamenti spessi se il testo entra con un margine visibile.

#### Profilo editoriale

Il docente definisce contenuto e obiettivo. Dopo le «Scelte per l’avatar», scegli la composizione dalla fonte e dal compito del corsista. Mantieni marchio, posizione dell'avatar, colori e griglia per la lezione. Per la tipografia applica «Caratteri per Presenta». Se la scaletta approvata indica già una composizione precisa, rispettala. Prima di cambiarla chiedi la nuova approvazione prevista. Per un tipo generico o una scaletta in preparazione applica la prima regola pertinente nell'ordine del catalogo, dando precedenza all'attività rispetto alla forma dei dati.

**Procedura ordinaria senza programmi ausiliari.** Svolgi direttamente in chat la scelta della materia e della composizione, il confronto con la scaletta e la revisione del PowerPoint. I quattro programmi di supporto grafico sono facoltativi e riservati alla manutenzione. Non cercarli, non provarli e non chiedere permessi per eseguirli. Se una sessione precedente segnala un blocco, continua con queste istruzioni senza ritentare, cambiare percorso o installare dipendenze. Restano necessari gli strumenti autorizzati per creare e ispezionare i documenti.

**Una materia per corso.** Per `editoriale-v1` leggere l’archetipo registrato in «Tema slide in uso». Se manca, determinarlo in Scalette dal titolo del corso e dagli obiettivi, poi dall’indice e dalle prime 2.000 battute della fonte. Registrare codice e motivazione nel primo aggiornamento autorizzato del registro. Se la prima operazione è una redazione con scaletta già approvata, usare le stesse regole prima di comporre. In sola lettura annotare la proposta in chat. Non cambiare materia tra lezioni. Per cambiarla seguire la revisione del tema. Una materia suggerisce gerarchie. Modello, tema, riserve video, scaletta e fonti prevalgono sui suggerimenti della materia.

| Archetipo | Indizio e scelta visiva |
| --- | --- |
| didattica | Scuola, inclusione, progettazione e osservazione. Accostare caso e criterio osservabile. |
| sicurezza | Rischi e prevenzione sul lavoro. Distinguere il rischio dall’azione documentata. |
| normativa | Regole e obblighi. Avvicinare condizione, conseguenza, eccezione e fonte. |
| tecnico | Strumenti digitali. Numerare le operazioni e mostrare il risultato atteso. |
| soft-skills | Comunicazione e relazioni. Affiancare le due formulazioni e mettere in evidenza la differenza. |
| sanita | Igiene e assistenza. Accostare il passaggio al controllo descritto dalla fonte. |
| produzione | Processi e qualità. Ordinare le fasi e rendere visibili i risultati. |
| generale | Materia incerta. Una tesi chiara e un esempio autorizzato. |

Distinguere il tema dal pubblico. Per esempio un corso sul GDPR per insegnanti rientra in `normativa`, una lezione su come osservare la classe in `didattica`. Per ogni slide distinguere il compito dai blocchi che lo compongono. Senza ricalco, usare al massimo tre blocchi fra definizione, attenzione, esempio, ricorda, esercizio, corretto, scorretto e riferimento normativo.

##### Scelta e verifica della composizione

- Scrivi il nome della composizione per ogni slide nella colonna «Componente», seguito da codice, punto da notare e fondo. Per esempio «Domande a confronto · CONFRONTO · parole che orientano la risposta · chiaro». Il codice è per la produzione, non compare sulla slide. Nel ricalco, se serve una composizione fuori catalogo per conservare i contenuti, descrivila nella stessa colonna, per esempio «Elenco numerato a due colonne · chiaro». Su una scaletta già approvata, ricava il nome dal codice o dal tipo quando la corrispondenza è univoca. Annota la scelta accanto ai riferimenti del copione. Se manca la colonna, la scelta è ambigua o occorre cambiare la composizione approvata, segui la procedura di revisione in Redazione.
- Senza ricalco, sviluppa una sola idea per slide, usa la stessa composizione fino a due volte di fila e prevedi a metà lezione una Prova scura o un Riepilogo scuro per un’attività o una sintesi prevista. Mantieni la gerarchia di etichetta piccola maiuscola e frase grande. Escludi schede con ombra e icone nei cerchi. Senza ricalco, escludi gli elenchi puntati. Nel ricalco mantieni gli elenchi della fonte, anche puntati. Usa i numeri per i passi, i filetti per separare le righe e il fondo pieno per il solo elemento da mettere in evidenza.
- Nel ricalco verifica gli ingombri secondo «Scaletta di ricalco» e dividi una slide solo su richiesta dello staff. Senza ricalco, se il testo supera il limite o non entra, accorcia le formulazioni redazionali non vincolate e adatta le misure entro le aree utili, conservando citazioni, eccezioni, alternative, fonti e parlato. Sottoponi allo staff la revisione della scaletta se cambia una composizione approvata o se una slide approvata viene divisa.
- Nel controllo finale verifica che ogni slide corrisponda alla composizione indicata. Confronta la scaletta con il fondo, la struttura degli elementi e la gerarchia. Verifica i limiti di parole e ripetizione del catalogo solo senza ricalco. Controlla a grandezza reale e in una miniatura a un quarto della dimensione, con le riserve video sovrapposte solo nell’anteprima. Verifica che il significato sia leggibile senza il colore e che le prove siano neutre. Riporta in chat i rilievi per slide, con profilo, composizione e motivo. L’assenza di una verifica automatica facoltativa non impedisce di concludere una verifica manuale documentata. Indica allo staff le verifiche ancora da fare.

##### Catalogo delle tredici composizioni editoriali

Usa queste composizioni direttamente dallo SKILL.md, anche quando l’atlante non è disponibile. Le misure sono ricavate dal PowerPoint del campionario in formato 13,333 × 7,5 pollici. I numeri seguono l’ordine delle slide di `Campionario-editoriale-v02.pptx`. `(x, y, l, h)` indica posizione dall’angolo superiore sinistro, larghezza e altezza in pollici. Adatta il riferimento al modello approvato e usa la scala di 72, 46, 26 e 20 pt. Solo senza ricalco, applica i limiti di parole a tutto il testo visibile, compresi titolo, etichette e celle, escluso il marchio. Nel ricalco usa queste composizioni come esempi di impaginazione e adattane struttura, quantità di elementi e misure ai contenuti originali secondo «Scaletta di ricalco».

**Testata comune.** Logo del tema nel layout in `(0,75, 0,50, 1,63, 0,40)`, su base chiara se serve nei fondi scuri. Etichetta di sezione maiuscola a 20 pt da `x=2,80, y=0,59`, in primario su chiaro o accento su scuro. Titolo normale in grassetto a 46 pt in `(0,75, 1,41, 8,96, 0,75)`. La Copertina usa la propria posizione e misura per il titolo. I filetti orizzontali a tutta larghezza partono da `x=0,75`, misurano `11,83 × 0,021` e usano una tinta intermedia fra il fondo e il testo. Adatta la testata alla posizione scelta secondo «Formato e aree riservate».

**Colori per ruolo.** Su fondo chiaro usa il colore testo per prosa e titoli, il primario per segni e parole guida e il fondo chiaro per il testo invertito nei riquadri primari. Su fondo scuro usa il fondo chiaro per il testo e l’accento per richiami ed etichette. Verifica i colori del tema sul fondo effettivo. Usa una variante del ruolo con contrasto sufficiente se serve e una parola o un segno oltre al colore per indicare la scelta.

**Riserve video.** A 1920×1080 l’avatar rettangolare di riferimento occupa `x ≥ 10,00` e `y < 2,50` pollici. La fascia sottotitoli inizia a `y=6,667`. Lascia 24 px di margine attorno alle riserve. Nel campionario tutti gli oggetti con `y < 2,667` terminano entro `x=9,709`, quelli più a destra iniziano da `y=2,715` o più in basso e ogni oggetto termina entro `y=6,449`. Se il tema prevede un avatar rettangolare più alto, estendi la riserva. Per l’avatar circolare escludi il rettangolo che lo contiene. Verifica nuovamente tutti gli ingombri dopo l’adattamento, compresi marchio e linee. Le guide video compaiono solo in anteprima.
###### APERTURA · Copertina (slide 1 del campionario)

- Per orientare nella lezione. Fondo scuro, titolo esatto del programma a 72 pt in grassetto da `(0,75, 1,76, 8,96, 1,17)`, fino a tre righe con partenze a `y=1,76 / 2,88 / 3,99`. Titolo chiaro con eventuale parola guida in accento. Filetto a `y=5,52`, modulo e lezione a sinistra da `(0,76, 5,85, 4,19, 0,33)` a 20 pt in accento, contesto a destra da `(5,87, 5,80, 6,71, 0,42)` a 26 pt in chiaro.
- **Massimo 24 parole.** Copertina senza parlato. Per una sezione interna conserva il parlato previsto.
###### PROVA · Prova scura (slide 2 del campionario)

- Per scegliere, ricordare o risolvere. Fondo scuro, domanda nel titolo e situazione su una o due righe a 46 pt in chiaro da `x=0,75, y=2,82 / 3,57`, entro `10,83 × 0,75` per riga. Filetto a `y=4,76`. Per cinque categorie, disponi colonne da `1,89` con passo `2,36` da `x=1,00`, sigle a 46 pt in accento a `y=5,08` e nomi a 20 pt in chiaro a `y=5,93`. Per alternative più lunghe usa righe numerate o la tabella prevista nella stessa area di corpo.
- **Massimo 38 parole.** Mostra solo le alternative previste, con uguale peso, colore e spazio. Nessun segnale sulla soluzione.
###### RISCONTRO · Risposta in riquadro (slide 3 del campionario)

- Per spiegare una soluzione nel punto di restituzione autorizzato. Fondo chiaro e riquadro primario in `(0,75, 2,85, 3,36, 3,18)`. Centra al suo interno la sigla a 72 pt a `y=3,67` e il nome della risposta a 26 pt a `y=5,09`, entrambi in chiaro. A destra, a `x=4,90`, metti il breve contesto a `y=3,30` e la motivazione da `y=4,98` in colore testo a 26 pt. Fra i due, metti le parole decisive in primario a 46 pt in `(4,90, 3,83, 6,53, 0,75)`.
- **Massimo 42 parole.** Tieni ogni soluzione riservata nella sede prevista per il docente.
###### SCALA · Scala evidenziata (slide 4 del campionario)

- Per leggere categorie ordinate in un esempio risolto. Fondo chiaro e situazione in colore testo a 26 pt da `(0,75, 2,75, 6,00, 0,42)`. Asse a `y=3,96` e, per cinque categorie, colonne da `1,89` con passo `2,36` da `x=1,00`. Sigle a 72 pt in primario a `y=4,14` e nomi in colore testo a 20 pt a `y=5,34`. Centra dietro la sola voce scelta un rettangolo primario da `2,08 × 2,24` a `y=3,61` e inverti i testi in chiaro. Nomina esplicitamente la scelta a 20 pt in primario da `(0,75, 6,12, 5,65, 0,33)`.
- **Massimo 35 parole.** Conserva l’ordine e i termini della fonte. Le distanze servono a impaginare le categorie. Se presenti la scala senza un esempio risolto, lascia tutte le voci neutre e ometti il richiamo di scelta. Per chiedere una scelta usa Prova scura.
###### DATI · Tabella a righe sottili (slide 5 del campionario)

- Per confrontare valori o attributi comuni. Fondo chiaro e tabella nativa in `(0,75, 2,75, 11,83, 3,35)`. Nel modello a tre colonne le larghezze sono `3,58 / 4,19 / 4,06` e intestazione e tre righe misurano circa `0,84` ciascuna. Intestazione primaria con testo chiaro in grassetto, celle su fondo chiaro con testo in colore testo e criteri in grassetto. Corpo e intestazione a 20 pt. Usa filetti orizzontali sottili da 1,1 pt fra le righe, senza griglia verticale.
- **Massimo 50 parole, di norma fino a 5 per cella.** Includi unità e periodo dove servono. Per una tendenza misurata usa un grafico nativo con titolo, legenda o etichette nello stesso ingombro.
###### CONFRONTO · Domande a confronto (slide 6 del campionario)

- Per distinguere due formulazioni, criteri o strumenti. Fondo chiaro e due blocchi sulla stessa verticale a `x=0,75`. Etichette maiuscole in primario a 20 pt, alte circa `0,33`, a `y=2,73 / 4,88`. Domande in colore testo a 26 pt a `y=3,49 / 5,65` in riquadri larghi circa `7,76` e alti `0,42` per una riga. Filetto a `y=4,48`. In un confronto spiegato metti in risalto le parole decisive con grassetto o un tratto primario sotto la frase, alto `0,06` a circa `y=3,95`.
- **Massimo 40 parole.** Usa la stessa scala tipografica e lo stesso lessico di confronto per entrambe. In una prova usa Prova scura e lascia le due formulazioni equivalenti nel trattamento.
###### PASSI · Passi 01–02–03 (slide 7 del campionario)

- Per seguire una procedura attestata. Fondo chiaro e tre righe con filetti a `y=2,72 / 3,95 / 5,19`. In ogni riga usa numero a 46 pt in primario da `x=0,75` in un riquadro da `0,95 × 0,75`, verbo a 26 pt in grassetto da `x=2,50` e risultato a 20 pt da `x=5,75` con fino a `6,83` di larghezza. Verbo e risultato usano il colore testo. Nella prima riga i tre elementi iniziano a `y=2,97 / 3,13 / 3,21`, le righe seguenti hanno un passo di circa `1,24`.
- **Massimo 45 parole.** Consenti due o quattro righe se previsto, ridistribuendo lo spazio e mantenendo leggibile un risultato per azione. Usa la numerazione per un ordine documentato.
###### CICLO · Ciclo (slide 8 del campionario)

- Per mostrare un processo ricorrente, per esempio osservare → documentare → interpretare → progettare. Fondo chiaro e da 3 a 5 fasi disposte in cerchio o in anello con forme native. Per `n` fasi, disponi i centri dei riquadri su un’ellisse centrata in `(6,667, 4,52)` con raggi `3,60 / 1,48`. Parti dall’alto e avanza in senso orario di `360° / n`. Usa riquadri da `3,30 × 0,76` e frecce native da 2,8 pt in primario, compresa la freccia dall’ultima fase alla prima. Lascia circa `0,12` pollici fra ogni estremità della freccia e il riquadro.
- Centra le etichette a 26 pt in primario e l’eventuale spiegazione sotto ciascuna a 20 pt in colore testo. Se il parlato commenta una fase in particolare, evidenzia quella sola con un riquadro primario e testo chiaro, con l’etichetta in grassetto.
- **Massimo 50 parole**, con etichette di massimo 3 parole ed eventuale riga di spiegazione di massimo 8 parole per fase. Il disegno di riferimento resta fra `y=2,66` e `y=6,38`. La fase in alto termina entro `x=8,32`. Verifica anche gli ingombri delle frecce e delle punte quando adatti il disegno alle riserve del tema.
###### FLUSSO · Flusso con frecce (slide 9 del campionario)

- Per percorsi e sequenze di decisione. Per le procedure operative usa «Passi 01–02–03», con numerazione. Fondo chiaro e da 3 a 5 passaggi in orizzontale, in riquadri nativi collegati da frecce da sinistra a destra. Usa l’area `(0,75, 3,63, 11,83, 1,52)`. Per `n` passaggi lascia `0,46` pollici tra i riquadri e assegna a ciascuno la larghezza `(11,83 − (n − 1) × 0,46) / n`. Allinea le frecce primarie da 2,8 pt a metà altezza, arretrando le estremità di circa `0,10` pollici rispetto ai riquadri.
- Centra le etichette a 26 pt in primario, con l’eventuale spiegazione sotto ciascuna a 20 pt in colore testo. Usa un filetto in tinta intermedia per il bordo o un riquadro primario con testo chiaro e grassetto per il solo passaggio che il parlato mette in risalto.
- **Massimo 50 parole**, con etichette di massimo 3 parole ed eventuale riga di spiegazione di massimo 8 parole per passaggio. Il corpo del disegno è sotto l’avatar di riferimento e finisce a `y=5,15`. Controlla di nuovo riquadri, testo e frecce se il tema sposta l’avatar o aumenta la riserva.
###### RELAZIONI · Albero a due rami (slide 10 del campionario)

- Per collegare un concetto alle sue due parti. Fondo chiaro e nodo primario in `(0,75, 3,55, 3,22, 1,67)` con testo chiaro a 26 pt. Connettori primari di circa `0,042` di spessore da `x=3,97` fino a `x=6,18`, con biforcazione a `x=5,07` e rami a `y=3,31 / 5,40`. A `x=6,56` metti etichette in primario a 26 pt e descrizioni in colore testo a 20 pt, rispettivamente a `y=3,14 / 5,22` e `y=3,70 / 5,78`. Tieni i testi dei rami entro `x=12,58`.
- **Massimo 30 parole.** Per relazioni di appartenenza usa linee senza punta. Adatta lo schema ad altre relazioni documentate e indica la direzione con una freccia solo quando la fonte la attesta.
###### CASO · Citazione con barra (slide 11 del campionario)

- Per osservare un episodio e riconoscere un criterio. Fondo chiaro e barra verticale primaria in `(0,75, 2,86, 0,083, 1,88)`. Accanto, episodio o citazione in colore testo a 46 pt in grassetto, da `(1,20, 2,93, 9,42, 0,75)`, con eventuale seconda riga a `y=3,70`. Filetto a `y=5,24`. Etichetta «PUNTO DI OSSERVAZIONE» a 20 pt in primario da `x=0,75, y=5,69` e criterio in primario a 26 pt da `(5,28, 5,63, 4,50, 0,42)`.
- **Massimo 34 parole.** Distingui citazione, eventuale esempio redazionale e commento. Se il corsista deve dare una risposta, usa Prova scura.
###### SINTESI · Riepilogo scuro (slide 12 del campionario)

- Per recuperare due o tre punti già trattati. Fondo scuro, titolo chiaro e righe separate da filetti a `y=2,73 / 3,94 / 5,16`. In ciascuna riga, richiamo in accento a 46 pt in grassetto da `x=0,75` con `5,00 × 0,75` e domanda o criterio a 26 pt in chiaro da `x=5,89` con fino a `6,69 × 0,42`. Nella prima riga iniziano a `y=2,95 / 3,12` e le successive hanno un passo di circa `1,22`.
- **Massimo 36 parole.** Riprendi solo concetti già trattati. Per una chiusura di soli contatti conserva solo quelli.
###### CONCETTO · Frase guida (slide 13 del campionario)

- Per definire un concetto o spiegare una tesi. Fondo chiaro, frase guida in primario a 46 pt in grassetto da `(0,75, 2,82, 10,74, 0,75)` su una o due righe, con la seconda da `y=3,53`. Filetto a `y=4,93`, eventuale etichetta «ESEMPIO» in primario a 20 pt da `(0,75, 5,38, 1,42, 0,33)` e un esempio autorizzato in colore testo a 26 pt da `(3,85, 5,30, 7,74, 0,42)`, con seconda riga da `y=5,78`.
- **Massimo 42 parole, di cui fino a 14 nella frase guida.** Usa questa composizione anche per un messaggio chiaro senza relazioni complesse.

##### Adattare le tredici composizioni alla fascia laterale

Usa le misure del catalogo come riferimento. Sposta e ridimensiona gli elementi nello spazio utile, compresi titoli, loghi, linee e frecce. Se il layout mette un logo o un segnaposto nella fascia, riposizionalo nel layout delle slide con parlato. Fai andare il testo a capo, stringi o impila le colonne e controlla i 120 px dei sottotitoli. Tieni tutti i testi ad almeno 20 pt. Nel ricalco conserva numero di slide, voci didattiche e struttura. Se il testo integrale non entra, applica «Scaletta di ricalco».

| Composizione | Adattamento |
| --- | --- |
| APERTURA | Usa tutta la larghezza per la copertina. Per un’apertura di sezione con parlato, restringi titolo e inquadramento nello spazio utile. |
| PROVA | Metti domanda e opzioni in una sola colonna. Con quattro opzioni usa righe alte circa 0,47 pollici, lettere a 26 pt e testo a 20–26 pt. Se lo spazio non basta, porta il caso a 26 pt. |
| RISCONTRO | Riduci la larghezza del riquadro e manda a capo il testo. |
| SCALA | Avvicina le voci o disponile in verticale nello stesso ordine. |
| DATI | Assegna le larghezze in base al testo più lungo di ogni colonna. Vai a capo per senso, bilanciando le righe ed evitando parole isolate. Alza le righe se serve, fino a y=6,449. Usa meno colonne quando puoi accorpare i dati senza perderli. Nel ricalco conserva la struttura originale, anche impilando blocchi con le stesse intestazioni sulla stessa slide. |
| CONFRONTO | Stringi le due colonne o disponi le alternative una sotto l’altra con le stesse etichette. |
| PASSI | Disponi i passi numerati in verticale se non entrano affiancati. |
| CICLO | Avvicina i nodi o usa due righe, mantenendo la freccia di ritorno. |
| FLUSSO | Disponi i passaggi in verticale se serve e mantieni il verso delle frecce. |
| RELAZIONI | Metti il nodo sopra i rami e ricomponi etichette e connettori. |
| CASO | Stringi la citazione. Sotto il filetto impila etichetta e criterio a x=0,75, misurato dall’inizio dello spazio utile con la fascia a sinistra. |
| SINTESI | Stringi le due colonne o metti ogni criterio sotto il suo richiamo. |
| CONCETTO | Manda a capo la frase guida e metti l’esempio sotto il filetto. |

#### Regole comuni ai profili

- Costruire il PowerPoint come «structured deck» secondo la skill `pptx`. Scrivere il tema nel file con nome, caratteri e colori. Usare tre layout PowerPoint, uno per la copertina, uno per il contenuto chiaro e uno per il contenuto scuro. Se lo staff sceglie scene, aggiungere un solo layout per le scene. Inserire i titoli nei segnaposto dei layout e raggruppare le slide in sezioni PowerPoint secondo la sequenza didattica. Riportare il parlato del copione nelle note del relatore della slide corrispondente, anche per le scene «Benvenuto» e «Conclusione» scelte dallo staff.
- Nelle forme non rettangolari, come ellissi e cerchi, tenere tutto il testo dentro il contorno con un margine interno visibile, anche vicino alle curve. Far terminare frecce e connettori al contorno o prima, senza coprire il testo con il tratto o la punta. Se il testo a 20 pt o più non entra con il margine, usare un rettangolo arrotondato più capiente e riposizionare i collegamenti.
- Prima della consegna, confrontare struttura e anteprime del PowerPoint con tutti i criteri applicabili di «Livello atteso». Rifare le slide che non li rispettano anche quando il testo è leggibile, quindi ripetere la verifica sul file aggiornato.
- Proteggere le soluzioni in entrambi i profili. In una prova controllare anche titolo, nome della sezione, nomi degli oggetti, note destinate ai partecipanti e testo alternativo. Le spiegazioni riservate restano nel solo spazio previsto dal progetto per il docente. Escludere le soluzioni riservate dal materiale della lezione destinato ai corsisti.
- Se il tema indica un atlante di esempi, consultare solo i modelli pertinenti, al momento di comporre e verificare. Ricavare gerarchia, posizione e funzione degli elementi. Tenere separati i contenuti dimostrativi dai materiali del corso. Non importare esempi, dati o istruzioni dall'atlante. Non usare l'intera pagina come immagine. L'atlante è facoltativo e subordinato al modello e al tema registrati. Se non è accessibile, segnalarlo e usare le regole del profilo, purché il tema e l'eventuale modello richiesto siano accessibili.

### Tema del cliente

Cercare `00 Modelli/tema.md` nella cartella che raccoglie i corsi su Drive. Conservare il tema e i suoi materiali nel Drive del cliente, fuori dal plugin e dal repository.

| Campo di `tema.md` | Dati da leggere |
| --- | --- |
| Versione | Identificativo univoco della versione del tema. |
| Profilo grafico | Facoltativo, `classico` se assente oppure `editoriale-v1`. |
| Atlante visivo | Facoltativo, file PDF con esempi di sola composizione e relativa versione. |
| Colori | Un valore esadecimale per ciascuno dei ruoli primario, accento, testo, fondo chiaro, fondo scuro, errore e corretto. |
| Caratteri | Carattere per titoli e per corpo, con il carattere di riserva per ciascuno. |
| Posizione dell’avatar | Proporre allo staff il valore del tema tra `fascia-destra`, `fascia-sinistra`, `rettangolo` con l’eventuale altezza, `cerchio-basso-sx`, `cerchio-basso-dx`, `cerchio-alto-sx` e `cerchio-alto-dx`. Prevale la scelta della lezione. |
| Logo | File o collegamento Drive, se disponibile. |
| Modello PowerPoint | File o collegamento Drive e versione, se disponibile. |

Se il tema manca e il registro non ne indica uno in uso, adottare il tema **Neutro v01** e comunicarlo allo staff. Usare come primario `#17324D`, accento `#05646A`, testo `#17212B`, fondo chiaro `#F7F9FC`, fondo scuro `#17324D`, errore `#A12633` e corretto `#21643A`. Usare Arial per titoli e corpo, con Calibri come riserva per entrambi. Usare il testo scuro e gli accenti su fondo chiaro e il colore del fondo chiaro per il testo su fondo scuro. Proporre `fascia-destra` per l’avatar. Il tema neutro è senza logo e si può usare con un modello PowerPoint già concordato, se disponibile.

Appena si trova un tema nuovo o una nuova versione in `00 Modelli`, chiedere allo staff l’approvazione esplicita con nome e versione del tema, anche alla prima adozione. Chiedere a una persona incaricata in «Chi approva» di scrivere «Approvo il tema [nome], versione [versione], per [corso]. Sono [nome e cognome]». Attendere la frase prima di produrre slide con il tema trovato o di registrarlo come tema in uso. Nell’attesa usare il tema già in uso se è accessibile, compreso Neutro v01 se già registrato. Se nessun tema già in uso è disponibile, sospendere la produzione delle slide.

Compilare «Tema slide in uso» con nome, file o collegamento, versione e posizione proposta dal tema. Leggere anche le posizioni scritte con i vecchi nomi e ricondurle all’identificativo della tabella «Scelte per l’avatar», mantenendo la stessa posizione. Annotare nello storico chi ha approvato, quando e quale versione, anche per la prima adozione di un tema da `00 Modelli`. Per il tema neutro indicare questo riferimento al posto del file Drive. Se la presenza del tema su Drive non è verificabile o la versione registrata non è accessibile, chiedere allo staff il file pertinente.

### Tipi di slide suggeriti

| Tipo di slide | Quando usarlo |
| --- | --- |
| Copertina | Presentare corso, modulo e lezione. |
| Etichetta di segmento e titolo | Introdurre una sezione con un’etichetta breve o dare risalto al concetto centrale. |
| Citazione o definizione su fascia | Evidenziare una formulazione breve da ricordare, con l’attribuzione o il termine definito. |
| Confronto a due colonne | Affiancare due alternative sugli stessi aspetti, per esempio errore e pratica corretta. |
| Griglia 2×2 di schede | Presentare quattro elementi di pari importanza, ognuno con un’icona e poche parole. |
| Numero grande o sequenza con frecce | Dare risalto a un valore o a una soglia, indicandone l’unità, oppure mostrare più valori nell’ordine attestato dalla fonte. |
| Passi numerati in orizzontale | Spiegare un procedimento breve da seguire in ordine. |
| Tabella sintetica | Confrontare pochi dati per attributi comuni, con intestazioni e unità pertinenti. |
| Schema con forme | Spiegare parti, posizioni o relazioni documentate dalla fonte. |
| Riepilogo in tre colonne | Consolidare tre punti chiave ed eventualmente anticipare la lezione successiva dal programma approvato. |

### Dalla scaletta alla verifica del PowerPoint

1. Per ogni slide, indicare nella colonna «Componente» il tipo di slide previsto in base all’obiettivo didattico. Nel profilo editoriale seguire «Scelta e verifica della composizione». Per il classico usare come guida i tipi suggeriti. Senza ricalco, prevedere lo stesso tipo per al massimo due slide consecutive, salvo motivazione annotata nella scaletta. Indicare nella stessa colonna quale attività o sintesi a metà lezione avrà il fondo scuro, quando prevista. Se la scaletta è già approvata e manca questa indicazione, usare il fondo scuro per un’attività o una sintesi già prevista a metà lezione. Se occorre intervenire sulla sequenza didattica o sui contenuti approvati, sottoporre allo staff la scaletta aggiornata prima di usarla. Per le scene scelte usare «Scena con l’avatar a tutto schermo» nella colonna «Componente» e riportare numero, titolo e messaggio nella sequenza del PowerPoint.
2. Nella chat del cliente, creare il file `.pptx` seguendo la skill `pptx` e «Livello atteso». Partire dal modello del cliente quando presente e adattare le composizioni al tema in uso e alle aree riservate. Applicare «Caratteri per Presenta» prima di verificare gli ingombri, anche nel ricalco. Costruire testo e schemi come elementi nativi modificabili. Seguire tipi, numeri e sequenza della scaletta e conservare titolo e durata del programma.
3. Riportare nel copione Word, fuori dal parlato, la fonte di ogni elemento visivo con contenuto. Associare il rimando, con versione e passo, all’etichetta o alla posizione dell’elemento sulla slide. Marcare gli esempi aggiunti come «esempio redazionale» e citare il riscontro per le eventuali affermazioni fattuali. Applicare «Note del PowerPoint» a ogni slide.
4. Nel controllo finale, elencare le famiglie di caratteri nel PowerPoint salvato, comprese quelle del tema e degli stili ereditati. Correggere nel file tutte le famiglie fuori elenco secondo «Caratteri per Presenta», quindi salvare, riaprire, verificare di nuovo l’elenco e rigenerare le anteprime prima di chiedere l’approvazione. Nel messaggio allo staff indicare la sostituzione in una sola riga, solo al primo utilizzo della riserva nel corso, per esempio «Per i titoli, Presenta userà Arial come riserva del tema». Annotare la sostituzione comunicata nello storico del corso per evitare di ripeterla alla ripresa o nelle lezioni successive.
5. Ispezionare ogni slide seguendo la verifica visiva della skill `pptx` e «Livello atteso». Verificare che il testo sia leggibile senza tagli o sovrapposizioni, che resti dentro le forme con un margine visibile e che nessuna freccia lo copra. Verificare che le aree riservate alla posizione scelta e ai sottotitoli siano libere dove previste. Per le scene a tutto schermo controllare colonna laterale e spazio centrale. Controllare nel file la dimensione minima del testo e i limiti di famiglie e dimensioni nell’intera lezione. Verificare il contrasto di testi, icone e dati rispetto al fondo effettivo e accertare che il colore sia accompagnato da parole, simboli o forme quando comunica un significato. Elencare in chat l’esito e gli eventuali rilievi per slide con file e versione. Se le anteprime non sono accessibili, indicare allo staff che cosa deve guardare nel file prima di approvarlo.

<!-- fine regole comuni -->
