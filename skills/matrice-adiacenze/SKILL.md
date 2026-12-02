---
name: matrice-adiacenze
description: "Costruisce la matrice delle adiacenze di un programma funzionale a partire da chi e cosa si sposta davvero tra gli spazi (persone, materiali, rifiuti, pazienti, merci, frequenza e criticità), non da chi dichiara di voler stare vicino a chi. Usare per \"matrice delle adiacenze\", \"relazioni funzionali\", \"diagramma a bolle\", \"cosa deve stare vicino a cosa\", \"organigramma spaziale\". Produce matrice pesata, elenco delle adiacenze obbligatorie, vietate e desiderabili, e un diagramma testuale delle relazioni; segnala le richieste del committente non supportate da un flusso."
license: MIT
metadata:
  titolo: "Matrice adiacenze"
  sintesi: "La matrice nasce da chi si sposta davvero, non da chi vuole stare vicino"
  area: "progettazione"
  tag: "Programma, Concept, Distribuzione"
  sostituisce: "adjacency-matrix"
---

# Matrice adiacenze

Le interviste producono desideri di vicinanza; i flussi producono adiacenze. Le
due cose coincidono meno di quanto si pensi, e il progetto si regge sulle seconde.

## Ambito e limiti — leggere prima

**Cosa fa.** Raccoglie i flussi tra gli spazi del programma, li pesa per
frequenza e criticità, costruisce la matrice e la classifica. **Non fa** il
layout (vedi `diagramma-distribuzione-piani`, `revisione-pianta`); non inventa
flussi: li chiede.

## Procedura

1. **Spazi.** Elenco dal programma (`programma-spazi` o documento fornito).
2. **Flussi.** Per ogni coppia rilevante: cosa si muove (persone di quale
   categoria, materiali, sporco/pulito, riservato/pubblico), frequenza (ora,
   giorno, settimana), criticità (sicurezza, igiene, riservatezza, tempo).
   Fonte: osservazione, intervista, normativa di settore (es. percorsi
   sporco/pulito in sanità o ristorazione).
3. **Peso.** Frequenza × criticità su scala dichiarata (es. 0–3 × 1–3).
4. **Classificazione.** `obbligatoria` (norma o processo), `forte`,
   `desiderabile`, `indifferente`, `da separare` (flussi che non devono
   incrociarsi).
5. **Output.** Matrice triangolare con pesi; elenco delle adiacenze obbligatorie
   e delle separazioni con il motivo; richieste dichiarate senza flusso; cluster
   di spazi che dovrebbero stare sullo stesso livello.

## Regole

- Ogni adiacenza forte ha il suo flusso scritto.
- Le separazioni contano quanto le vicinanze.

## Errori da evitare

- Pesare l'ufficio del direttore come una cucina di produzione perché "importante".
- Dimenticare i flussi di servizio (rifiuti, merci, pulizie).
