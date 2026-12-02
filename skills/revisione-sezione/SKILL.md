---
name: revisione-sezione
description: "Legge una sezione per ciò che risolve e per ciò che disegna attorno senza risolvere: quote dei piani e altezze nette sotto trave, impianti e controsoffitti, pacchetti di solaio e copertura, scale e altezze libere, rapporti con il terreno e la falda, giunti, coerenza con piante e prospetti, altezza urbanistica dell'edificio. Usare per \"rivedi la sezione\", \"altezze nette\", \"la sezione non torna\", \"spazio per gli impianti\", \"section review\". Restituisce un elenco di nodi irrisolti con quote."
license: MIT
metadata:
  titolo: "Revisione sezione"
  sintesi: "Cosa risolve una sezione e cosa disegna attorno"
  area: "progettazione"
  tag: "Revisione, Elaborati, Impianti"
  sostituisce: "section-review"
---

# Revisione sezione

La sezione è il disegno in cui le altezze devono tornare: pacchetto di solaio +
struttura + impianti + controsoffitto + altezza netta = interpiano. Se il conto
non torna in sezione, non tornerà in cantiere.

## Procedura

1. **Interpiano**: per ogni piano, somma di pavimento finito, massetto,
   isolamento, solaio, travi, spazio impianti, controsoffitto, altezza netta;
   confronto con l'interpiano disegnato.
2. **Altezze nette** rispetto ai requisiti igienici (`requisiti-igienico-sanitari`).
3. **Impianti**: canali e tubazioni principali nelle zone critiche (incrocio
   con le travi più alte).
4. **Scale**: altezza libera sopra le rampe; pianerottoli.
5. **Terreno**: quote del terreno, interrati, impermeabilizzazioni, falda.
6. **Copertura**: pacchetto, pendenze, parapetti.
7. **Coerenza** con piante e prospetti; altezza urbanistica secondo definizione.
8. **Output**: nodi irrisolti con quota, piano e proposta.

## Errori da evitare

- Sezioni tagliate solo dove tutto torna.
