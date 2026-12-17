# iridia-corsi

Catalogo di plugin per Claude di IRIDIA S.R.L. Contiene `preparazione-corsi`: guida Claude nella preparazione
di un corso di formazione, dalle fonti (testi o registrazioni di webinar) fino ai materiali per Presenta.

I modelli grafici dei clienti non stanno in questo repository: si consegnano a parte.

## Installazione

In Claude Code esegui il comando seguente.

```text
/plugin install preparazione-corsi --marketplace MaxGiu67/iridia-corsi
```

L’installazione nell’app Claude è ancora da verificare.

## Manutenzione dei riferimenti

Modifica i documenti comuni in [riferimenti](plugins/preparazione-corsi/riferimenti). Dalla radice del catalogo, rigenera le copie incluse nelle skill e verificane la corrispondenza con gli originali.

```sh
python3 scripts/sincronizza.py
python3 scripts/verifica.py
```
