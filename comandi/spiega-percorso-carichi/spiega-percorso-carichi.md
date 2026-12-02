---
description: "Descrive in parole semplici il percorso dei carichi verticali e orizzontali in un edificio o in una parte (copertura, solai, travi, pilastri, setti, fondazioni), individua trasferimenti e discontinuità e cosa succede se si apre un varco, si toglie un muro o si aggiunge un piano."
argument-hint: "<documenti o dati> [domanda]"
titolo: "Spiega percorso dei carichi"
sintesi: "Come scendono i carichi dalla copertura alle fondazioni"
area: strutture-impianti
tag: "Coordinamento, Spiegazione"
sostituisce: "explain-load-path"
---

# Spiega percorso dei carichi

Utile per spiegare al committente o al team perché un muro non si può togliere senza intervento.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- piante e sezioni o descrizione della struttura
- modifica prevista (facoltativa)

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Descrivi il percorso verticale, poi quello orizzontale (sisma, vento).
2. Individua discontinuità e trasferimenti.
3. Effetto della modifica e cosa chiedere allo strutturista.

## Formato di output

```markdown
# Percorso dei carichi — <edificio>

**Verticali:** …
**Orizzontali:** …
**Punti critici:** …
**Effetto della modifica:** …
```

## Vincoli

- Nessun valore tecnico da memoria: dimensioni e dati vengono da schede, tavole o consulenti.
- Il risultato supporta il coordinamento e non sostituisce il progettista dell'impianto o della struttura.
