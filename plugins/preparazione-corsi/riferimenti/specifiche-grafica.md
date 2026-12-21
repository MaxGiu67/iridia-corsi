# Specifiche del modulo grafico per videolezioni · 0.5.0

## 1. Obiettivo e perimetro

Lo staff indica materia, destinatari, obiettivi e fonti. Il modulo seleziona il trattamento della materia e propone per ogni passaggio una composizione coerente con il compito del corsista. Il docente può chiedere «Spiega come scegliere una categoria, poi proponi una situazione nuova» senza impostare colori, dimensioni o geometrie. La sequenza effettiva segue la scaletta approvata. La skill `pptx` disponibile in Claude costruisce il PowerPoint nativo. Il plugin applica le tabelle e le regole direttamente in chat. La classificazione, il piano grafico e la revisione delle slide si svolgono anche in assenza dei quattro programmi ausiliari. Questi sono facoltativi e riservati alla manutenzione esterna al plugin. Non tentare di eseguirli in chat e non chiedere permessi aggiuntivi. Se un tentativo è stato negato, rispettare il blocco e proseguire con la procedura manuale senza nuovi tentativi.

Il modulo grafico si applica alla regia, alle scalette e alla redazione.

| Fase | Responsabilità | Risultato verificabile |
| --- | --- | --- |
| Regia del corso | Recuperare tema, versione, materiali consentiti e riserve video. Applicare le regole del registro per le modifiche. | Tema in uso identificato con la sua versione. |
| Scalette | Classificare la materia e scegliere il tipo di pagina a partire dall’azione didattica. | Nell’editoriale, colonna «Componente» con nome, codice di composizione, punto da notare e fondo. |
| Redazione | Applicare le composizioni della scaletta approvata e verificarne la corrispondenza slide per slide. | PowerPoint modificabile con il solo parlato nelle note e copione Word con fonti fuori dal parlato. |

### Precedenze

1. Approvazioni, fonti e riservatezza restano vincolanti. Mai aggiungere un esercizio, rivelare una risposta, cambiare un titolo o dividere una pagina approvata di propria iniziativa.
2. Il modello registrato e le aree video prevalgono sulle proposte visive. Per i caratteri del PowerPoint applicare [Caratteri per Presenta](slide-e-infografiche.md#caratteri-per-presenta). Un’incompatibilità non risolta richiede una decisione dello staff. Non sostituire tacitamente il tema.
3. Il campo «Profilo grafico» del tema distingue `classico` ed `editoriale-v1`. I temi precedenti senza campo mantengono il comportamento classico. Per adottare il profilo editoriale si registra una nuova versione del tema secondo la procedura di approvazione. La modalità classica conserva le proprie regole. Gli archetipi sotto descritti guidano la modalità editoriale.
4. L’archetipo della materia è stabile per il corso. La composizione dipende dal compito sulla singola pagina. Una richiesta di scegliere la categoria prevale sulla semplice esposizione della scala.
5. Il tema, il logo e l’eventuale atlante visivo rimangono nella cartella privata dei modelli. L’atlante fornisce esempi di gerarchia e disposizione. Non trasferire i suoi testi o dati nel corso. Se manca un atlante facoltativo, segnalarlo e applicare le regole disponibili. Un modello richiesto ma inaccessibile va invece recuperato.

## 2. Selezione della materia e catalogo

Nella lezione riprendere la materia registrata. In sua assenza usare titolo, obiettivi, indice e contenuti con la tabella seguente. Dare priorità alla competenza da insegnare rispetto ai destinatari. Se mancano elementi sufficienti usare `generale`. Motivare la scelta senza assegnare punteggi fittizi.

Solo nelle prove tecniche facoltative il classificatore normalizza maiuscole, accenti e punteggiatura. Ogni espressione conta una volta per campo. Titolo ×3, obiettivi ×2, indice ×2 e primi 2.000 caratteri del testo ×1. Le regole esplicite del titolo precedono il punteggio. Per esempio, un corso sulla protezione dei dati intitolato «GDPR per il personale sanitario» privilegia la norma, mentre «Sicurezza informatica» identifica una materia tecnica.

Nel classificatore esterno la soglia ordinaria è 4. Un titolo univoco a 3 punti è sufficiente se nessun profilo raggiunge 4. Se il punteggio maggiore supera il secondo di almeno il 25%, prevale il maggiore. Con minore separazione, fra i candidati oltre l’80% del massimo vale la priorità della tabella, dall’alto in basso. In assenza di indizi sufficienti si usa `generale`. I punteggi non sono percentuali di certezza. Conservare codice e motivazione con la scaletta, senza registrare estratti personali.

| Archetipo | Trattamento | Composizioni privilegiate |
| --- | --- | --- |
| `sicurezza` | Rischio e azione distinti. Giallo solo per avvertimenti. I segni generici non sostituiscono la segnaletica ufficiale. | Confronto, passi, prova. |
| `sanita` | Procedura e riscontro osservabile vicini. Fonti e versioni dei protocolli. Episodi privi di dati identificativi. | Passi, caso, riscontro. |
| `normativa` | Soggetto, condizione, conseguenza, eccezioni e fonte leggibili insieme. Distinguere citazione e spiegazione. | Relazioni, caso, confronto. |
| `didattica` | Episodio, azione osservabile e criterio di lettura. Categorie ordinate, opzioni neutre nelle prove. | Caso, confronto, scala, prova, riscontro. |
| `produzione` | Flusso ordinato, risultato di fase e misura. Distinguere limiti ed esempi. | Passi, dati, relazioni. |
| `tecnico` | Comando e risultato allineati. Nomi dei menu modificabili. Verificare versione e ambiente. | Passi, dati, relazioni. |
| `soft-skills` | Confronto tra formulazioni e conseguenze. Evitare giudizi assoluti privi di riscontro. | Caso, confronto, prova. |
| `generale` | Una spiegazione breve, esempio pertinente e sintesi. Indicazioni d’ordine solo se documentate. | Concetto, caso, sintesi. |

Il catalogo `profili.json` riunisce regole comuni, scala tipografica, etichette italiane e inglesi, indicazioni di uso e limiti. Per ciascun archetipo contiene colori per ruolo, caratteri, forme, interlinea, peso delle eventuali icone, serie dei grafici e trattamento degli otto componenti. Usare i valori di catalogo solo per le proprietà lasciate libere dal tema. Consultare il profilo come testo se accessibile, altrimenti usare le tabelle e il tema. Verificare sempre i contrasti dopo l’adattamento.

## 3. Componenti e composizioni

Il campo `type` identifica il ruolo nel formato tecnico facoltativo. Le etichette provengono dal catalogo nella lingua del corso. Quando manca un’icona autorizzata, mantenere la parola esplicativa. Le lunghezze sono espresse in caratteri, spazi compresi.

| Ruolo | Campi e limiti | Impiego |
| --- | --- | --- |
| `definizione` | `term` 40, `text` 220 | Spiegare un termine nel primo uso. |
| `attenzione` | `text` 180, eventuale `consequence` 100 | Segnalare un errore grave. Al massimo una ogni tre pagine. |
| `esempio` | `text` 260, eventuale `title` 50 | Distinguere esempio redazionale e fonte. |
| `ricorda` | `points` con 1–3 voci da 90 | Riprendere concetti già trattati. |
| `esercizio` | `instruction` 160, eventuali `question` 160, `options` 2–4 da 70, `answer` 200 | Assegnare un compito. Il campo `answer` del blocco è riservato al docente. |
| `scorretto` | `text` 140 | Prima parte di un confronto risolto, a sinistra o sopra. |
| `corretto` | `text` 140 | Seconda parte del confronto, a destra o sotto. |
| `riferimento_normativo` | `source` 60, eventuale `text` 160 | Citare il passo verificato che sostiene un obbligo. |

Le tredici composizioni seguono l’obiettivo. Per ciascuna, il catalogo indica nome, struttura misurata, gerarchia, limite di parole e numero di slide nel campionario. Le skill incorporano il catalogo per usarlo direttamente in chat. Nel ricalco usare le composizioni come esempi di impaginazione e conservare testo e struttura secondo le [regole del ricalco](ricalco-del-webinar.md). I tre layout PowerPoint comuni forniscono la base per copertina, contenuto chiaro e contenuto scuro. Non inserire i codici di lavorazione nella pagina visibile. [Slide e infografiche](slide-e-infografiche.md)

| Composizione | Criterio di scelta |
| --- | --- |
| APERTURA | Titolo esatto del programma e inquadramento. Copertina senza parlato. |
| CONCETTO | Tesi, definizione o obiettivo e spiegazione vicina. |
| CASO | Episodio breve con una traccia di lettura. |
| CONFRONTO | Due versioni dello stesso aspetto, senza giudizio quando sono entrambe plausibili. |
| PASSI | Procedura operativa da due a quattro passaggi in ordine documentato. |
| CICLO | Da tre a cinque fasi ricorrenti collegate fino al ritorno alla prima. |
| FLUSSO | Da tre a cinque passaggi orizzontali per un percorso o una sequenza di decisione. |
| RELAZIONI | Collegamenti etichettati con direzione solo se sostenuta dalla fonte. |
| DATI | Valore, grafico o tabella con intestazioni e unità appropriate. |
| SCALA | Categorie in ordine. Un’eventuale selezione richiede un esempio risolto. |
| PROVA | Consegna senza indizi. Alternative equivalenti anche nella dimensione e nel peso tipografico. |
| RISCONTRO | Motivazione della scelta in una pagina di restituzione già prevista dalla scaletta. |
| SINTESI | Richiami conclusivi che non introducono contenuti nuovi. |

## 4. Procedura in chat e formato tecnico facoltativo

Confrontare il materiale direttamente con la versione approvata della scaletta. Controllare numerazione, sequenza, titoli, tipi, fonti e funzioni didattiche. Verificare le soluzioni riservate, la corrispondenza del parlato e la resa visiva sul documento effettivo. Correggere le discrepanze nel rispetto delle approvazioni.

Le strutture JSON seguenti documentano il formato per i collaudi esterni. Non generare trascrizioni JSON per impaginare o verificare una lezione ordinaria. Gli esempi non sono prerequisiti per la consegna.

### Esempio minimo per la verifica del formato

La trascrizione `scaletta.json` separa l’ordine approvato dalla redazione dei contenuti.

```json
{"version":"v01","slides":[
  {"slide_type":"copertina","title":"Osservazione educativa"},
  {"slide_type":"caso","title":"Durante il riordino"}
]}
```

Il file `deck.json` di prova mostra il formato senza simulare un’approvazione effettiva.

```json
{
  "meta":{"schema_version":"1.0","archetype":"didattica","language":"it","course_title":"Osservazione educativa","module":"Modulo 1","duration_min":2,"outline_version":"v01"},
  "slides":[
    {"slide_type":"copertina","title":"Osservazione educativa"},
    {"slide_type":"caso","title":"Durante il riordino","text":"Una persona raccoglie due oggetti e torna al tavolo.","focus":"L’ordine delle azioni.","sources":["Esempio redazionale, prova di formato v01, pagina 2."]}
  ]
}
```

### Corrispondenza del piano

| Composizione | Tipi dello schema |
| --- | --- |
| APERTURA | copertina, sezione |
| CONCETTO | concetto, obiettivi, elenco |
| PROVA | verifica, anche con una scala |
| RISCONTRO | riscontro |
| SCALA | scala |
| DATI | dato, grafico, tabella |
| CONFRONTO | confronto, confronto_neutro |
| PASSI | procedura |
| RELAZIONI | schema |
| CASO | caso |
| SINTESI | riepilogo, chiusura |

Il tipo registrato prevale sui suggerimenti del catalogo. Il piano riporta numero, tipo, composizione, ruoli e indicatori di neutralità. Il flag `scale_in_test` distingue una scala nella prova dalla presentazione di una scala. Una sezione interna conserva il parlato previsto. I dati della materia vengono dal solo profilo selezionato.

### Dati ammessi

Lo schema `deck.schema.json` usa JSON Schema 2020-12. Ogni oggetto rifiuta proprietà estranee. La durata deve essere positiva. Il pubblico può essere precisato in `meta.audience`. Ogni pagina ha `title` e `slide_type`. Conservare i rimandi in `sources` e il parlato in `notes`, di massimo 1.500 caratteri. Il JSON facoltativo non accetta parlato sulla copertina o sulla chiusura con contatti e non rappresenta le scene con l’avatar a tutto schermo. Per le lezioni che le includono, usare il percorso diretto in PowerPoint. Nel ricalco usare il percorso diretto in PowerPoint quando il formato facoltativo non può rappresentare tutti i contenuti originali.

| Tipo | Dati specifici e vincoli principali |
| --- | --- |
| `copertina` | Titolo fino a 70 caratteri, sottotitolo e riga di contesto facoltativi. |
| `obiettivi` | `objectives`, 2–4 obiettivi. |
| `sezione` | `number` da 1 a 99 e titolo fino a 50 caratteri. |
| `concetto` | Almeno uno tra `text`, `blocks` da 1 a 2 e `visual` nativo con testo alternativo. |
| `elenco` | `items`, 2–4 oggetti con `heading` e `text`, eventuale `concept`. |
| `procedura` | `steps`, 2–4 azioni con `heading` e `text`. |
| `confronto` | `wrong` e `right` contengono i ruoli opposti richiesti. |
| `confronto_neutro` | `left` e `right` con `label` e `text`, senza giudizio incorporato. |
| `dato` | `value`, `label`, `source` ed eventuale `context`. |
| `grafico` | `chart` con tipo bar, column, line o pie, categorie, serie e `alt`. Includere `takeaway` e `source`. |
| `tabella` | `headers`, `rows`, `alt`. Da 2 a 5 colonne e da 1 a 5 righe di dati. |
| `schema` | `diagram` con `diagram_type`, `nodes`, `edges` e `alt`. Gli indici dei nodi partono da zero. |
| `scala` | `text`, `categories` da 2 a 7 voci con `code` e `label`, eventuale codice `selected`. |
| `caso` | `text` e `focus`. |
| `verifica` | Un blocco `esercizio`. Per una scala neutra usare `scale` al posto delle opzioni. |
| `riscontro` | `exercise_slide` identifica una verifica precedente contando la copertina come 1. `answer` ed `explanation` sono visibili solo nella restituzione autorizzata. |
| `riepilogo` | Un blocco `ricorda`. |
| `chiusura` | `text` ed eventuali `contacts`. Può comparire solo in ultima posizione. |

## 5. Tracciabilità delle venti verifiche tecniche facoltative

I codici descrivono il validatore esterno. Un blocco del formato tecnico riguarda soltanto quella prova. Verificare comunque ogni eventuale problema reale nel materiale. I messaggi di esecuzione possono riunire più controlli sotto un codice di schema o aggiungere codici specifici per scaletta, dati e prove.

| ID | Trattamento nel collaudo facoltativo |
| --- | --- |
| V01 | Blocco se l’archetipo non appartiene al catalogo. Il piano confronta anche l’archetipo atteso. |
| V02 | Blocco delle chiavi estranee, incluse coordinate, font e colori, anche nei blocchi annidati. |
| V03 | Blocco per limiti di testo, stringhe prive di contenuto o tipi errati. Il numero di caratteri non garantisce la resa a video. |
| V04 | Massimo tre componenti. Il contratto restringe i blocchi di concetto a due, con eventuale riferimento separato. |
| V05 | Il formato facoltativo ammette al massimo quattro voci per elenchi e procedure. Senza ricalco, riesaminare in scaletta una sequenza più lunga. Nel ricalco mantenere ogni voce direttamente nel PowerPoint. |
| V06 | Un concetto richiede contenuto ma può essere solo tipografico. Nessun obbligo di aggiungere immagini decorative. |
| V07 | Testo alternativo obbligatorio per i supporti visivi previsti. La pertinenza va letta in revisione. |
| V08 | Coppia corretta e scorretta obbligatoria nel confronto risolto. Il confronto neutro usa un tipo separato. |
| V09 | Blocco per più di una segnalazione di attenzione in tre slide consecutive. Il §05 è più restrittivo del §08, che vieta due avvisi consecutivi. I contenuti necessari rimangono nel testo anche quando cambia il risalto. |
| V10 | Il riepilogo prima di ogni sezione non è obbligatorio. Prevale la sequenza autorizzata. |
| V11 | Nessun esercizio inserito a intervalli fissi. La frequenza si valuta in scaletta. Le prove e i riscontri devono corrispondere al piano. |
| V12 | Nel profilo normativo, alcune espressioni di obbligo richiedono `reference` o il blocco `riferimento_normativo`. Controllo lessicale, non verifica del diritto o della fonte. |
| V13 | Copertina unica all’inizio. Chiusura facoltativa e soltanto in fondo. Il JSON contiene 2–60 slide. |
| V14 | Obiettivi nelle prime tre pagine solo se previsti. Nessuna aggiunta automatica. |
| V15 | Avviso oltre due pagine consecutive dello stesso tipo. Controllare la motivazione registrata. |
| V16 | Foto e immagini esterne non sono campi ammessi dal contratto. Il logo del tema è separato. |
| V17 | Nessun prompt di generazione immagini. I campi di soggetto e stile sono esclusi. |
| V18 | Il confronto usa oggetti modificabili. Il confronto tra prompt illustrativi non è applicabile. |
| V19 | Diagrammi con 2–6 nodi da massimo 30 caratteri e collegamenti fra indici esistenti. |
| V20 | Lingue ammesse `it` ed `en`. Le etichette dei ruoli sono definite dal catalogo. |

Altri controlli rilevano dimensioni incompatibili nelle serie e nelle tabelle, categorie duplicate, selezioni inesistenti, opzioni sovrapposte a scale, riscontri senza prova precedente e alcuni indizi di risposta. Ispezionare comunque titoli, opzioni, oggetti, alternative testuali e note della copia distribuita. Il validatore non riconosce tutte le rivelazioni semantiche di una risposta.

## 6. Resa, verifica e rilascio

- Usare il formato 16:9 di 13,333 × 7,5 pollici. A 1920 × 1080 lasciare liberi gli ultimi 120 px per i sottotitoli. L’avatar rettangolare occupa i 480 px a destra in alto fino all’altezza registrata, normalmente 360 px. Applicare entrambe le riserve quando si sovrappongono.
- In ciascuno dei quattro angoli il cerchio ha diametro 250 px, dista 30 px dal bordo laterale e 50 px dal bordo alto o basso. Lasciare 24 px di margine attorno al rettangolo che contiene il cerchio. In alto a sinistra spostare logo, etichetta e titolo a destra della riserva, da x ≥ 304 px. In alto a destra far finire il titolo prima della riserva, a x ≤ 1616 px. Rispettare anche la riserva dei sottotitoli.
- Prima delle composizioni, chiedere nello stesso messaggio il tipo di avatar e le scene a tutto schermo quando entrambe le scelte mancano. Chiedere il lato o l’angolo solo se manca. Registrare tema, versione e le due scelte nello stato del corso. La posizione della lezione prevale sulla proposta del tema, che per il Neutro è `fascia-destra`. Per cambiare la posizione su una singola slide, usare l’editor di Presenta.
- Le due fasce laterali sono larghe 480 px (25%) a tutta altezza. Con il margine di 24 px, tenere titolo, logo, tabelle e altro contenuto entro x ≤ 1416 px (9,833 pollici) per `fascia-destra` oppure da x ≥ 504 px (3,500 pollici) per `fascia-sinistra`. Nelle fasce lasciare di norma solo il fondo e disegnare l’area dell’avatar solo nell’anteprima per lo staff. Con qualsiasi posizione, la copertina e le slide senza parlato usano tutta la larghezza.
- Le scene «Benvenuto» e «Conclusione» hanno fondo in tema, logo se disponibile e centro libero da x=504 a x=1416 px. Titolo a 40 pt su una riga con spaziatura normale e messaggio di massimo 12 parole ad almeno 20 pt occupano la colonna da x=48 a x=480 px, sopra i sottotitoli. Il parlato è nelle note. [Scelte per l’avatar e regole di impaginazione](slide-e-infografiche.md#scelte-per-lavatar)
- Il profilo editoriale propone 72, 46, 26 e 20 punti. Massimo quattro dimensioni e due famiglie, con i 40 pt del titolo delle scene fuori dal conteggio delle dimensioni. Tenere tutti i testi ad almeno 20 pt. Senza ricalco, prevedere un solo punto dominante e fino a sei righe effettive di corpo. Contrastare il testo almeno 4,5 a 1 e gli elementi grafici significativi almeno 3 a 1. Aggiungere parole o segni quando il colore comunica un esito.
- Il precontrollo XML facoltativo, esterno al plugin, rileva formato errato, file illeggibile, dimensioni esplicite troppo piccole e numero eccessivo di dimensioni. Elenca le famiglie dichiarate nel file, comprese quelle del tema e degli stili, e segnala come errori quelle fuori elenco. Segnala come errori anche il contenuto nella fascia laterale o nel margine e il testo delle scene fuori dalla colonna x=48–480 px. Riporta tra i rischi i messaggi delle scene oltre 12 parole, escluso il titolo, e gli ingombri nelle zone dell’avatar rettangolare o circolare. La copertina e le slide senza parlato sono esenti dal controllo della posizione. Per gli ingombri che il file non permette di ricostruire serve la verifica visiva.
- Correggere i caratteri fuori elenco nel PowerPoint prima dell’approvazione. Dopo la correzione, ricontrollare il file salvato e verificare ogni pagina renderizzata a grandezza reale e in miniatura con guide video, poi rimuovere le guide. Controllare leggibilità, contrasto, tagli, sovrapposizioni, ordine di lettura ed editabilità. Verificare che in ellissi, cerchi e altre forme non rettangolari resti un margine visibile intorno al testo, con frecce e punte fuori dal testo. Se il testo non entra, usare un rettangolo arrotondato più capiente. Riaprire il file, modificare un testo e una cella o un grafico, salvare una copia e riaprirla.
- Confrontare le note con il copione, ogni riscontro con la fonte e ogni slide con la scaletta. Nel ricalco confrontare anche i contenuti con ogni slide originale secondo «Controlli prima dell’approvazione». Prima di distribuire ai corsisti verificare l’assenza di soluzioni riservate anche nelle note. Indicare in chat le verifiche svolte e quelle in sospeso. Nel PowerPoint lasciare nelle note il solo parlato. Per i rimandi consultare il copione.
- Per la manutenzione, sincronizzare i riferimenti condivisi, verificare il catalogo ed eseguire le prove di classificazione, profili, validazione e controllo PowerPoint. Verificare nel contesto di destinazione la creazione dei file, la revisione delle pagine e il risultato video senza programmi ausiliari. I test unitari non dimostrano l’attivazione in chat o l’accesso alle cartelle private.

## 7. Mappa delle specifiche di partenza

L’indice generale, le nove sezioni tecniche e le sette schede di materia confluiscono in un solo modulo. La formazione scolastica riceve un ottavo archetipo specifico.

| Sezione | Integrazione e differenze |
| --- | --- |
| 01 · Architettura | Quattro fasi del plugin esistente. Nessun secondo plugin, servizio esterno o generatore parallelo. |
| 02 · Didattica | Un obiettivo per pagina, etichette vicine, segnalazione essenziale e riserve video. La leggibilità della videolezione prevale sulle dimensioni più piccole proposte per l’aula. |
| 03 · Catalogo | Sette archetipi di partenza, più didattica. Regole esplicite e gestione dei titoli brevi. |
| 04 · Valori grafici | Un catalogo comune per colori, caratteri, ruoli e composizioni preferite. Il tema approvato prevale entro i vincoli di Presenta. Nessuna personalizzazione grafica nel JSON dei contenuti. |
| 05 · Componenti | Otto ruoli e relative etichette in due lingue. Le cadenze didattiche rimangono subordinate alla scaletta. |
| 06 · Icone e immagini | Solo risorse autorizzate disponibili e schemi nativi. Nessuna chiamata a generatori, download obbligatorio o fotografia caricata dal JSON. |
| 07 · Istruzioni operative | Classificazione, progettazione e controllo integrati nelle fasi ordinarie. Nessun comando grafico aggiuntivo richiesto al docente. |
| 08 · Contratto | Schema esterno facoltativo, confronto diretto con la scaletta, tredici tipi iniziali e cinque estensioni. Tracciabilità V01–V20 nella sezione 5. |
| 09 · Qualità | Prove automatiche e revisione visiva distinte. Per il rilascio verificare almeno il 95% dei casi di classificazione concordati e nessun errore nei casi critici. Misurare separatamente il comportamento di Claude nella chat di destinazione. |
