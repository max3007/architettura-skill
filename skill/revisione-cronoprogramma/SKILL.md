---
name: revisione-cronoprogramma
description: "Legge il cronoprogramma o il programma esecutivo dell'impresa per ciò che presuppone sul committente, sul progettista e sulla direzione lavori: date di approvazione di campionature e costruttivi, risposte ai chiarimenti, forniture a carico del committente, titoli e autorizzazioni, decisioni di finiture, accessi e interferenze, percorso critico e margini, durate irrealistiche, sovrapposizioni rischiose per la sicurezza. Usare per \"rivedi il cronoprogramma\", \"programma lavori dell'impresa\", \"Gantt\", \"cosa si aspetta da noi l'impresa\", \"percorso critico\". Restituisce l'elenco delle dipendenze verso il committente e la DL, con le date."
license: MIT
metadata:
  titolo: "Revisione cronoprogramma"
  sintesi: "Leggi il programma lavori per ciò che presuppone su di te"
  area: "cantiere"
  tag: "Cronoprogramma, Direzione lavori"
  sostituisce: "schedule-review"
---

# Revisione cronoprogramma

Un programma lavori approvato senza leggerlo diventa, in caso di ritardo, la
prova che il committente doveva approvare tutto entro date strette.

## Procedura

1. **Programma**: versione, data, rapporto con il cronoprogramma contrattuale.
2. **Dipendenze esterne**: ogni attività che dipende da committente, DL,
   progettista, enti (approvazioni, decisioni, forniture, autorizzazioni,
   allacci) con la data implicita.
3. **Percorso critico** e margini; attività critiche che dipendono da terzi.
4. **Realismo**: durate di lavorazioni note, stagionature, tempi di fornitura,
   periodi festivi, condizioni climatiche.
5. **Sicurezza**: sovrapposizioni di lavorazioni nella stessa area (input al CSE).
6. **Output**: tabella delle dipendenze `Attività | Cosa serve | Da chi | Entro |
   Fattibile?` e osservazioni da trasmettere.

## Errori da evitare

- Approvare il programma senza commentare le date di approvazione imposte.
