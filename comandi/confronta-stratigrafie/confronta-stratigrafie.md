---
description: "Affianca due o più stratigrafie d'involucro sui criteri indicati dall'utente (trasmittanza, sfasamento o trasmittanza periodica, spessore, peso, reazione al fuoco, isolamento acustico, rischio condensa, costo, carbonio incorporato, CAM, durabilità), con valori da schede e calcoli dichiarati."
argument-hint: "<stratigrafie> <criteri>"
titolo: "Confronta stratigrafie"
sintesi: "Più stratigrafie affiancate sui criteri che scegli"
area: involucro-energia
tag: "Involucro, Decisioni"
sostituisce: "compare-assembly"
---

# Confronta stratigrafie

Per una variante su un progetto già definito usa `confronto-involucro`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- stratigrafie complete dall'interno all'esterno, con spessori
- criteri e pesi scelti dal decisore
- schede dei materiali (λ, μ, densità, classe di reazione al fuoco, EPD se disponibile)

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Fissa criteri e pesi prima di compilare la tabella.
2. Per ogni stratigrafia ricava i valori con fonte: calcolo (`/calcola-trasmittanza`, `verifica-condensa`), scheda o rapporto di prova.
3. Compila la tabella e segnala i criteri dove una stratigrafia non raggiunge un requisito cogente (eliminatorio).
4. Osservazioni su posa, nodi e manutenzione che la tabella non mostra.

## Formato di output

```markdown
| Criterio | A | B | C | Fonte |
|---|---|---|---|---|
```

## Vincoli

- Valori da schede o calcoli dichiarati, mai da memoria.
