---
description: "Legge uno schema verticale degli impianti (montanti idrici, scarichi, gas, canne fumarie, colonne elettriche e dati, canali) e lo confronta con le piante: cavedi attraversati, spostamenti tra piani, diametri e ingombri, ispezioni, compartimentazioni attraversate."
argument-hint: "<documenti o dati> [domanda]"
titolo: "Spiega schema dei montanti"
sintesi: "Uno schema verticale degli impianti e dove non coincide con le piante"
area: strutture-impianti
tag: "Coordinamento, Spiegazione"
sostituisce: "explain-riser-diagram"
---

# Spiega schema dei montanti

Gli schemi verticali sono il punto in cui gli impianti si allineano o si spostano: trova dove non coincidono con le piante.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- schema dei montanti
- piante dei piani coinvolti

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Elenca i montanti e i piani serviti.
2. Verifica la posizione in ogni pianta.
3. Segnala spostamenti, cavedi mancanti, attraversamenti non trattati.

## Formato di output

```markdown
| Montante | Piani | Cavedio | Coerente con le piante? | Nota |
|---|---|---|---|---|
```

## Vincoli

- Nessun valore tecnico da memoria: dimensioni e dati vengono da schede, tavole o consulenti.
- Il risultato supporta il coordinamento e non sostituisce il progettista dell'impianto o della struttura.
