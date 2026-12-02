---
name: checklist-involucro
description: "Produce la checklist di controllo dell'involucro per la fase in corso (fattibilità, definitivo, esecutivo, cantiere) e per i sistemi presenti nel progetto (cappotto, facciata ventilata, facciata continua, coperture piane e a falde, interrati, serramenti): requisiti da fissare, verifiche da fare, nodi da disegnare, documenti da ottenere (ETA, rapporti di prova, schede), campionature e mock-up, controlli in cantiere e collaudi. Usare per \"checklist involucro\", \"cosa controllare nell'involucro\", \"lista di controllo facciate\", \"involucro per l'esecutivo\". Restituisce una checklist con stato e responsabile."
license: MIT
metadata:
  titolo: "Checklist involucro"
  sintesi: "La checklist dell'involucro per la fase e i sistemi che hai"
  area: "involucro-energia"
  tag: "Involucro, Verifica, Gestione progetto"
  sostituisce: "envelope-checklist"
---

# Checklist involucro

La checklist utile è quella filtrata: solo i sistemi che ci sono, solo la fase
in cui si è. Il resto è rumore.

## Procedura

1. **Fase** e **sistemi** presenti.
2. **Voci** per sistema e fase, tra queste famiglie:
   - requisiti fissati (energetici, acustici, fuoco, sicurezza, durabilità);
   - verifiche (trasmittanza, condensa, ponti termici, estate, fuoco facciate);
   - nodi disegnati (attacco a terra, serramenti, balconi, parapetti, giunti,
     attraversamenti, cambi di sistema);
   - documenti (ETA, DoP, rapporti di prova, schede, garanzie);
   - capitolato (posa qualificata, prove, campionature, mock-up);
   - cantiere (controlli per fase, test di tenuta, prove all'acqua).
3. **Stato** e **responsabile** per voce; data.
4. **Output** in Markdown o CSV, riutilizzabile alla fase successiva.

## Errori da evitare

- Checklist generica copiata da un progetto con altri sistemi.
