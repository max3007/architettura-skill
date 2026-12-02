---
description: "Calcola la superficie lorda di una griglia di presa o espulsione d'aria in facciata o di un'apertura di ventilazione di un locale tecnico: portata, velocità di attraversamento ammessa o perdita di carico (dati dell'impiantista o del produttore), area libera percentuale della griglia, protezione dalla pioggia; e ne valuta l'impatto in facciata."
argument-hint: "<portata> <velocità o perdita ammessa> <dati della griglia>"
titolo: "Dimensiona griglia"
sintesi: "Superficie di una griglia o presa d'aria dalla portata e dai dati del produttore"
area: involucro-energia
tag: "Involucro, Impianti, Calcolo"
sostituisce: "size-louver"
---

# Dimensiona griglia

Le griglie diventano grandi quando l'area libera è bassa: decidere il modello prima del prospetto.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- portata in m³/h o m³/s
- velocità frontale o sull'area libera ammessa
- area libera % del modello scelto

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Area libera richiesta = Q / v.
2. Area lorda = area libera / percentuale libera.
3. Dimensioni proposte e impatto in prospetto.

## Formato di output

```markdown
**Area libera:** … m²  **Area lorda:** … m²  **Dimensioni:** … × …  **Nota sul prospetto:** …
```

## Vincoli

- Velocità e area libera da impiantista o scheda, non da memoria.
