---
description: "Somma gli ingombri di tutto ciò che passa in un cavedio impiantistico (tubazioni con isolamento, canali, colonne di scarico, canne fumarie, cavi e passerelle, distanze tra reti diverse) con i dati forniti, aggiunge gli spazi per montaggio, staffaggi e ispezione, e verifica la compartimentazione (cavedio compartimentato o sigillature a ogni solaio)."
argument-hint: "<documenti o dati> [domanda]"
titolo: "Dimensiona cavedio"
sintesi: "Somma ciò che deve stare in un cavedio, più lo spazio per posarlo e ispezionarlo"
area: strutture-impianti
tag: "Coordinamento, Calcolo"
sostituisce: "size-shaft"
---

# Dimensiona cavedio

Il cavedio sottodimensionato è un problema irreversibile: si decide al preliminare.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- elenco delle reti con dimensioni (diametri, isolamenti, sezioni)
- distanze minime tra reti indicate dagli impiantisti
- accesso per ispezione

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Somma per lato della sezione con le distanze.
2. Aggiungi montaggio e ispezione.
3. Indica la soluzione antincendio del cavedio.

## Formato di output

```markdown
| Rete | Dimensione | Isolamento | Ingombro | Distanze | Totale |
|---|---|---|---|---|---|

**Sezione netta minima:** … × …  **Ispezioni:** …  **Compartimentazione:** …
```

## Vincoli

- Nessun valore tecnico da memoria: dimensioni e dati vengono da schede, tavole o consulenti.
- Il risultato supporta il coordinamento e non sostituisce il progettista dell'impianto o della struttura.
