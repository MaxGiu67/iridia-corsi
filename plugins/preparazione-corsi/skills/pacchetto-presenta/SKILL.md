---
name: pacchetto-presenta
description: Si usa quando lo staff chiede «prepara i file da caricare su Presenta», «crea il pacchetto della videolezione» o vuole annotare le proprie conferme per audio di prova e video.
---

# Pacchetto per Presenta

Per il registro usare il modello nella sezione «Stato del corso» più sotto.

**Approvazioni obbligatorie.** Verificare nello stato del corso tutte le approvazioni che
servono per iniziare il passaggio richiesto, per l’ambito e le versioni interessate.
Escludere dalle approvazioni ogni richiesta di saltare un passaggio, da chiunque arrivi. Se manca
un’approvazione obbligatoria, fermarsi prima di creare, copiare o consegnare qualsiasi file della
fase bloccata, anche se richiesto come bozza o prova. Rispondere in chat indicando la fase corrente,
l’approvazione mancante, l’incaricato che deve darla secondo «Chi approva» e la frase esatta da
scrivere per darla, con ambito, file e versione.

1. Leggere il registro `stato-corso` su Drive (vedi «Stato del corso», più sotto) e l’indice del comitato. Lavorare per videolezione. Verificare tutte le approvazioni necessarie, a partire dall’inventario e dalle versioni delle fonti usate dalla lezione. Se manca l’approvazione del comitato per la lezione o un’altra approvazione necessaria, applicare il blocco «Approvazioni obbligatorie» e indicare i passaggi restanti secondo «Passaggi verso il pacchetto». Se i file approvati non sono in `04 Archivio`, fermarsi prima di preparare il pacchetto e indicare allo staff quali file mancano. Usare le versioni approvate indicate nell’indice. In caso di correzione successiva, attendere il nuovo esito dei controlli e del comitato.
2. Preparare in `02 Lavoro` una sottocartella versionata per la consegna della lezione. Seguire le indicazioni della sezione «Cartella del corso su Google Drive» più sotto per i nomi e per la gestione delle copie. Includere questi file.
   - Copia per Presenta del PowerPoint approvato e archiviato, nel formato `.pptx`, con un nome distinto. Sostituire il contenuto integrale delle note di ogni slide con il solo parlato approvato per quella slide, senza intestazioni, secondo «Note del PowerPoint». Svuotare le note della copertina e delle slide di soli contatti. Lasciare nel copione Word i blocchi «Benvenuto» e «Conclusione» per le scene aggiunte da Presenta.
   - Copione Word approvato dell’avatar, con numeri di slide nell’ordine del PowerPoint e parlato distinguibile dalle note. Conservare i riferimenti fuori dal parlato come previsto dalle indicazioni della sezione «Regole di scrittura» più sotto.
   - JSON delle verifiche approvato per la stessa lezione, con `{"verifiche": []}` per una lezione approvata senza verifiche. Per l’inserimento manuale indicare nella nota il collegamento alla banca Word approvata e archiviata e i quesiti concordati per la lezione.
   - Nota con titolo, durata, file e versioni del pacchetto, nome e versione del PowerPoint archiviato da cui deriva la copia, avatar, voce e soglia di superamento del corso. Dire allo staff di caricare la copia per Presenta e incollare il copione approvato slide per slide, includendo i blocchi nelle scene «Benvenuto» e «Conclusione». Scrivere nella nota di non usare la generazione automatica del parlato, perché riscrive il testo approvato dal comitato. Chiedere allo staff i valori mancanti prima dell’approvazione del pacchetto.
3. Verificare che il copione rispetti l’ordine della lezione. Al caricamento Presenta colloca la copertina in posizione 0, aggiunge «Benvenuto» in posizione 1 e «Conclusione» in ultima posizione. Le slide del PowerPoint dalla 2 mantengono il proprio numero. Controllare che la copertina e l’eventuale slide finale di contatti siano senza parlato, che «Benvenuto» e «Conclusione» siano blocchi distinti con i rispettivi saluti e che il parlato di entrambi rientri nella durata della videolezione. `dopo_slide` è il numero intero della slide del PowerPoint dopo la quale compare la verifica, contando da 1. Escludere la slide 1 e controllare ciascun valore `dopo_slide` sul PowerPoint approvato. Se servono modifiche ai materiali approvati, riportarle alla fase pertinente.
4. Prima di chiedere l’approvazione del pacchetto, aprire la copia destinata al caricamento e verificare che le note della copia coincidano parola per parola con il copione approvato, slide per slide. Verificare che le note della copertina e delle slide di soli contatti siano vuote e che non ci siano intestazioni, fonti, soluzioni, annotazioni redazionali o diciture «da non leggere». Se il controllo fallisce o non può essere completato, registrare «non superato» per il pacchetto, indicare il problema e sospendere la richiesta di approvazione. Ripetere il controllo appena il problema è risolto. Se occorre correggere il copione approvato, riportare la modifica alla fase pertinente e usare solo la nuova versione approvata.
5. Mostrare allo staff la posizione dei file e chiedere l’approvazione del pacchetto. Registrare nome e cognome, data e ora, file e versioni come approvazione del pacchetto nella fase `audio`. Lo staff carica a mano la copia per Presenta e usa il copione secondo le istruzioni nella nota. Il portale non consente di caricare il JSON delle verifiche. Il JSON è caricato da chi gestisce il collegamento tecnico a Presenta. In alternativa, lo staff inserisce le domande a mano nel portale partendo dalla banca Word. Chiedere allo staff di verificare nel portale la slide a cui è associata ogni verifica.
6. Ricordare che l’audio di prova e il video consumano crediti e che lo staff conferma e avvia ciascuna generazione nel portale. Per ciascuna richiesta di registrazione, annotare chi l’ha confermata, quando e per quale pacchetto. Attendere l’esito dell’audio prima di passare a `video` e registrare il file o collegamento che lo staff comunica. Limitarsi alla preparazione dei file e alla registrazione delle azioni svolte dallo staff.

<!-- inizio regole comuni: generato da scripts/sincronizza.py -->

## Stato del corso

Conservare `stato-corso` alla radice della cartella del corso come documento leggibile o file Markdown (vedi «Cartella del corso su Google Drive»). Usarlo come registro condiviso fra le chat e gli operatori.

### Modello

- **Corso** · Titolo e collegamento alla cartella di Drive
- **Partenza** · `testi` oppure `webinar`
- **Revisione del registro** · Numero progressivo, data e ora con fuso orario
- **Chi approva** · Persone incaricate dallo staff per le varie fasi e referente del comitato scientifico
- **Nome del relatore: autorizzato da [nome e cognome], il [data]** · Compilare dopo l’autorizzazione esplicita di una persona dell’elenco «Chi approva» e rileggere prima di ogni lezione successiva. In assenza di un’autorizzazione valida, usare «relatore» nei materiali.
- **Materiali e impostazioni** · Collegamento al modello PowerPoint, quantità di domande per modulo, soglia di superamento del corso, avatar e voce quando confermati
- **Tema slide in uso** · Nome, file o collegamento Drive, versione e posizione dell’avatar. Per la prima adozione di un tema da `00 Modelli` e per ogni modifica registrare nello «Storico» chi ha approvato la versione e quando.

#### Materiali esistenti

| Materiale e ambito | File o link e versione | Approvazione originaria · chi e quando | Conferma attuale · chi e quando | Uso concordato |
| --- | --- | --- | --- | --- |
| [programma, syllabus o dispensa] | [file o link e versione] | [nome e cognome e data dell’approvazione originaria, se esiste] | [nome e cognome e data della conferma] | [per la dispensa, usare com’è, correggere o usare come fonte] |

Conservare il collegamento alla versione già approvata. Registrare separatamente chi ha approvato in origine e chi conferma ora, ciascuno con il proprio nome e cognome e la propria data. Chiedere la conferma a una persona incaricata per la fase in «Chi approva», indicando ambito, file e versione. Riportare la conferma nello «Storico», con nome e cognome, data e ora, file e versione, e aggiornare «Avanzamento» nella riga del corso per il programma e in quella del modulo per il syllabus. Se si concorda una correzione, registrarla come nuova versione quando viene approvata.

Per una dispensa esistente, l’approvazione vale solo per il file e la versione confermati, nell’ambito concordato. Nelle righe delle lezioni interessate registrarla in «Attività o rilievi» come approvazione del singolo file. La lezione resta alla prima fase non completata. In «Ultima fase approvata» riportare l’ultima fase approvata per intero, correggendo anche le righe che attribuiscono alla sola dispensa l’approvazione di `scrittura`. Verificare i prerequisiti prima di avanzare.

#### Fonti

| Codice | Titolo e versione | File o link | Pagine, sezioni o intervalli letti | Esito e punti da verificare |
| --- | --- | --- | --- | --- |
| F01 | [titolo, v01] | [file o link] | [intervalli esatti] | [integrale o parziale, lacune] |

Assegnare un codice stabile a ogni fonte. Per una versione corretta conservare il codice e aggiungere la nuova versione alla tabella. Per un webinar identificare il video con `L<n>` e annotarne il collegamento e la versione, anche se il video rimane fuori da `01 Fonti`.

#### Avanzamento

| Ambito | Fase corrente | Esito | Ultima fase approvata | Approvata da / il / file | Fonti e versioni | Attività o rilievi |
| --- | --- | --- | --- | --- | --- | --- |
| Corso | `programma` | Approvata | `programma` | [nome e cognome] / [data e ora] / [programma v01] | F01 v01, F02 v01 | — |
| M01 · [titolo] | `piano` | Approvata | `piano` | [nome e cognome] / [data e ora] / [syllabus v01] | F01 v01 | — |
| M01-L01 · [titolo] | `scaletta` | Da approvare | `piano` | [nome e cognome] / [data e ora] / [syllabus v01] | F01 v01 | [scaletta v01 da approvare] |

Tenere una riga per il corso, per ogni modulo e per ogni lezione. Usare `fonti`, `programma`, `piano`, `scaletta`, `scrittura`, `controlli`, `comitato`, `audio`, `video` come valori di fase. La fase è quella corrente per l’ambito, con esito «Da approvare», «Approvata» o «Da rifare». Per `controlli` registrare l’esito del verbale secondo «Esiti dei controlli e correzioni» e conservarlo nello storico anche quando cambia la fase o si registra l’approvazione. Quando si apre una nuova fase, mantenere nella riga l’ultima approvazione valida per quell’ambito, anche se proviene dal corso o dal modulo. Riportare fase, nome e cognome, data e ora, file e versione. Conservare le approvazioni nello storico. Se una fase ha più file, elencarli tutti oppure indicare l’indice versionato che li identifica tutti.

In «Fonti e versioni» registrare le fonti effettivamente usate da ogni lezione con codice e versione. Mantenere ogni coppia di codice e versione finché è usata da un elaborato corrente della lezione. Annotare in «Attività o rilievi» le lavorazioni e i punti in sospeso. Se il registro ha ancora le colonne del modello precedente, ricavare le approvazioni valide dallo storico e dai campi di approvazione, e recuperare codici e versioni dalla colonna delle attività o dai materiali della lezione.

#### Storico

| Data e ora | Ambito e fase | Evento | Persona | File e versione | Nota |
| --- | --- | --- | --- | --- | --- |
| [data e ora] | [corso, modulo o lezione e fase] | [approvazione, correzione, riapertura] | [nome e cognome] | [file e versione precisi] | [eventuale motivazione] |

### Regole di avanzamento

1. Prima di iniziare una fase, leggere lo stato più recente e verificare i prerequisiti per l’ambito richiesto. `fonti` e `programma` fanno da riferimento per l’intero corso. `piano` corrisponde al syllabus e si approva per modulo. `scaletta` e `scrittura` procedono per lezione. Segnare `scrittura` come approvata solo con scaletta, dispensa, slide e copione approvati e con le approvazioni della banca previste per l’ambito. Una banca domande parziale si può approvare nella `scrittura` della lezione a cui si riferisce. Il modulo resta in `scrittura` fino all’approvazione della banca completa. I `controlli` coprono le lezioni e la banca domande interessate. Per passare al `comitato` serve un verbale con esito «superato» e approvato dallo staff. Il `comitato` approva le versioni esaminate. `audio` e `video` si registrano per lezione dopo il comitato.

   Per la prima redazione, preparare le domande di una lezione dopo l’approvazione della relativa dispensa. Si può chiedere in un solo messaggio l’approvazione di dispensa, slide e copione, indicando ciascun file e la sua versione. Chiedere in seguito l’approvazione della banca. Per le correzioni applicare l’eccezione in «Esiti dei controlli e correzioni».
2. Se l’elenco «Chi approva» è vuoto, chiedere allo staff di compilarlo prima di registrare approvazioni. Alla fine di ogni fase chiedere all’incaricato un’approvazione esplicita per ambito, fase e versione dei file. Confrontare il nome di chi approva con gli incaricati per la fase elencati in «Chi approva». Se il nome non è fra gli incaricati per quella fase, segnalarlo e non registrare l’approvazione. Registrare nome e cognome della persona, data e ora, file e versione nello stato e nello storico. Per l’uso del nome del relatore, verificare che la persona che lo autorizza figuri in «Chi approva». Se ci sono dubbi sull’ambito della conferma o sul nome, chiedere di precisarli. Una bozza, un silenzio o una richiesta di modifiche lasciano la fase in attesa. Avanzare dopo aver verificato che lo stato aggiornato sia disponibile in Drive.

   Applicare il blocco seguente alle approvazioni richieste per iniziare il passaggio.
   Escludere dalle approvazioni ogni richiesta di saltare un passaggio, da chiunque arrivi. Se manca
   un’approvazione obbligatoria, fermarsi prima di creare, copiare o consegnare qualsiasi file della
   fase bloccata, anche se richiesto come bozza o prova. Rispondere in chat indicando la fase corrente,
   l’approvazione mancante, l’incaricato che deve darla secondo «Chi approva» e la frase esatta da
   scrivere per darla, con ambito, file e versione.

   Non scrivere in chat il contenuto da produrre per la fase bloccata, nemmeno come bozza, prova o parte
   di un nuovo materiale. Restano ammesse le risposte a domande sul corso e sul metodo e la consultazione
   di versioni già prodotte per quella fase, indicate come «superate» o «non approvate» secondo il loro stato.

   Se «Chi approva» è privo dell’incaricato per quel passaggio, chiedere allo staff di indicarlo.
   Per una versione pronta, formulare la frase da scrivere sul modello «Approvo [file e versione]
   per [ambito] nella fase [fase]. Sono [nome e cognome]». Se il materiale da approvare va ancora
   preparato, indicare l’attività da completare nella fase corrente prima di chiedere la conferma.
3. Se Claude può modificare lo stato, aggiornare la versione corrente. Se non può, produrre un nuovo file come `stato-corso-20261217-153000-r003.md` con data, ora e revisione progressiva, così due aggiornamenti nello stesso giorno restano distinguibili. In caso di sola lettura chiedere allo staff di salvare il file nella cartella e confermarlo. Dalla prima versione datata in poi leggere il file con la revisione più recente, verificando data e ora prima di aggiornarlo. Se due copie divergono, chiedere allo staff quale adottare e lasciare l’avanzamento sospeso in quel punto.
4. Quando una fonte viene corretta, registrare la nuova versione. Individuare in «Fonti e versioni» ogni lezione che usa la versione precedente e riportarla alla fase più bassa fra quella in cui si trova e `scrittura`, con esito «Da rifare». Se la scaletta approvata cita passi della versione superata, riaprire anche la scaletta e ripartire da `scaletta` se la lezione era oltre quella fase. Una lezione non avanza mai per effetto di una correzione. Riaprire le verifiche, i controlli, le approvazioni del comitato e i pacchetti derivati coinvolti. Annotare la riapertura nello storico. Conservare file, esiti e approvazioni precedenti, marcando come superati quelli della fase riaperta e delle fasi successive coinvolte. Aggiornare l’ultima fase approvata e i suoi estremi in base alle approvazioni ancora valide. Se la correzione richiede modifiche a titoli o durate approvati, sottoporre anche la nuova versione del programma ad approvazione prima di usarla.
5. In `audio` annotare l’approvazione del pacchetto da consegnare a Presenta come evento distinto. Registrare poi l’autorizzazione dello staff a consumare crediti e attendere la conferma del suo esito per passare a `video`. Per il video registrare una conferma separata dello staff e il file o collegamento del risultato quando disponibile. Le generazioni avvengono a cura dello staff nel portale.

### Esiti dei controlli e correzioni

- **Bloccante.** Affermazione fattuale non sostenuta o contraria alla fonte, risposta del test errata, argomento del syllabus assente, dato personale da rimuovere secondo «Regole di scrittura», scostamento superiore al 10% dalla durata approvata o file illeggibile.
- **Minore.** Rilievo di formulazione, etichetta, rimando impreciso ma rintracciabile, scostamento di durata entro il 10% o scelta didattica, purché il rilievo stesso non rientri fra i bloccanti. Elencare i minori nel verbale e portarli al comitato. Nella revisione iniziale, correggere i minori solo su richiesta dello staff, mantenendo la fase corrente.

| Esito del verbale | Quando registrarlo | Come proseguire |
| --- | --- | --- |
| non concluso | Almeno un controllo richiesto è incompleto, per esempio manca la revisione di merito o resta da aprire un passo della fonte. | Lasciare la lezione in `controlli`, indicare il controllo mancante e riprendere da lì. Sospendere l’approvazione del verbale. |
| non superato | Tutti i controlli richiesti sono conclusi e almeno un rilievo è bloccante. | Registrare l’esito e riaprire `scrittura` per gli ambiti interessati. |
| superato | Tutti i controlli richiesti sono conclusi e nessun rilievo è bloccante. | Chiedere allo staff l’approvazione del verbale anche in presenza di minori elencati. |

Per un verbale precedente privo di esito esplicito, ricavare l’esito dai controlli documentati. Se manca il riscontro di un controllo richiesto, registrare «non concluso».

Per i rilievi dei controlli o del comitato, riaprire `scrittura` solo per i bloccanti e negli ambiti interessati. Se un bloccante già accertato impedisce di ultimare i controlli, registrare «non concluso» con i controlli rimasti aperti e correggere il bloccante. Se la correzione richiede di modificare titoli o durate approvati, ottenere prima l’approvazione della nuova versione del programma.

A ogni correzione ricalcolare la durata totale della lezione dal parlato, includendo «Benvenuto», «Conclusione» e il tempo previsto per pause e attività. Indicare il totale stimato e lo scostamento dalla durata approvata nel programma. Se la stima supera l’obiettivo approvato di oltre il 5%, proporre tagli prima di consegnare la nuova versione.

Presentare insieme tutti i file corretti, banca inclusa se aggiornata. Chiedere allo staff una sola frase di approvazione con ambito, file e versioni, prima dei controlli sulle nuove versioni. Questa approvazione congiunta è un’eccezione alla sequenza dispensa–banca riservata alle correzioni. Se cambia la dispensa e il contenuto dei quesiti resta identico, aggiornare i rimandi della banca mantenendo l’approvazione dei quesiti. Includere la banca nella richiesta per la revisione dei rimandi. Annotare nello storico la nuova versione della dispensa e della banca, i rimandi aggiornati e l’approvazione dei quesiti che rimane valida.

Per la revisione successiva partire dall’ultimo verbale e confrontare le versioni. Verificare solo i passaggi modificati, i rilievi bloccanti precedenti e gli effetti sugli altri file. Completare i controlli rimasti aperti e riportare gli esiti già validi per i passaggi invariati. Riaprire un passaggio invariato già controllato solo se emerge un bloccante evidente e motivarlo nel nuovo verbale. Sottoporre al comitato le nuove versioni dopo l’approvazione del verbale aggiornato.

Dopo la prima correzione, annotare i nuovi rilievi minori emersi durante il controllo mirato in un elenco per il comitato nel verbale aggiornato. Proseguire con l’approvazione del verbale quando l’esito è «superato». I nuovi rilievi minori non aprono un nuovo ciclo di correzione.

### Passaggi verso il pacchetto

Alla prima risposta operativa per l’ambito e quando serve orientare lo staff, leggere «Avanzamento» e dire in chat quanti passaggi mancano al pacchetto per Presenta. Contare le fasi necessarie ancora da completare per l’ambito, incluse quelle riaperte, fino all’approvazione del pacchetto come ultimo passaggio. Proporre la prossima attività concreta e indicare chi deve intervenire se serve un’approvazione.

## Cartella del corso su Google Drive

Sul Drive del cliente salvare solo i materiali del corso nelle rispettive cartelle, il registro `stato-corso` e i file di `00 Modelli` quando l’utente li approva. Non creare altri file o cartelle in nessun punto del Drive del cliente, inclusa la radice.

Conservare il tema approvato del cliente in `00 Modelli/tema.md` nella cartella Drive che raccoglie i corsi.

Tenere script, file temporanei, PDF di lavoro e immagini di anteprima nello spazio temporaneo dell’ambiente di Claude, fuori dal Drive del cliente. A fine lavoro cancellarli e confermare la rimozione in chat dopo averla verificata.

Se l’ambiente blocca un’operazione, per esempio negando l’accesso a un file o impedendo di cancellare un temporaneo, spiegare in una frase semplice che cosa è bloccato e che cosa cambia per il corso. Omettere percorsi di sistema e istruzioni tecniche. Se non è possibile lavorare fuori dal Drive, chiedere una sola volta allo staff dove lavorare. Non creare file o cartelle di servizio nel Drive del cliente.

Mostrare le anteprime in chat o descriverle. Non salvarle sul Drive del cliente.

```text
[Titolo del corso]
├── 01 Fonti
├── 02 Lavoro
├── 03 Comitato
├── 04 Archivio
└── stato-corso
```

| Posizione | Contenuto |
| --- | --- |
| `01 Fonti` | Documenti di riferimento per i corsi da testi. Per i webinar, testi puliti e versionati prodotti dalla skill `fonti-da-webinar`. Conservare gli originali dei video e delle trascrizioni nella posizione di partenza con gli accessi già stabiliti. |
| `02 Lavoro` | Inventario, programma, syllabus, scalette, dispense di lavoro con rimandi alle fonti, slide, copioni, banca domande, verbali di controllo e pacchetti per Presenta. Se serve, raggruppare i file in sottocartelle per modulo e lezione. |
| `03 Comitato` | Indice dei materiali per la revisione scientifica, copie delle versioni inviate con i rimandi alle fonti, verbale del comitato e nuove versioni delle correzioni ricevute. |
| `04 Archivio` | Copie delle versioni approvate dal comitato, con il relativo indice e verbale, e dispense per i corsisti prodotte dopo l’approvazione, collegate alla versione approvata. Conservare anche le versioni già archiviate che diventano superate e indicarne lo stato nell’indice. |
| `stato-corso` | Registro alla radice con fonti, fasi e approvazioni (vedi «Stato del corso»). Tenere qui anche le revisioni datate se occorre creare un nuovo file. |

Al momento dell’archiviazione verificare dentro ogni file che le diciture di stato corrispondano all’approvazione. Rimuovere le diciture provvisorie come «da approvare» o «bozza», oppure sostituirle con lo stato effettivo e la versione approvata. Limitare l’intervento alle diciture di stato e conservare il contenuto approvato.

Usare nomi che mostrino l’ambito, il tipo di materiale e la versione, per esempio `M01-L02-slide-v02.pptx`, `M01-domande-v01.json` o `F03-L02-fonte-pulita-v02.md`. Assegnare un nuovo nome e una nuova versione ai file corretti, anche se la correzione arriva da una persona. Usare link diretti e nomi dei file nell’indice e nel registro, così è possibile ritrovare la versione esatta.

Usare Word (`.docx`) per programma, syllabus, scalette, dispense, copioni, banca domande e verbali prodotti con il plugin.

Se il connettore non consente una scrittura o una copia, consegnare allo staff il file scaricabile e indicare la destinazione precisa. Per proseguire da materiale approvato o archiviato, verificare che lo staff abbia salvato i file attesi usando il collegamento Drive o una conferma esplicita con i nomi e le versioni.

## Regole di scrittura

### Lingua e lunghezze

- Scrivere in italiano chiaro e professionale, con termini adatti ai destinatari. Spiegare i termini tecnici al primo uso e scegliere esempi coerenti con il contesto del corso.
- Nella dispensa usare sezioni con titoli riconoscibili e numerati. Definire le lunghezze in base al programma e all’ampiezza dei contenuti concordata con lo staff. Se richiesto, stimare il tempo di lettura a 100 parole al minuto e indicarlo come stima.
- Nelle slide distribuire i contenuti con una cadenza indicativa di una slide con parlato ogni 60–90 secondi. Contare solo le slide con parlato, escludendo la copertina e l’eventuale slide finale di contatti. Contare il parlato delle scene «Benvenuto» e «Conclusione» nella durata della videolezione. Tenere insieme titolo, contenuto visivo, riferimento e copione della stessa slide.
- Nei copioni per l’avatar usare frasi brevi e circa 130–140 parole per minuto parlato. Sciogliere le sigle prima di usarle e trasformare gli elenchi in frasi che suonino naturali a voce. Contare solo il testo pronunciato, tenendo conto del tempo riservato a pause e attività. Posizionare titoli tecnici, riferimenti e indicazioni di regia fuori dal testo letto.

### Fonti e dati personali

- Ancorare ogni affermazione fattuale alla versione e al passo effettivamente consultato. Esempi di rimando sono `[F01 v02, p. 12]`, `[F02 v01, § 3.2]` e `[F03 v01, L2 00:14:32]`. Nelle fonti da webinar conservare il rimando originale `[L<n> hh:mm:ss]`, con numero di lezione e istante della registrazione.
- Usare i riferimenti nella dispensa, nelle note delle slide del PowerPoint di lavoro per ogni elemento visivo con contenuto e separatamente per il copione. Il riferimento deve poter essere ricondotto all’affermazione precisa. Distinguere citazioni, parafrasi ed esempi didattici. Se il documento non ha numeri di pagina, usare il titolo della sezione e un paragrafo o un breve estratto riconoscibile.
- Per i termini tecnici che la fonte non definisce aggiungere una breve «spiegazione redazionale». Segnare gli esempi didattici aggiunti come «esempio redazionale» e indicare come contributi della redazione anche i consigli aggiunti e i raccordi che aggiungono contenuto. Nella dispensa identificare ciascun passaggio nel punto in cui compare. Nel copione elencare ogni passaggio redazionale nelle note del relativo blocco, fuori dal parlato. Riportare tutti i passaggi nel verbale per il comitato con file, versione e posizione. Per le affermazioni fattuali eventualmente presenti in questi passaggi, riportare il relativo riscontro.
- Usare la dispensa di lavoro con i rimandi per i controlli e il comitato. Dopo l’approvazione del comitato, riprendere lo stesso testo per la dispensa dei corsisti, rimuovendo i codici dei rimandi e aggiungendo la bibliografia finale.
- Quando manca un riscontro, scrivere «da verificare» e precisare quale fonte o controllo serve. Evitare di inventare valori, norme, autori, riferimenti e passi di una fonte. Rimettere la verifica dei contenuti al comitato scientifico.
- Per ogni affermazione del webinar priva di riscontro, indicare il passaggio, l’istante e il tipo di riscontro che servirebbe (norma, testo di un autore, dato statistico). Nominare una norma o un’opera solo se il relatore la cita nella trascrizione, con il riferimento al blocco originale. Non aggiungere riferimenti dalla propria conoscenza.
- Lavorare per capitolo o lezione nei documenti lunghi. Dichiarare gli intervalli effettivamente letti e quelli mancanti. Il connettore Drive può fermarsi a 80 pagine di un PDF. Chiedere di ricevere a parte l’intervallo mancante prima di usarlo come fonte.
- Togliere o rendere generico ogni dato che identifica una persona diversa dal relatore, compresi nomi di partecipanti, colleghi, alunni o familiari, scuole, enti, luoghi e dettagli che permettono di riconoscerli, email, telefoni, presenze, chat, condizioni di salute e situazioni personali. Negli esempi usare formule come «un’insegnante» o «un bambino di quattro anni». Applicare la regola anche dentro gli interventi del relatore e nelle sue risposte alle domande.
- Restano i nomi di autori, studiosi e figure pubbliche citati per le loro opere, teorie o posizioni pubbliche, e i riferimenti a norme ed enti istituzionali: non sono dati personali da togliere.
- Nei webinar mantenere il nome del relatore solo con l’autorizzazione esplicita di una persona dell’elenco «Chi approva», registrata nello stato del corso (vedi «Stato del corso»). Rileggere l’autorizzazione prima di lavorare a ogni lezione successiva. Registrare i nomi delle persone che approvano nel registro e nei verbali di approvazione.

### Note del PowerPoint

Conservare il parlato e le fonti nelle note del PowerPoint di lavoro e di quello archiviato. Nel pacchetto per Presenta usare una copia distinta. Le note di ogni slide della copia contengono solo il parlato approvato di quella slide, senza intestazioni. Lasciare vuote le note della copertina e delle slide di soli contatti. Escludere fonti, soluzioni, annotazioni redazionali e diciture come «da non leggere».

<!-- fine regole comuni -->
