---
name: progetto-involucro
description: "Decide cosa deve essere ogni faccia dell'edificio prima di dettagliarne una: per ogni orientamento e parte (pareti, coperture, basamento, serramenti) i requisiti energetici (zona climatica e trasmittanze, controllo solare estivo), acustici (rumore esterno), antincendio (facciate), meccanici (vento, urti), di sicurezza (vetri), estetici e paesaggistici, di manutenzione e durabilità, di costo; poi le famiglie di soluzione coerenti (muratura con cappotto, facciata ventilata, legno, facciata continua, involucro storico) e il rapporto pieni/vuoti. Usare per \"progettare l'involucro\", \"strategia di facciata\", \"requisiti dell'involucro\", \"scelta del sistema di facciata\". Restituisce una matrice requisiti per faccia."
license: MIT
metadata:
  titolo: "Progetto involucro"
  sintesi: "Decidi cosa deve essere ogni faccia prima di dettagliarne una"
  area: "involucro-energia"
  tag: "Involucro, Concept, Energia"
  sostituisce: "design-envelope"
---

# Progetto involucro

Una facciata a sud su strada rumorosa e una a nord su cortile hanno requisiti
diversi. Scriverli faccia per faccia evita di applicare a tutto l'edificio la
soluzione che serviva a una parte sola.

## Procedura

1. **Facce**: elenca le parti dell'involucro per orientamento e situazione
   (strada, cortile, confine, copertura, basamento, interrato).
2. **Requisiti** per faccia, con fonte:
   energetici (`zona-climatica`), controllo solare estivo (schermature,
   fattore g, massa), acustici (classificazione acustica e DPCM 5/12/97),
   antincendio (guida tecnica VVF per le facciate, distanze tra aperture),
   sicurezza dei vetri, vento, paesaggio, manutenzione (`manutenzione-facciate`).
3. **Pieni/vuoti** per faccia: equilibrio tra luce, apporti, dispersioni,
   surriscaldamento.
4. **Famiglie di soluzione** con pro e contro e costo relativo.
5. **Output**: matrice facce × requisiti, soluzione proposta per faccia,
   nodi critici tra soluzioni diverse (`progetto-giunti`).

## Errori da evitare

- Stessa percentuale vetrata su tutti i fronti.
- Scegliere il sistema di facciata prima di conoscere la regola antincendio.
