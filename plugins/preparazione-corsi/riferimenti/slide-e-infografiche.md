# Slide e infografiche

Per creare il PowerPoint, usare la skill `pptx` di Claude disponibile nell’ambiente e seguirne le indicazioni di design e di controllo visivo. Applicare anche le regole qui sotto per le videolezioni.

## Formato e aree riservate

- Impostare il PowerPoint in formato 16:9, 13,333 × 7,5 pollici, e riservare la zona avatar indicata dal tema.
- A 1920×1080 l’avatar circolare ha un diametro di 250 px. Riservare lo spazio nell’angolo inferiore indicato dal tema, con il cerchio a 30 px dal bordo laterale e a 50 px dal fondo. Per l’avatar rettangolare riservare in alto a destra il 25% della larghezza della slide (480 px). Usare l’altezza indicata nel tema o, se assente, 360 px (rapporto 4:3).
- A 1920×1080 lasciare la zona avatar e la fascia inferiore di 120 px per i sottotitoli libere da testo ed elementi importanti. Applicare entrambe le riserve quando le aree si intersecano.

## Tipografia, spazio e composizione

| Ruolo | Dimensione |
| --- | --- |
| Titolo di copertina | 72–96 pt |
| Titolo di sezione | 54–72 pt |
| Titolo di slide | 44–54 pt |
| Corpo grande | 32–36 pt |
| Corpo | 24–28 pt |

- Tenere tutti i testi ad almeno 20 pt, comprese didascalie ed etichette. Usare al massimo due famiglie di caratteri e quattro dimensioni per lezione. Riutilizzare la stessa dimensione per più ruoli quando gli intervalli lo consentono. Usare un’interlinea da 1,1 a 1,5.
- A 1920×1080 prevedere margini di 100–120 px, 60–80 px sotto il titolo, 40–60 px tra sezioni e 20–30 px di spazio interno agli elementi. Adattare le spaziature alla composizione rispettando le aree riservate.
- Sviluppare una sola idea per slide e usare al massimo sei righe di corpo, contando gli a capo effettivi. Accorciare il testo o distribuirlo su più slide nella scaletta mantenendo la durata approvata. Se la scaletta è già approvata, sottoporre la nuova versione allo staff prima di usarla.
- Usare un contrasto di almeno 4,5:1 rispetto al fondo effettivo e il colore d’accento solo per evidenziare. Accompagnare il colore con una parola, un simbolo o una forma quando comunica un significato.
- Variare il tipo di slide secondo l’obiettivo didattico. Evitare immagini scaricate. In questa versione non si generano illustrazioni. Per rappresentare relazioni o dati, costruire schemi con forme native basati sulle fonti.

## Livello atteso

- Aprire ogni lezione con una copertina su fondo scuro, un titolo grande e un motivo grafico astratto costruito con forme, per esempio cerchi concentrici, punti e linee. Prevedere almeno una slide su fondo scuro a metà lezione per un’attività o una sintesi.
- Inserire il logo del cliente, quando disponibile, nei layout. Tenerlo piccolo e collocarlo su una targa chiara nei layout scuri, copertina compresa. Accanto al logo, usare un’etichetta di sezione a pillola con simbolo. Mantenerne forma, stile e posizione per tutta la lezione e usare lo stesso testo e simbolo per le slide della stessa sezione. Se il tema è senza logo, mantenere la pillola nella stessa zona.
- Nei contenuti su fondo chiaro usare schede bianche con angoli arrotondati e ombra leggera. Inserire le icone in cerchi pieni colorati e disegnarle con forme native o come PNG con Pillow, mantenendo stile e peso del tratto coerenti. Sotto il titolo delle slide di contenuto, inserire un sottotitolo-chiave in colore primario. Se il primario non raggiunge il contrasto richiesto sul fondo, usare una sua variante che lo raggiunga.
- Rappresentare le sequenze con un nastro di frecce piene a chevron. Mettere i valori delle scale, i numeri e le lettere in grande dentro riquadri. Nei confronti tra esiti positivi e negativi, usare ✓ in un cerchio verde e ✕ in un cerchio rosso, ciascuno accompagnato da una parola che ne chiarisca il significato. Nelle mappe usare un nodo centrale ellittico pieno e collegamenti spessi.
- Costruire il PowerPoint come «structured deck» secondo la skill `pptx`. Scrivere il tema nel file con nome, caratteri e colori. Usare tre layout PowerPoint, uno per la copertina, uno per il contenuto chiaro e uno per il contenuto scuro. Inserire i titoli nei segnaposto dei layout e raggruppare le slide in sezioni PowerPoint secondo la sequenza didattica. Riportare il parlato del copione nelle note del relatore della slide corrispondente. Le scene aggiunte da Presenta hanno blocchi propri nel copione.
- Prima della consegna, confrontare struttura e anteprime del PowerPoint con tutti i criteri applicabili di «Livello atteso». Rifare le slide che non li rispettano anche quando il testo è leggibile, quindi ripetere la verifica sul file aggiornato.

## Tema del cliente

Cercare `00 Modelli/tema.md` nella cartella che raccoglie i corsi su Drive. Conservare il tema e i suoi materiali nel Drive del cliente, fuori dal plugin e dal repository.

| Campo di `tema.md` | Dati da leggere |
| --- | --- |
| Versione | Identificativo univoco della versione del tema. |
| Colori | Un valore esadecimale per ciascuno dei ruoli primario, accento, testo, fondo chiaro, fondo scuro, errore e corretto. |
| Caratteri | Carattere per titoli e per corpo, con il carattere di riserva per ciascuno. |
| Posizione dell’avatar | Cerchio in basso a sinistra o a destra, oppure rettangolo in alto a destra con l’eventuale altezza. |
| Logo | File o collegamento Drive, se disponibile. |
| Modello PowerPoint | File o collegamento Drive e versione, se disponibile. |

Se il tema manca e il registro non ne indica uno in uso, adottare il tema **Neutro v01** e comunicarlo allo staff. Usare come primario `#17324D`, accento `#05646A`, testo `#17212B`, fondo chiaro `#F7F9FC`, fondo scuro `#17324D`, errore `#A12633` e corretto `#21643A`. Usare Aptos Display per i titoli e Aptos per il corpo, con Arial come riserva per entrambi. Usare il testo scuro e gli accenti su fondo chiaro e il colore del fondo chiaro per il testo su fondo scuro. Posizionare l’avatar circolare in basso a destra. Il tema neutro è senza logo e si può usare con un modello PowerPoint già concordato, se disponibile.

Alla prima adozione compilare «Tema slide in uso» con nome, file o collegamento, versione e posizione dell’avatar. Per il tema neutro indicare questo riferimento al posto del file Drive. Per sostituire il tema o adottarne una nuova versione, ottenere l’approvazione esplicita di una persona incaricata in «Chi approva» prima di aggiornare il registro. Annotare nello storico chi ha approvato, quando e quale versione. Fino a quel momento usare la versione registrata. Se la presenza del tema su Drive non è verificabile o la versione registrata non è accessibile, chiedere allo staff il file pertinente.

## Tipi di slide suggeriti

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

## Dalla scaletta alla verifica del PowerPoint

1. Per ogni slide, indicare nella colonna «Componente» il tipo di slide previsto in base all’obiettivo didattico. Usare come guida i tipi suggeriti e prevedere lo stesso tipo per al massimo due slide consecutive, salvo motivazione annotata nella scaletta. Indicare nella stessa colonna quale attività o sintesi a metà lezione avrà il fondo scuro. Se la scaletta è già approvata e manca questa indicazione, usare il fondo scuro per un’attività o una sintesi già prevista a metà lezione. Se occorre intervenire sulla sequenza didattica o sui contenuti approvati, sottoporre allo staff la scaletta aggiornata prima di usarla. Le scene che Presenta aggiunge hanno voci a parte.
2. Nella chat del cliente, creare il file `.pptx` seguendo la skill `pptx` e «Livello atteso». Partire dal modello del cliente quando presente e adattare le composizioni al tema in uso e alle aree riservate. Applicare i caratteri di riserva del tema quando servono, entro il limite di due famiglie. Costruire testo e schemi come elementi nativi modificabili. Seguire tipi, numeri e sequenza della scaletta e conservare titolo e durata del programma.
3. Riportare nelle note della slide la fonte di ogni elemento visivo con contenuto. Associare il rimando, con versione e passo, all’etichetta o alla posizione dell’elemento. Marcare gli esempi aggiunti come «esempio redazionale» e citare il riscontro per le eventuali affermazioni fattuali. Riportare nelle note della copertina la versione del tema e la posizione dell’avatar usate per il file.
4. Ispezionare ogni slide seguendo la verifica visiva della skill `pptx` e «Livello atteso». Verificare che il testo sia leggibile senza tagli o sovrapposizioni e che zona avatar e fascia sottotitoli siano libere. Controllare nel file la dimensione minima del testo e i limiti di famiglie e dimensioni nell’intera lezione. Verificare il contrasto di testi, icone e dati rispetto al fondo effettivo e accertare che il colore sia accompagnato da parole, simboli o forme quando comunica un significato. Elencare l’esito e gli eventuali rilievi per slide, indicando file e versione. Se non è possibile vedere le slide, dichiararlo, chiedere allo staff di eseguire la verifica indicando i controlli in sospeso e attenderne l’esito prima della consegna.
