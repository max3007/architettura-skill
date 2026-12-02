---
name: progetto-controsoffitto
description: "Fissa la quota del controsoffitto in base a ciò che deve passare sopra: travi e loro altezze, canali d'aria nei punti di incrocio, tubazioni con pendenza (scarichi), sprinkler e loro distanze, passerelle portacavi, corpi illuminanti incassati, botole d'ispezione; poi verifica l'altezza netta rimasta rispetto ai requisiti igienici e di progetto. Considera anche reazione e resistenza al fuoco del controsoffitto, acustica, antisfondellamento dei solai in laterocemento. Usare per \"quota controsoffitto\", \"plenum\", \"altezza netta sotto controsoffitto\", \"spazio impianti\", \"controsoffitto antisfondellamento\". Restituisce la sezione critica e la quota minima."
license: MIT
metadata:
  titolo: "Progetto controsoffitto"
  sintesi: "Fissa la quota del controsoffitto da ciò che deve passare sopra"
  area: "strutture-impianti"
  tag: "Impianti, Coordinamento, Interni"
  sostituisce: "design-ceiling"
---

# Progetto controsoffitto

La quota del controsoffitto si decide nel punto peggiore: dove la trave più alta
incrocia il canale più grande e lo scarico con pendenza. Lì si misura il plenum.

## Procedura

1. **Punti critici**: incroci tra travi principali e dorsali impiantistiche
   (da tavole dei consulenti).
2. **Somma in sezione** nel punto critico: intradosso del solaio → altezza trave
   → canale (con isolamento e staffaggio) → tubazioni con pendenza (quota
   minima a fine tratta) → spazio per corpi illuminanti incassati → spessore
   del controsoffitto.
3. **Quota minima** risultante e altezza netta residua; confronto con i
   requisiti (`requisiti-igienico-sanitari`) e con l'altezza desiderata.
4. **Alternative**: forare le travi (con lo strutturista), deviare i canali,
   ribassi locali, corpi illuminanti a vista.
5. **Requisiti del controsoffitto**: ispezionabilità, reazione al fuoco,
   eventuale funzione di protezione (con rapporto di classificazione), acustica,
   antisfondellamento dei solai esistenti.

## Errori da evitare

- Fissare la quota al centro della stanza invece che all'incrocio peggiore.
- Dimenticare la pendenza degli scarichi a fine tratta.
