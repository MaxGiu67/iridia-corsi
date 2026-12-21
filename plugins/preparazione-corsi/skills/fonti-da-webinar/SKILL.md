---
name: fonti-da-webinar
description: Cerca le slide del relatore su Google Drive e le abbina alla trascrizione per il ricalco del webinar. Prepara anche fonti didattiche dalla trascrizione e dagli eventuali Appunti di Gemini. Si usa per richieste come «partiamo dal webinar», «ricalca le slide del relatore» o «pulisci la trascrizione».
---

# Fonti da webinar

1. Leggere `stato-corso` su Drive e identificare una registrazione alla volta con un codice stabile, per esempio `L2`. All’inizio della lezione cercare nella sua cartella su Drive il file originale delle slide del relatore in formato `.pptx`, Presentazioni Google o `.pdf`. Verificare che sia il materiale proiettato per quella lezione. Se più file sono plausibili o mancano pagine o contenuti, chiedere allo staff quale versione usare o il file leggibile, anche come esportazione PowerPoint o PDF. Non aprire mai fogli presenze, fogli di iscrizioni o moduli amministrativi o compilati dai partecipanti, anche se sono nella stessa cartella.
   - Se il file è disponibile, adottare il ricalco come modo predefinito e dirlo in una frase allo staff, per esempio «Ho trovato le slide del relatore e le ricalcherò abbinandole alla spiegazione del webinar». Inventariare le slide secondo «Elenco delle slide originali».
   - Se le slide mancano, chiederle una sola volta e annotare la richiesta in `stato-corso` per evitare di ripeterla alla ripresa. Nell’attesa preparare la fonte pulita e lasciare in sospeso la scelta del modo. Se lo staff conferma che non le ha, registrare la conferma e proseguire con la scaletta da trascrizione ed eventuali «Appunti di Gemini».
2. Leggere la trascrizione con il connettore Google Drive chiamando `read_file_content` sul file video. Il connettore legge solo la trascrizione del video. Non inventare le slide del relatore né dire di averle viste nel video. Cercare gli eventuali «Appunti di Gemini» accanto al video e verificare che riguardino la stessa registrazione. Se il video non ha trascrizione, dirlo allo staff e chiedere il testo della trascrizione o un altro file utilizzabile. Se ci sono solo gli «Appunti di Gemini», chiedere di confermarne l’uso, registrarlo e indicare se contengono una trascrizione o solo appunti. Per il ricalco usare i soli passaggi attribuibili al relatore e consultabili per la slide. Non chiedere di installare strumenti.
3. Negli «Appunti di Gemini» usare «Riepilogo», «Passaggi successivi» e «Dettagli» per orientarsi. Per il testo pulito partire dalla trascrizione e dai suoi intervalli, per esempio i blocchi `### hh:mm:ss` con gli interventi del relatore. Stimare la durata originale dalla trascrizione, usando il termine indicato o gli estremi disponibili, e dichiararla come stimata. Se la registrazione è lunga, procedere per intervalli consecutivi e dichiarare quelli letti, mancanti o incomprensibili. Chiedere le parti mancanti quando servono.
4. Estrarre i passaggi didattici in italiano. Nel ricalco conservarli nell’ordine della trascrizione e associare ciascun passo alla slide secondo «Parlato del ricalco». Senza ricalco raggrupparli per argomento. Per ogni passaggio usare i tempi della trascrizione del file video nel formato `[L<n> hh:mm:ss]`. Con i soli «Appunti di Gemini», usare `[L2 riunione 10:42]` per un orario di riunione e dichiarare una volta nella fonte pulita da quale orologio provengono i rimandi. Se si accorpano più blocchi, conservare tutti gli istanti necessari a ritrovarli. Se mancano gli istanti, indicare i blocchi disponibili senza stimarli. Togliere saluti, pause, comunicazioni di servizio e problemi tecnici.
   - Togliere o rendere generico ogni dato che identifica una persona diversa dal relatore, compresi nomi di partecipanti, colleghi, alunni o familiari, scuole, enti, luoghi e dettagli che permettono di riconoscerli, email, telefoni, presenze, chat, condizioni di salute e situazioni personali. Applicare la regola anche dentro gli interventi del relatore e nelle sue risposte alle domande. Conservare i nomi di autori, studiosi e figure pubbliche secondo «Regole di scrittura».
   - Omettere nomi di clienti e relatori e usare «relatore» per attribuire gli interventi. Nel ricalco escludere anche domande dei corsisti e casi reali.
5. Applicare le regole sui riscontri e sui riferimenti bibliografici in «Regole di scrittura» e «Scaletta di ricalco».
6. Salvare un testo pulito versionato per registrazione in `01 Fonti`. Annotare nel registro file consultati, versioni, intervalli letti e punti da verificare. Usare questa fonte e i suoi rimandi per il programma e per le scalette, insieme all’elenco delle slide originali quando si procede con il ricalco.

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

<!-- fine regole comuni -->
