---
name: analisi-ritardi
description: "Capisce di chi è un ritardo prima che qualcuno scriva una lettera: cronoprogramma contrattuale e aggiornamenti, eventi (sospensioni e riprese con verbale, ordini di servizio, varianti, ritardi nelle approvazioni di campionature e costruttivi, maltempo, cause di forza maggiore, ritardi di fornitori), percorso critico, ritardi concorrenti, giorni richiesti e riconoscibili; per i lavori pubblici sospensioni, proroghe e penali secondo il D.Lgs. 36/2023 e il contratto. Usare per \"analisi del ritardo\", \"di chi è il ritardo\", \"proroga\", \"sospensione dei lavori\", \"penali\", \"l'impresa chiede più tempo\". Restituisce una cronologia ragionata con le responsabilità ipotizzate e i documenti a supporto."
license: MIT
metadata:
  titolo: "Analisi ritardi"
  sintesi: "Capisci di chi è il ritardo prima che qualcuno scriva una lettera"
  area: "cantiere"
  tag: "Direzione lavori, Contenzioso, Cronoprogramma"
  sostituisce: "delay-triage"
---

# Analisi ritardi

Dopo la prima lettera le posizioni si irrigidiscono. Prima conviene sapere,
con i documenti, quali giorni sono di chi.

## Procedura

1. **Riferimenti**: data di consegna dei lavori, tempo contrattuale, cronoprogramma
   contrattuale e aggiornamenti, clausole su sospensioni, proroghe, penali.
2. **Eventi** con data e documento: verbali di sospensione e ripresa, ordini di
   servizio, varianti, richieste di chiarimento e tempi di risposta, approvazioni
   campionature, condizioni meteo (dati), forniture.
3. **Percorso critico**: quali eventi hanno colpito attività critiche.
4. **Classificazione** per evento: imputabile all'impresa, al committente/DL/
   progettista, neutro (forza maggiore), concorrente.
5. **Giorni**: richiesti, riconoscibili con motivazione.
6. **Output**: cronologia, tabella eventi, sintesi delle responsabilità
   ipotizzate, documenti mancanti, prossimi passi (anche verso
   `gestione-contenzioso`).

## Errori da evitare

- Sommare i giorni di ritardo di attività non critiche.
- Riconoscere sospensioni senza verbale.
