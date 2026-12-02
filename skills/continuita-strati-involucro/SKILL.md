---
name: continuita-strati-involucro
description: "Segue in una sezione o in un nodo i quattro strati di controllo dell'involucro (tenuta all'acqua, tenuta all'aria, controllo del vapore, isolamento termico) e trova dove si interrompono: attacchi a terra, solai e balconi, serramenti, cambi di sistema costruttivo, coperture e parapetti, attraversamenti, giunti. Usare per \"continuità degli strati\", \"tracciare la linea rossa\", \"ponti termici\", \"tenuta all'aria nel nodo\", \"dove entra l'acqua\", \"air barrier trace\". Per ogni nodo dice quale materiale porta ciascuno strato e cosa lo raccorda al successivo; segnala gli strati che 'saltano' e i materiali che svolgono funzioni non dichiarate."
license: MIT
metadata:
  titolo: "Continuità strati involucro"
  sintesi: "Segui acqua, aria, vapore e isolamento lungo la sezione e trova le rotture"
  area: "involucro-energia"
  tag: "Involucro, Dettagli, Ponti termici"
  sostituisce: "air-barrier-trace"
---

# Continuità strati involucro

Il metodo della "matita che non si stacca dal foglio": per ogni strato di
controllo si segue la linea lungo tutta la sezione. Dove la matita deve
staccarsi, c'è un problema.

## Procedura

1. **Sezione o nodi** forniti, con stratigrafie e materiali.
2. **Per ogni strato** (acqua, aria, vapore, isolamento) individua il materiale
   che lo porta in ogni tratto (es. aria: intonaco interno sulla muratura,
   membrana nel tetto in legno, nastro al serramento).
3. **Raccordi**: in ogni cambio di materiale, cosa collega i due tratti
   (nastro, sormonto incollato, sigillante, guaina) e se è compatibile.
4. **Rotture**: punti dove il raccordo manca, è impossibile da eseguire nella
   sequenza di cantiere o dipende da un materiale non idoneo.
5. **Output**:

| Nodo | Strato | Tratto A | Tratto B | Raccordo | Problema | Proposta |
|---|---|---|---|---|---|---|

## Errori da evitare

- Dare per scontata la tenuta all'aria di una muratura non intonacata dietro
  il controsoffitto o il cartongesso.
- Isolamento interrotto dal solaio del balcone.
