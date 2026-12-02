---
description: "Trova un prezzo unitario (voce di prezzario regionale) o un costo parametrico (euro/m² per tipologia) da una fonte che l'utente fornisce o autorizza a consultare (prezzario regionale vigente, prezzari DEI, banche dati dello studio, consuntivi), riportando codice, descrizione, unità, prezzo, anno e note di applicazione."
argument-hint: "<lavorazione o tipologia> <regione> [anno]"
titolo: "Cerca prezzo"
sintesi: "Un prezzo unitario o parametrico, citato con la fonte"
area: cantiere
tag: "Costi, Prezzari"
sostituisce: "lookup-cost"
---

# Cerca prezzo

Un prezzo senza fonte e anno non è un prezzo.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- lavorazione o tipologia
- regione e anno
- fonte o autorizzazione a consultarla

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Individua la voce più pertinente e alternative.
2. Riporta descrizione completa e note di capitolo.
3. Segnala differenze tra voce e lavorazione reale.

## Formato di output

```markdown
| Fonte | Anno | Codice | Descrizione | U.M. | Prezzo | Note |
|---|---|---|---|---|---|---|
```

## Vincoli

- Mai prezzi da memoria.
- Fonte, anno e codice sempre presenti; consultazione online solo su autorizzazione.
