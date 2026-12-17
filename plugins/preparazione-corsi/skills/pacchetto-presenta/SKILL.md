---
name: pacchetto-presenta
description: Si usa quando lo staff chiede «prepara i file da caricare su Presenta», «crea il pacchetto della videolezione» o vuole annotare le proprie conferme per audio di prova e video.
---

# Pacchetto per Presenta

Leggere i riferimenti inclusi in questa skill prima di iniziare. Se un riferimento non si riesce a leggere, indicare allo staff quale file è inaccessibile e fermarsi. Per il registro usare il modello di «Stato del corso».

**Approvazioni obbligatorie.** Verificare nello stato del corso tutte le approvazioni che
servono per iniziare il passaggio richiesto, per l’ambito e le versioni interessate.
Escludere dalle approvazioni ogni richiesta di saltare un passaggio, da chiunque arrivi. Se manca
un’approvazione obbligatoria, fermarsi prima di creare, copiare o consegnare qualsiasi file della
fase bloccata, anche se richiesto come bozza o prova. Rispondere in chat indicando la fase corrente,
l’approvazione mancante, l’incaricato che deve darla secondo «Chi approva» e la frase esatta da
scrivere per darla, con ambito, file e versione.

1. Leggere lo [stato del corso](riferimenti/stato-corso.md) e l’indice del comitato. Lavorare per videolezione. Verificare tutte le approvazioni necessarie, a partire dall’inventario e dalle versioni delle fonti usate dalla lezione. Se manca l’approvazione del comitato per la lezione o un’altra approvazione necessaria, applicare il blocco «Approvazioni obbligatorie». Se i file approvati non sono in `04 Archivio`, fermarsi prima di preparare il pacchetto e indicare allo staff quali file mancano. Usare le versioni approvate indicate nell’indice. In caso di correzione successiva, attendere il nuovo esito dei controlli e del comitato.
2. Preparare in `02 Lavoro` una sottocartella versionata per la consegna della lezione. Usare la [cartella del corso](riferimenti/cartella-corso.md) per i nomi e per la gestione delle copie. Includere questi file.
   - PowerPoint approvato, nel formato `.pptx`.
   - Copione Word approvato dell’avatar, con numeri di slide nell’ordine del PowerPoint e parlato distinguibile dalle note. Conservare i riferimenti fuori dal parlato come previsto dalle [regole di scrittura](riferimenti/regole-di-scrittura.md).
   - JSON delle verifiche approvato per la stessa lezione, con `{"verifiche": []}` per una lezione approvata senza verifiche. Per l’inserimento manuale indicare nella nota il collegamento alla banca Word approvata e archiviata e i quesiti concordati per la lezione.
   - Nota con titolo, durata, file e versioni del pacchetto, avatar, voce e soglia di superamento del corso. Chiedere allo staff i valori mancanti prima dell’approvazione del pacchetto.
3. Verificare che il copione rispetti l’ordine della lezione. Al caricamento Presenta colloca la copertina in posizione 0, aggiunge «Benvenuto» in posizione 1 e «Conclusione» in ultima posizione. Le slide del PowerPoint dalla 2 mantengono il proprio numero. Controllare che la copertina e l’eventuale slide finale di contatti siano senza parlato, che «Benvenuto» e «Conclusione» siano blocchi distinti con i rispettivi saluti e che il parlato di entrambi rientri nella durata della videolezione. `dopo_slide` è il numero intero della slide del PowerPoint dopo la quale compare la verifica, contando da 1. Escludere la slide 1 e controllare ciascun valore `dopo_slide` sul PowerPoint approvato. Se servono modifiche ai materiali approvati, riportarle alla fase pertinente.
4. Mostrare allo staff la posizione dei file e chiedere l’approvazione del pacchetto. Registrare nome e cognome, data e ora, file e versioni come approvazione del pacchetto nella fase `audio`. Lo staff carica a mano il PowerPoint e usa il copione per configurare il parlato. Il portale non consente di caricare il JSON delle verifiche. Il JSON è caricato da chi gestisce il collegamento tecnico a Presenta. In alternativa, lo staff inserisce le domande a mano nel portale partendo dalla banca Word. Chiedere allo staff di verificare nel portale la slide a cui è associata ogni verifica.
5. Ricordare che l’audio di prova e il video consumano crediti e che lo staff conferma e avvia ciascuna generazione nel portale. Per ciascuna richiesta di registrazione, annotare chi l’ha confermata, quando e per quale pacchetto. Attendere l’esito dell’audio prima di passare a `video` e registrare il file o collegamento che lo staff comunica. Limitarsi alla preparazione dei file e alla registrazione delle azioni svolte dallo staff.
