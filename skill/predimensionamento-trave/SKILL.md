---
name: predimensionamento-trave
description: "Predimensiona una trave in semplice appoggio o continua in acciaio, legno (lamellare o massiccio) o calcestruzzo armato per il progetto architettonico: carichi per metro dai permanenti e variabili forniti, combinazione allo SLU e SLE con i coefficienti indicati dall'utente (NTC 2018 §2.5), momento e taglio massimi, altezza indicativa da rapporti luce/altezza o da verifica di resistenza e freccia con le proprietà del materiale fornite. Usare per \"quanto alta la trave\", \"predimensionamento trave\", \"luce libera\", \"trave in legno lamellare\", \"spessore del solaio\". Risultato indicativo per l'architettura: il dimensionamento esecutivo spetta allo strutturista."
license: MIT
metadata:
  titolo: "Predimensionamento trave"
  sintesi: "Altezza indicativa di una trave in acciaio, legno o c.a."
  area: "strutture-impianti"
  tag: "Strutture, Calcolo, Concept"
  sostituisce: "design-beam"
---

# Predimensionamento trave

Serve all'architetto per sapere quanto spazio occupa la struttura in sezione
prima che lo strutturista la calcoli. Il risultato è un ordine di grandezza
documentato, non un progetto.

## Procedura

1. **Schema**: luce, vincoli (appoggio semplice, continuità, sbalzo), interasse
   o larghezza di influenza.
2. **Carichi** per m² con fonte: permanenti strutturali, permanenti non
   strutturali (pacchetto), variabili per categoria d'uso (valori dall'utente o
   da `lettura-relazione-calcolo`), neve se copertura.
3. **Combinazioni**: coefficienti parziali forniti (SLU fondamentale, SLE rara o
   quasi permanente). Carico lineare q = carico/m² × interasse.
4. **Sollecitazioni**: appoggio semplice M = qL²/8, V = qL/2; altri schemi con
   coefficienti indicati.
5. **Sezione**:
   - acciaio: W richiesto = M / (fyk/γM0) con valori forniti; freccia
     5qL⁴/(384EI) contro il limite indicato;
   - legno: resistenze e moduli da classe di resistenza fornita (EN 338/14080),
     kmod e γM forniti; freccia con deformazione nel tempo se richiesto;
   - c.a.: altezza da rapporto luce/altezza fornito o verifica semplificata.
6. **Output**: sezione indicativa, altezza totale con finiture e protezione al
   fuoco, ipotesi elencate, da validare con lo strutturista.

## Regole

- Ogni coefficiente e proprietà del materiale ha la fonte.
- Il risultato è etichettato "predimensionamento".

## Errori da evitare

- Dimenticare la protezione al fuoco nell'ingombro finale.
- Verificare la resistenza e non la freccia (spesso governa nel legno e acciaio).
