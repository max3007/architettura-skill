---
name: carbonio-incorporato-tracker
description: "Traccia il carbonio incorporato (GWP) di un progetto per fasi del ciclo di vita (UNI EN 15978: A1-A3 produzione, A4-A5 trasporto e costruzione, B sostituzioni, C fine vita, D benefici oltre il confine) con quantità dal computo e fattori di emissione forniti dall'utente (EPD di prodotto secondo UNI EN 15804, banche dati generiche dichiarate), confronta opzioni e obiettivi (CAM edilizia, Level(s), protocolli, obblighi di dichiarazione GWP della Direttiva EPBD 2024/1275). Usare per \"carbonio incorporato\", \"embodied carbon\", \"LCA dell'edificio\", \"GWP\", \"EPD\", \"impronta di carbonio dei materiali\". Non contiene fattori di emissione."
license: MIT
metadata:
  titolo: "Carbonio incorporato tracker"
  sintesi: "Carbonio incorporato per fase con i fattori che fornisci"
  area: "involucro-energia"
  tag: "Sostenibilità, Calcolo, Materiali"
  sostituisce: "embodied-carbon-tracker"
---

# Carbonio incorporato tracker

La EPBD 2024 rende progressivamente obbligatoria la dichiarazione del potenziale
di riscaldamento globale nel ciclo di vita per i nuovi edifici. Il calcolo
completo è un LCA; questo tracker serve a capire, presto, dove sta il carbonio
e cosa cambia tra le opzioni.

## Procedura

1. **Confini**: fasi incluse, periodo di riferimento (anni), unità funzionale
   (m² di quale superficie), metodo (UNI EN 15978, Level(s), protocollo).
2. **Quantità** per elemento dal computo o da stime (con fonte e unità).
3. **Fattori** per materiale: EPD specifica (numero, scadenza, fasi
   dichiarate) o dato generico (banca dati e versione). Mai fattori inventati.
4. **Calcolo** per elemento e fase: quantità × fattore; sostituzioni in B4 con
   vita utile dichiarata.
5. **Riepilogo**: totale e per m², per categoria di elemento (strutture,
   involucro, finiture, impianti), contributo dei primi 10 materiali.
6. **Opzioni**: confronto tra alternative con la stessa metodologia.
7. **Registro** in `docs/carbonio/` con data e versione del computo.

## Errori da evitare

- Confrontare opzioni con confini diversi (con e senza modulo D).
- Usare EPD scadute o di prodotti non equivalenti.
