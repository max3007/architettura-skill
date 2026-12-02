---
name: indice-capitolato-builder
description: "Costruisce l'indice del capitolato speciale d'appalto (parte tecnica: qualità dei materiali e modalità di esecuzione) che serve davvero a questo progetto, partendo dagli elaborati che ha: lavorazioni presenti nelle tavole e nel computo, sistemi e prodotti da descrivere, prestazioni e norme di riferimento, prove e campionature, CAM da tradurre in prescrizioni; segnala sezioni del capitolato tipo non pertinenti e lavorazioni presenti nei disegni senza sezione. Usare per \"indice del capitolato\", \"struttura del capitolato\", \"capitolato speciale d'appalto\", \"disciplinare descrittivo e prestazionale\", \"spec outline\". Collega ogni sezione alle voci del computo."
license: MIT
metadata:
  titolo: "Indice capitolato builder"
  sintesi: "L'indice del capitolato che serve a questo progetto, dagli elaborati"
  area: "cantiere"
  tag: "Capitolati, Gare, Elaborati"
  sostituisce: "spec-outline-builder"
---

# Indice capitolato builder

In Italia non esiste un sistema di codifica unico come il MasterFormat
americano: il capitolato si struttura per categorie di lavorazioni, spesso
seguendo il prezzario regionale. L'importante è che ogni lavorazione presente
nei disegni abbia la sua sezione, e nessuna sezione descriva lavori che non ci sono.

## Procedura

1. **Struttura** di riferimento: capitolato tipo dello studio o della stazione
   appaltante, capitoli del prezzario regionale, parte amministrativa e tecnica.
2. **Lavorazioni** dagli elaborati e dal computo: elenco per categoria.
3. **Indice** proposto: per ogni sezione, lavorazioni coperte, voci di computo
   collegate, norme di prodotto e di posa, prove e campionature, criteri CAM.
4. **Controllo**: lavorazioni senza sezione; sezioni senza lavorazioni; sezioni
   che citano norme ritirate.
5. **Output**: indice con collegamenti, lista delle sezioni da scrivere
   (`/voce-capitolato` per i singoli prodotti).

## Errori da evitare

- Copiare un capitolato di un altro progetto con lavorazioni che qui non ci sono.
