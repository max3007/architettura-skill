---
name: ricerca-riferimenti
description: "Trova riferimenti architettonici per un concetto, una condizione o un problema di progetto (es. scuola su lotto stretto, corte in clima mediterraneo, recupero di un capannone, attacco a terra in pendio) e li documenta con fonte verificabile: autore, luogo, anno, pubblicazione o sito ufficiale, perché è pertinente. Con autorizzazione dell'utente può cercare sul web; altrimenti propone piste e lascia la verifica all'utente. Salva una scheda in docs/riferimenti/. Usare per \"trova riferimenti\", \"precedenti progettuali\", \"esempi di\", \"casi studio\", \"precedent\". Segnala come non verificato ciò che non ha una fonte."
license: MIT
metadata:
  titolo: "Ricerca riferimenti"
  sintesi: "Trova riferimenti per un concetto o una condizione, con fonte"
  area: "progettazione"
  tag: "Riferimenti, Concept, Ricerca"
  sostituisce: "precedent-finder"
---

# Ricerca riferimenti

I riferimenti migliori rispondono alla stessa condizione del progetto, non alla
stessa estetica. E vanno citati con una fonte, perché un dato sbagliato su
un'opera famosa si nota subito.

## Procedura

1. Indice: `python3 scripts/registro.py init --dir docs/riferimenti --titolo "Riferimenti" --colonne "Data,Condizione,Opera,Autore,Fonte,File"`
2. **Condizione** da cercare in termini di problema (sito, programma, clima,
   tecnica, vincolo), non di stile.
3. **Ricerca**: con autorizzazione, web (siti degli studi, riviste, archivi,
   pubblicazioni accademiche); senza, piste da verificare segnate come
   `da verificare`.
4. **Scheda** per opera: autore, luogo, anno, programma, perché è pertinente
   (una frase), cosa insegna al progetto, fonte con data di consultazione,
   affidabilità (`verificato`, `da verificare`).
5. **Sintesi**: 3–6 riferimenti ordinati per pertinenza, con la lezione principale.

## Regole

- Mai inventare dati di un'opera. Se la fonte manca, il dato manca.
- Preferire fonti primarie (studio, committente, pubblicazione).

## Errori da evitare

- Riferimenti scelti per l'immagine e non per la condizione.
