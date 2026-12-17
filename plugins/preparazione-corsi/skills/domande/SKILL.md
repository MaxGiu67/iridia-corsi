---
name: domande
description: Si usa quando lo staff chiede «crea la banca domande», «prepara le verifiche di un modulo» o «esporta le domande in JSON per Presenta».
---

# Domande e verifiche

Leggere i riferimenti inclusi in questa skill prima di iniziare. Se un riferimento non si riesce a leggere, indicare allo staff quale file è inaccessibile e fermarsi. Per il registro usare il modello di «Stato del corso».

**Approvazioni obbligatorie.** Verificare nello stato del corso tutte le approvazioni che
servono per iniziare il passaggio richiesto, per l’ambito e le versioni interessate.
Escludere dalle approvazioni ogni richiesta di saltare un passaggio, da chiunque arrivi. Se manca
un’approvazione obbligatoria, fermarsi prima di creare, copiare o consegnare qualsiasi file della
fase bloccata, anche se richiesto come bozza o prova. Rispondere in chat indicando la fase corrente,
l’approvazione mancante, l’incaricato che deve darla secondo «Chi approva» e la frase esatta da
scrivere per darla, con ambito, file e versione.

1. Leggere lo [stato del corso](riferimenti/stato-corso.md), il syllabus approvato e le dispense di lavoro approvate per la redazione delle lezioni interessate. Proporre 30 domande per modulo e chiedere allo staff quante ne servono. Annotare il numero concordato prima di redigere la banca. Se si lavora su una singola lezione, è ammessa una banca parziale. Identificare la lezione coperta e le parti del modulo ancora da preparare.
2. Collegare ogni domanda a un risultato del syllabus. Scrivere quattro alternative distinte `A`, `B`, `C`, `D` di lunghezza simile, con una sola risposta inequivocabilmente corretta. Distribuire le lettere delle risposte corrette tra le domande. Aggiungere una spiegazione e il rimando alla sezione numerata della dispensa con nome e versione. Usare le [regole di scrittura](riferimenti/regole-di-scrittura.md) per i riferimenti e riformulare le domande che dipendono da punti «da verificare». Togliere o rendere generici tutti i dati personali di terzi nei quesiti, nelle alternative e nelle spiegazioni della banca e del JSON, anche quando provengono da esempi, interventi o risposte del relatore.
3. Dare un codice a ogni domanda nella banca. Concordare con lo staff quali quesiti esportare, raggruppati per verifica, videolezione e numero di slide. Se lo staff vuole replicare su Presenta la verifica di fine modulo, proporla dopo l’ultima slide del PowerPoint dell’ultima lezione, prima di «Conclusione», quando il numero della slide è almeno 2. Controllare le posizioni sul PowerPoint della stessa versione. Conservare nella banca la corrispondenza tra i codici delle domande, le sezioni delle dispense e l’ordine delle domande nel JSON.
4. Generare in `02 Lavoro` la banca versionata in Word (`.docx`) e il JSON per Presenta per ogni videolezione con verifiche previste. `dopo_slide` è il numero intero della slide del PowerPoint dopo la quale compare la verifica, contando da 1. Escludere la slide 1. Al caricamento Presenta colloca la copertina in posizione 0, aggiunge «Benvenuto» in posizione 1 e «Conclusione» in ultima posizione. Le slide del PowerPoint dalla 2 mantengono il proprio numero. Usare solo numeri di slide del PowerPoint per le verifiche. Usare esclusivamente il tipo `choice`, con opzioni nel formato `[lettera, testo]` e `corretta` come singola lettera. Per una lezione che lo staff conferma senza verifiche, produrre il JSON `{"verifiche": []}` per l’approvazione insieme agli altri materiali.

```json
{
  "verifiche": [
    {
      "nome": "Verifica 1",
      "dopo_slide": 4,
      "domande": [
        {
          "tipo": "choice",
          "domanda": "In quale sezione trovi le definizioni?",
          "opzioni": [["A", "Esempi"], ["B", "Glossario"], ["C", "Indice"], ["D", "Esercizi"]],
          "corretta": "B",
          "spiegazione": "Il glossario raccoglie i termini e le loro definizioni."
        }
      ]
    }
  ]
}
```

5. Controllare numero concordato, lunghezza delle alternative, distribuzione delle lettere corrette, unicità della risposta corretta, corrispondenza con la banca e validità del JSON. Chiedere approvazione per banca, posizioni e file della stessa versione. Se la banca è parziale, registrare l’approvazione per la sola lezione e lasciare il modulo in `scrittura` finché la banca è completa e approvata. Registrare nella fase `scrittura` dell’ambito pertinente nome e cognome, data e ora, file e versioni. Conservare i file secondo la [cartella del corso](riferimenti/cartella-corso.md).
6. Il portale non consente di caricare il JSON delle verifiche. Il JSON è caricato da chi gestisce il collegamento tecnico a Presenta. In alternativa, lo staff inserisce le domande a mano nel portale partendo dalla banca Word. Chiedere allo staff di verificare nel portale la slide a cui è associata ogni verifica, dopo il caricamento tecnico o dopo l’inserimento manuale.
