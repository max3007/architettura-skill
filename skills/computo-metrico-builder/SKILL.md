---
name: computo-metrico-builder
description: "Imposta e controlla un computo metrico estimativo a partire dagli elaborati: struttura per categorie di lavorazioni (anche in coerenza con le categorie SOA OG/OS), voci collegate al prezzario regionale indicato dall'utente (codice, descrizione, unità, prezzo, anno), misure con il foglio di calcolo delle quantità tracciabile (tavola, locale, formula), voci da analisi prezzi con costi elementari dichiarati, oneri della sicurezza separati, riepilogo per categorie e quadro economico. Usare per \"computo metrico\", \"computo estimativo\", \"misure dalle tavole\", \"voci del prezzario\", \"analisi nuovi prezzi\". Le quantità si derivano da misure dichiarate, non da stime a occhio."
license: MIT
metadata:
  titolo: "Computo metrico builder"
  sintesi: "Imposta un computo metrico tracciabile, voce per voce, dagli elaborati"
  area: "cantiere"
  tag: "Costi, Computo, Prezzari"
---

# Computo metrico builder

Un computo affidabile è un computo tracciabile: per ogni quantità si sa da
quale tavola, quale locale e quale formula viene.

## Procedura

1. **Prezzario** di riferimento (regione, anno, eventuali aggiornamenti) e
   regole di misurazione delle voci (descrizione della voce e note di
   capitolo del prezzario).
2. **Struttura**: categorie di lavorazioni (demolizioni, scavi, strutture,
   murature, impermeabilizzazioni, isolamenti, intonaci, pavimenti, serramenti,
   impianti…), con indicazione della categoria SOA prevalente e scorporabili.
3. **Voci**: codice prezzario, descrizione (eventualmente integrata), unità,
   prezzo; per voci non presenti, analisi prezzi con costi elementari,
   spese generali e utile dichiarati.
4. **Misure**: foglio delle quantità `Voce | Tavola | Locale/elemento | Formula |
   Quantità`, con detrazioni (vuoti) secondo le regole del prezzario.
5. **Sicurezza**: oneri della sicurezza (dal PSC) separati e non soggetti a ribasso.
6. **Riepilogo** per categoria, incidenza della manodopera se richiesta, quadro
   economico (`riconciliazione-budget`).
7. **Controlli**: voci senza misure, misure senza voce, lavorazioni presenti
   nelle tavole e assenti nel computo (`lettura-computo`).

## Errori da evitare

- Prezzario di un anno precedente senza dichiararlo.
- Voci "a corpo" per lavorazioni misurabili.
