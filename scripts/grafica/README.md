# Utilità grafiche facoltative per la manutenzione

Questi programmi servono per prove tecniche separate su richiesta esplicita, in un ambiente già autorizzato. Sono esterni al plugin dal rilascio 0.1.10. Non vanno inclusi nello ZIP di distribuzione. In caso di permessi negati, interrompere la diagnostica senza ritentare o cercare percorsi alternativi. La lezione prosegue normalmente attraverso le istruzioni della chat.

Il classificatore e il controllo del file usano la libreria standard di Python 3.11. Per validazione e piano è richiesto anche `jsonschema` dalla versione 4.18. Il piano legge il catalogo statico del plugin. Eseguire i comandi seguenti solo per le prove tecniche dalla radice del progetto. Gli esempi di input sono nel paragrafo 4 delle [specifiche grafiche](../../plugins/preparazione-corsi/riferimenti/specifiche-grafica.md).

```sh
python3 scripts/grafica/classify_topic.py "Osservazione educativa" --objectives "Distinguere due azioni"
python3 scripts/grafica/validate_deck.py deck.json --scaletta scaletta.json
python3 scripts/grafica/piano_grafico.py deck.json --scaletta scaletta.json --archetipo didattica
python3 scripts/grafica/check_pptx.py lezione.pptx --avatar fascia-destra
python3 scripts/grafica/check_pptx.py lezione.pptx --avatar rettangolo --altezza 360
python3 scripts/grafica/check_pptx.py lezione.pptx --avatar cerchio-alto-dx
```

- Il classificatore accetta anche `--json FILE` o `--json -` con `title` e, facoltativamente, `objectives`, `index`, `text`. Restituisce `archetype`, `scores`, `reason`.
- Trascrivere la scaletta da una versione approvata indipendentemente dal file da controllare. Per le lezioni con scene a tutto schermo usare il confronto diretto con il PowerPoint, perché il formato JSON facoltativo non rappresenta queste slide.
- Il validatore confronta versione, numero, ordine, titoli e tipi. L’opzione alternativa `--solo-struttura` serve per la diagnosi e non conferma la corrispondenza alla scaletta. Uscita 0 per i controlli superati, 1 per violazioni, 2 per errori di lettura o argomenti. Gli avvisi vanno riesaminati.
- Passare al piano l’archetipo restituito dal classificatore. Il comando verifica struttura, corrispondenza alla scaletta e archetipo. Emette sullo standard output il profilo e il piano delle composizioni senza riportare i testi didattici. Il piano guida la skill `pptx`. I dati originali restano necessari per la redazione.
- Il controllo PowerPoint legge il pacchetto in sola lettura. Specificare la posizione effettiva con `fascia-destra`, `fascia-sinistra`, `rettangolo`, `cerchio-basso-sx`, `cerchio-basso-dx`, `cerchio-alto-sx` o `cerchio-alto-dx`. I valori `cerchio-sx` e `cerchio-dx` sono sinonimi dei due cerchi in basso. Il campo `avatar_px` riporta l’area dell’avatar prima di aggiungere il margine.
- Per i cerchi il controllo segnala come rischi gli ingombri nel rettangolo che contiene il cerchio, con 24 px di margine attorno. Per le due fasce aggiunge 24 px verso il contenuto e segnala gli ingombri come errori. La copertina e le slide senza parlato sono esenti dal controllo della posizione dell’avatar.
- Nelle scene «Benvenuto» e «Conclusione» il testo fuori dalla colonna x=48–480 px è un errore. Un messaggio oltre 12 parole, escluso il titolo, è un rischio. I 40 pt del titolo delle scene sono esclusi dal limite di quattro dimensioni.
- Per una slide ricalcata con titolo «Benvenuto» o «Conclusione» usare il nome «Ricalco» nel file PowerPoint per applicare il controllo ordinario della posizione.
- Il campo `caratteri_dichiarati` elenca le famiglie dichiarate nelle parti XML, compresi tema, schemi diapositiva, layout e stili. Una famiglia fuori elenco per Presenta produce un errore con le parti in cui compare. Correggere il file con la riserva ammessa indicata dal tema o con Calibri e ripetere il controllo. Un codice di uscita 0 indica l’assenza di errori tecnici bloccanti rilevati. La verifica del margine interno alle forme e del percorso delle frecce si svolge sulle anteprime.
