---
name: dimensionamento-canali
description: "Dimensiona un tratto di canalizzazione d'aria per il progetto architettonico a partire dalla portata e dai limiti che l'utente fissa (velocità massima per il livello di rumore, perdita di carico unitaria, rapporto d'aspetto): sezione circolare o rettangolare equivalente, ingombro con isolamento e staffaggio, spazio per serrande tagliafuoco e ispezioni. Usare per \"dimensionare un canale\", \"sezione canale aria\", \"quanto spazio serve per il canale\", \"portata e velocità\", \"canale rettangolare equivalente\". Serve per gli ingombri in sezione; il progetto aeraulico spetta all'impiantista."
license: MIT
metadata:
  titolo: "Dimensionamento canali"
  sintesi: "Sezione e ingombro di un canale dalla portata e dai limiti che fissi"
  area: "strutture-impianti"
  tag: "Impianti, Calcolo, Coordinamento"
  sostituisce: "design-duct"
---

# Dimensionamento canali

Un canale non entra nel controsoffitto quando nessuno ha fatto la divisione
portata/velocità all'inizio. È un conto da cinque minuti.

## Procedura

1. **Dati**: portata (m³/h o m³/s, con fonte: impiantista o
   `progetto-ventilazione`), velocità massima ammessa (dall'impiantista o dalla
   fonte indicata, legata al rumore e al tipo di ambiente), eventuale perdita di
   carico unitaria.
2. **Sezione**: A = Q / v (con Q in m³/s). Circolare: D = √(4A/π), arrotondato
   al diametro commerciale superiore indicato dall'utente. Rettangolare: lati
   a × b con rapporto d'aspetto dichiarato (preferibilmente ≤ 3:1 o limite
   fornito); diametro equivalente per le perdite con la formula indicata.
3. **Ingombro**: sezione + isolamento (spessore da fornire) + flange e staffe;
   spazio libero sopra/sotto per montaggio.
4. **Accessori**: serrande tagliafuoco agli attraversamenti di compartimento
   (ispezionabili), silenziatori, botole.
5. **Output**: tabella per tratto con portata, velocità effettiva, sezione,
   ingombro totale.

## Errori da evitare

- Calcolare con la portata in m³/h come se fosse m³/s.
- Dimenticare isolamento e staffaggio nell'ingombro.
