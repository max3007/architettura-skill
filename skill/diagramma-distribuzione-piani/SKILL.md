---
name: diagramma-distribuzione-piani
description: "Distribuisce il programma sui piani rispetto a ciò che la superficie di piano e il nucleo possono accogliere davvero: superficie netta disponibile per piano, funzioni che devono stare a terra (pubblico, carichi, accessi), funzioni con requisiti strutturali (sovraccarichi, luci), altezze diverse, adiacenze verticali, crescita. Usare per \"stacking\", \"distribuzione per piani\", \"cosa va a quale piano\", \"diagramma di distribuzione verticale\", \"quanti piani servono\". Restituisce uno schema piano per piano con superfici, residui e conflitti."
license: MIT
metadata:
  titolo: "Diagramma distribuzione piani"
  sintesi: "Impila il programma su ciò che piano e nucleo possono contenere"
  area: "progettazione"
  tag: "Programma, Concept, Distribuzione"
  sostituisce: "stacking-diagram"
---

# Diagramma distribuzione piani

La superficie di piano è un contenitore con un nucleo dentro. Il programma deve
entrarci a blocchi coerenti, rispettando ciò che deve stare a terra e ciò che
deve stare vicino in verticale.

## Procedura

1. **Contenitore**: superficie lorda per piano, incidenza del nucleo
   (`progetto-nucleo-distributivo`), superficie netta disponibile, altezze di
   interpiano possibili.
2. **Blocchi** del programma con superficie, requisiti (piano terra, altezza,
   sovraccarico, luce naturale, accesso indipendente, riservatezza).
3. **Adiacenze verticali** dalla `matrice-adiacenze`.
4. **Distribuzione**: assegna i blocchi ai piani; per ogni piano superficie
   usata, residuo, riempimento %.
5. **Conflitti**: blocchi spezzati su più piani, sovraccarichi alti in alto,
   funzioni pubbliche ai piani alti senza ascensori adeguati.
6. **Varianti** (almeno due) e confronto.

| Piano | Blocchi | Superficie usata | Disponibile | Riempimento | Note |
|---|---|---|---|---|---|

## Errori da evitare

- Riempire i piani al 100%: non resta spazio per gli errori di stima.
