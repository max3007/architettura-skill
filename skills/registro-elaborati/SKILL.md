---
name: registro-elaborati
description: "Tiene in un unico registro la storia di revisione ed emissione di ogni elaborato (tavole e relazioni): codice, titolo, scala, formato, revisione, data, motivo della revisione, destinatari ed emissioni (titolo edilizio, gara, cantiere, VVF, Soprintendenza), stato (in lavorazione, emesso, sostituito, annullato). Usare per \"elenco elaborati\", \"registro revisioni\", \"drawing log\", \"cosa abbiamo mandato e a chi\", \"tabella emissioni\". Produce l'elenco elaborati aggiornato per ogni emissione e la lettera di trasmissione (vedi /lettera-trasmissione)."
license: MIT
metadata:
  titolo: "Registro elaborati"
  sintesi: "Storia di revisione ed emissione di ogni tavola in un registro"
  area: "cantiere"
  tag: "Elaborati, Gestione documenti"
  sostituisce: "drawing-log"
---

# Registro elaborati

"Quale revisione ha l'impresa?" è una domanda che deve avere una risposta in
dieci secondi. Il registro la dà.

## Procedura

1. Crea `docs/elaborati/registro.md` da `assets/registro-elaborati-modello.md`.
2. **Elaborati**: una riga per codice con titolo, scala, formato, disciplina.
3. **Revisioni**: per ogni nuova revisione, lettera o numero, data, motivo
   (breve), autore.
4. **Emissioni**: data, destinatario, scopo (per approvazione, per costruzione,
   per informazione, per titolo edilizio), revisione emessa, mezzo (PEC, portale,
   piattaforma di condivisione) e protocollo.
5. **Viste**: elenco elaborati vigente per destinatario; elaborati sostituiti.
6. **Coerenza** con i cartigli: segnala discordanze (usa
   `segnalibri-tavole-pdf` per leggere i cartigli).

## Regole

- Nulla si cancella; gli elaborati annullati restano con lo stato.
- Una revisione emessa non si modifica: si emette la successiva.

## Risorse

`assets/registro-elaborati-modello.md` — modello del registro.
