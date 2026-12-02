---
description: "Confronta più opzioni di massa per lo stesso lotto calcolando superficie lorda (secondo la definizione indicata), volume, altezza, numero di piani, superficie coperta, superficie netta stimata con coefficiente dichiarato, e rispetto dei limiti forniti (indice, copertura, altezza, distanze). Restituisce una tabella comparativa."
argument-hint: "<opzioni con dimensioni> [limiti del lotto]"
titolo: "Confronta volumetrie"
sintesi: "Opzioni di massa confrontate per SL, altezza e superficie netta"
area: progettazione
tag: "Fattibilità, Calcolo"
sostituisce: "test-massing"
---

# Confronta volumetrie

Per la capacità massima del lotto usa la skill `verifica-capacita-lotto`; questo comando confronta opzioni già disegnate.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- per ogni opzione: impronte per piano e altezze di interpiano
- definizioni di superficie e volume usate
- limiti del lotto con fonte
- coefficiente netto/lordo

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Calcola per opzione: SL, volume, superficie coperta, altezza, piani, netta.
2. Confronta con i limiti forniti.
3. Tabella e osservazioni.

## Formato di output

```markdown
| Opzione | SL | Volume | Sup. coperta | Altezza | Piani | Netta stimata | Limiti rispettati? |
|---|---|---|---|---|---|---|---|
```

## Vincoli

- Definizioni e limiti dichiarati con fonte.
- Coefficienti dichiarati come ipotesi.
