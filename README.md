# iridia-corsi

Catalogo di plugin per Claude di IRIDIA S.R.L. Contiene `preparazione-corsi`: guida Claude nella preparazione
di un corso di formazione, dalle fonti (testi o registrazioni di webinar) fino ai materiali per Presenta.

I modelli grafici dei clienti non stanno in questo repository: si consegnano a parte.

La versione 0.1.13 porta a tredici le composizioni di `editoriale-v1` con **Ciclo** e **Flusso con frecce**. Il catalogo indica misure, ruoli dei colori, limiti di parole e la slide corrispondente nel campionario. Le scalette per l’approvazione collegano gli esempi quando il campionario è in `00 Modelli` su Drive.

## Installazione

Il comando seguente in Claude Code recupera la versione del catalogo remoto. Per provare le modifiche locali dalla radice del progetto usa `claude --plugin-dir ./plugins/preparazione-corsi` in una nuova sessione.

```text
/plugin install preparazione-corsi --marketplace MaxGiu67/iridia-corsi
```

L’installazione nell’app Claude è ancora da verificare.

## Manutenzione dei riferimenti

Modifica i documenti comuni in [riferimenti](plugins/preparazione-corsi/riferimenti). Dalla radice del catalogo, rigenera i blocchi in coda agli `SKILL.md` e verificane la corrispondenza con gli originali.

```sh
python3 scripts/sincronizza.py
python3 scripts/verifica.py
```

## Verifica della grafica delle videolezioni

Il profilo `editoriale-v1` usa il confronto diretto con la scaletta e la revisione del file. Le quattro [utilità grafiche facoltative](scripts/grafica/README.md) sono disponibili ai manutentori fuori dal plugin. Per lo ZIP si distribuisce solo il contenuto della cartella del plugin con la licenza del progetto. I dettagli sono nelle [specifiche del modulo grafico](plugins/preparazione-corsi/riferimenti/specifiche-grafica.md). Per le prove usare Python 3.11 e jsonschema da 4.18.

```sh
python3 -B -m unittest discover -s scripts -p 'test_*.py'
claude plugin validate ./plugins/preparazione-corsi --strict
claude plugin validate . --strict
```
