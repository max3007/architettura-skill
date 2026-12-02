---
name: lettura-computo
description: "Legge un documento di costo (computo metrico estimativo, stima sommaria, quadro economico, offerta, analisi prezzi, elenco prezzi) per ciò che esclude e ciò che assume: prezzario e anno di riferimento, voci a corpo, quantità non verificabili dagli elaborati, lavorazioni mancanti (demolizioni, smaltimenti, ponteggi, assistenze, allacci, sicurezza), oneri della sicurezza separati, spese generali e utile, IVA, imprevisti, coerenza tra computo, elenco prezzi e capitolato. Usare per \"leggi il computo\", \"cosa manca nel computo\", \"il quadro economico è completo?\", \"verifica la stima\". Restituisce esclusioni, assunzioni e rischi con la voce di riferimento."
license: MIT
metadata:
  titolo: "Lettura computo"
  sintesi: "Leggi un documento di costo per ciò che esclude e ciò che assume"
  area: "cantiere"
  tag: "Costi, Lettura documenti"
  sostituisce: "cost-reader"
---

# Lettura computo

Un computo sbagliato raramente ha errori di moltiplicazione. Ha voci mancanti,
quantità non verificabili e prezzi di un prezzario vecchio.

## Procedura

1. **Identificazione**: tipo di documento, autore, data, prezzario e anno,
   livello di progetto a cui si riferisce.
2. **Struttura**: categorie, numero voci, voci a corpo e loro peso sul totale.
3. **Esclusioni**: checklist di lavorazioni spesso dimenticate (demolizioni e
   rimozioni, trasporto e conferimento a discarica, ponteggi e opere
   provvisionali, assistenze murarie, allacci, sistemazioni esterne, pulizie,
   prove e collaudi, oneri della sicurezza).
4. **Assunzioni**: quantità da elaborati non presenti, percentuali, voci "a
   stima"; coerenza tra descrizione della voce e capitolato.
5. **Quadro economico**: somme a disposizione complete (spese tecniche,
   imprevisti, IVA, allacci, accantonamenti).
6. **Output**: elenco osservazioni con voce, effetto stimato (se calcolabile),
   domanda.

## Errori da evitare

- Fidarsi del totale senza aver guardato le voci a corpo.
