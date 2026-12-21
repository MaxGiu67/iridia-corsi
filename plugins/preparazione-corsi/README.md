# Preparazione corsi · 0.5.0

Il plugin guida lo staff dalle fonti su Google Drive al programma con il syllabus in un unico Word, alla scaletta e alla lezione con copione Word dell’avatar e PowerPoint. Per i webinar con le slide del relatore disponibili, Claude usa il ricalco per impostazione predefinita.

## Installazione

Il comando seguente in Claude Code recupera la versione del catalogo remoto. Per provare le modifiche locali dalla radice del progetto usa `claude --plugin-dir ./plugins/preparazione-corsi` in una nuova sessione.

```text
/plugin install preparazione-corsi --marketplace MaxGiu67/iridia-corsi
```

L’installazione nell’app Claude è ancora da verificare.

### Configurazione nell’app Claude

1. Se il plugin è nel catalogo della tua organizzazione, apri **Personalizza → Plugin** in Claude sul web o nell’app desktop, cerca `preparazione-corsi` e aggiungilo. Se lo staff ti ha fornito lo ZIP del plugin, usa il caricamento dei plugin personalizzati nella stessa sezione. [Guida ai plugin di Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
2. Attiva il connettore Google Drive e verifica di poter accedere alla cartella di lavoro del corso. Abilita la creazione e modifica dei file nell’app per leggere e produrre documenti con le skill integrate Word e PowerPoint. [Guida a Google Drive](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) · [Guida alla creazione di file](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude) · [Guida alle skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
3. Tieni a disposizione le fonti e i video su Drive, con gli eventuali «Appunti di Gemini». Metti le slide proiettate nel webinar nella cartella Drive della lezione come `.pptx`, Presentazioni Google o `.pdf`. Se il video è privo di trascrizione, Claude chiede il testo o un altro file utilizzabile e può chiedere di confermare l’uso degli Appunti. Se il cliente ha un tema, salvalo in `00 Modelli/tema.md` nella cartella Drive che raccoglie i corsi e indica lì il modello PowerPoint quando disponibile.
4. Per creare il progetto dalla chat, aggiungi Presenta in **Impostazioni → Connettori → Aggiungi connettore personalizzato** con l’indirizzo fornito da IRIDIA.

Per preparare lo ZIP, comprimi il **contenuto** della cartella del plugin. Lo ZIP ha `.claude-plugin/plugin.json` e `skills` alla radice. Ogni `SKILL.md` contiene le regole comuni in coda. [Formato dello ZIP](https://platform.claude.com/docs/en/manage-claude/plugins-api)

## Primo corso

Nella chat scrivi «Nuovo corso» e indica il titolo, le fonti, la cartella di Drive e chi approva per lo staff. Per riprendere da un’altra chat, scrivi «Riprendiamo il corso» e indica la cartella. Per scegliere una skill nella chat puoi anche aprire il menu **+** o digitare `/`.

Usa una sola chat alla volta per corso. Approva con una frase esplicita il programma con il syllabus, poi la scaletta e infine il copione e il PowerPoint della lezione. Per esempio «Approvo la lezione M01-L02, copione e PowerPoint v02». Claude registra file, versioni e approvazioni in `stato-corso`. Se Drive è in sola lettura, Claude consegna il registro aggiornato da caricare e attende la conferma del salvataggio.

### Ricalco di un webinar

Claude cerca le slide del relatore all’inizio della lezione e comunica quando userà il ricalco. Se mancano, le chiede una volta. Se confermi di non averle, prosegue dalla trascrizione e dagli eventuali «Appunti di Gemini» e per una lunga registrazione può proporre lezioni da 8–20 minuti.

Nel ricalco, Claude elenca le slide originali e i motivi delle esclusioni, prepara una slide per ogni originale incluso e collega il parlato al passo della trascrizione pertinente. Divide una singola slide solo su richiesta esplicita dello staff. La presentazione copre l’intero incontro didattico, anche oltre i 20 minuti. Puoi chiedere di dividerla in blocchi di slide consecutive, mantenendo il conteggio complessivo.

Il testo didattico resta sulla slide con le parole originali quando entra. Claude lo condensa solo se a 20 pt manca spazio anche dopo aver provato colonne, tabella o riquadri. In quel caso mantiene visibili tutte le voci didattiche, almeno in forma breve. Riporta il testo completo delle voci abbreviate nel parlato della stessa slide se il relatore le spiega o se sono essenziali, e annota nella scaletta cosa passa nel parlato e perché. Ricostruisce sulla stessa slide moduli e tabelle con struttura, intestazioni e spazi da compilare. Mantiene parti, relazioni ed etichette degli schemi.

Prima di chiedere l’approvazione, Claude controlla il filo logico, l’allineamento del parlato e la presenza dei contenuti originali. Verifica e mostra che il numero di slide ricalcate corrisponda al numero di originali inclusi. Conta a parte l’eventuale copertina di servizio e le scene scelte e motiva ogni divisione richiesta dallo staff. Corregge gli scostamenti e ripristina le voci assenti. Nella tabella mostra cosa è presente e cosa è passato nel parlato, con le spiegazioni tratte dal solo testo della slide e i riferimenti bibliografici da confermare. [Regole del ricalco](riferimenti/ricalco-del-webinar.md)

### Grafica delle videolezioni

Prima di scegliere le composizioni, Claude chiede il tipo di avatar e quali scene a tutto schermo includere nello stesso messaggio, quando servono entrambe le domande. Propone «Fascia laterale», «Riquadro in alto a destra» e «Cerchio». Consiglia la fascia e «Benvenuto e conclusione» e riprende la posizione già indicata nel tema o nel registro. Chiede il lato della fascia o uno dei quattro angoli del cerchio solo se manca. Riporta le scelte nella scaletta da approvare e le registra per proporle insieme alla lezione successiva. La posizione vale per tutta la lezione. Per cambiarla su una singola slide, usa l’editor di Presenta. Le fasce laterali lasciano libero un quarto delle slide con parlato. Le scene scelte sono slide del PowerPoint con il parlato nelle note. [Scelte per l’avatar](riferimenti/slide-e-infografiche.md#scelte-per-lavatar)

Alla prima lezione di un corso con un tema senza profilo, Claude chiede allo staff di scegliere «classico» o «editoriale» e rimanda al campionario. Il classico si applica finché il profilo è assente nel tema in uso. Per adottare il profilo editoriale, aggiungi la riga `| Profilo grafico | editoriale-v1 |` al tema e fai approvare nome e versione prima di usarla. Se lo staff dispone del file `Campionario-editoriale-v02.pptx`, può metterlo in `00 Modelli` per avere i collegamenti alle slide di esempio nelle scalette.

Per la conversione in Presenta, Claude usa Calibri, Cambria, Arial, Times New Roman o Courier New. Se il tema indica una famiglia diversa, applica la riserva ammessa o usa Calibri. Prima dell’approvazione controlla i caratteri nel PowerPoint salvato e comunica l’uso della riserva in una riga la prima volta nel corso. [Caratteri per Presenta](riferimenti/slide-e-infografiche.md#caratteri-per-presenta)

## Consegna della lezione

Claude consegna una cartella versionata con PowerPoint, copione Word e una nota di una pagina «Come proseguire su Presenta». Le note di ogni slide contengono solo il parlato approvato di quella slide.

Dopo la consegna Claude chiede «Vuoi creare il progetto in Presenta?». Se rispondi sì, Claude mostra i formati e gli avatar disponibili e, dopo la scelta dell’avatar, le voci compatibili. Conferma le scelte e la durata, proposta a partire dalla stima del copione e dalle durate disponibili in Presenta.

Apri il link ricevuto e carica il PowerPoint della consegna. A caricamento concluso, Claude controlla lo stato di importazione, indica le slide da verificare in caso di differenze nel parlato e ti passa il link all’editor. Se l’autorizzazione scade, ricollega Presenta dalle impostazioni dei connettori.

Per continuare a mano, segui «Come proseguire su Presenta». La nota spiega come importare il file e impostare le pause. Se il connettore non accetta la posizione o il tipo di scena, usa la nota per impostarli nell’editor sulle slide già importate. Lo staff controlla il testo, crea le domande in Presenta e si occupa di audio, video e SCORM.

I formati di lavoro sono descritti in [Stato del corso](riferimenti/stato-corso.md), [Cartella del corso](riferimenti/cartella-corso.md), [Regole di scrittura](riferimenti/regole-di-scrittura.md) e [Slide e infografiche](riferimenti/slide-e-infografiche.md).
