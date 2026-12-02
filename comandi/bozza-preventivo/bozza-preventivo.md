---
description: "Redige il preventivo scritto per un incarico professionale (obbligatorio ai sensi della L. 124/2017 e dell'ordinamento professionale): prestazioni per fase, esclusioni esplicite, compenso con spese, contributo previdenziale e IVA, tempi e dipendenze, estremi della polizza RC, validità. Coerente con l'equo compenso quando applicabile."
argument-hint: "<incarico> <prestazioni> <compenso>"
titolo: "Bozza preventivo"
sintesi: "Un preventivo d'onorario che dice cosa non è incluso"
area: studio
tag: "Compensi, Contratti"
sostituisce: "draft-proposal"
---

# Bozza preventivo

Per il disciplinare completo usa `disciplinare-incarico-builder`; per il calcolo `calcolo-compenso`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- incarico
- prestazioni
- compenso

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Struttura per fasi.
2. Esclusioni esplicite.
3. Condizioni essenziali.

## Formato di output

```markdown
# Preventivo — <incarico>

| Fase | Prestazioni | Compenso |
|---|---|---|

Escluso: …
Spese, contributo, IVA: …
Polizza RC: …
Validità: …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
