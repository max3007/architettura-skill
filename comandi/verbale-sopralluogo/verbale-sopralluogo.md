---
description: "Redige il verbale di una visita in cantiere della direzione lavori o del progettista: data e ora, presenti, condizioni, lavorazioni in corso, osservazioni numerate con foto e posizione, non conformità rilevate, disposizioni impartite, documenti richiesti, prossima visita."
argument-hint: "<data> <presenti> <osservazioni e foto>"
titolo: "Verbale di sopralluogo"
sintesi: "Un verbale di visita in cantiere con foto e osservazioni"
area: cantiere
tag: "Direzione lavori, Cantiere"
sostituisce: "create-site-visit-report"
---

# Verbale di sopralluogo

Un verbale scritto il giorno stesso vale più di dieci ricordi.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- data, ora, presenti, condizioni meteo
- osservazioni e foto
- disposizioni

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Ordina le osservazioni per area.
2. Distingui osservazioni, non conformità e disposizioni.
3. Collega le foto.

## Formato di output

```markdown
# Verbale di sopralluogo n. <n> — <data>

Presenti: …

| # | Area | Osservazione | Foto | Tipo | Azione | Entro |
|---|---|---|---|---|---|---|

Disposizioni: …
Prossima visita: …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
