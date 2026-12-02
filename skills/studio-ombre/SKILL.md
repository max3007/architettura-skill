---
name: studio-ombre
description: "Calcola posizione del sole (altezza e azimut) e lunghezza e direzione delle ombre di una massa per un sito, una data e un orario, con uno script incluso; organizza lo studio delle ombre portate su edifici vicini, spazi pubblici, giardini e pannelli fotovoltaici ai solstizi e agli equinozi, anche per le verifiche di soleggiamento richieste da alcuni regolamenti edilizi o dalle commissioni. Usare per \"studio delle ombre\", \"ombre portate\", \"soleggiamento\", \"altezza del sole a dicembre\", \"ombra sul vicino\", \"diagramma solare\". Gestisce ora solare e legale italiana."
license: MIT
metadata:
  titolo: "Studio ombre"
  sintesi: "Angoli solari e ombre portate per massa, data e luogo"
  area: "progettazione"
  tag: "Calcolo, Contesto, Concept"
  sostituisce: "shadow-study"
---

# Studio ombre

Le ombre si calcolano, non si stimano. Lo script fornisce altezza e azimut del
sole e la lunghezza dell'ombra di un'altezza data; la skill organizza lo studio
sulle date e sugli oggetti che contano.

## Ambito e limiti — leggere prima

**Cosa fa.** Esegue `scripts/sole.py` per i giorni e le ore richiesti, calcola
direzione e lunghezza delle ombre e le applica alle masse descritte (spigoli,
altezze, quote del terreno), indicando quali superfici vicine sono in ombra.

**Cosa non fa.** Non disegna (descrive i poligoni d'ombra con coordinate
relative); non considera rilievi del terreno lontani se non forniti come
orizzonte; precisione da studio preliminare (decimi di grado).

## Procedura

1. **Sito**: latitudine e longitudine (WGS84), orientamento del lotto rispetto
   al Nord (nord geografico, non magnetico né "nord di tavola").
2. **Date**: solstizio d'inverno (caso peggiore), equinozi, solstizio d'estate,
   più quelle richieste da regolamento o commissione (testo fornito).
3. **Ore**: dalle prime ore utili alla sera, passo 1 ora; attenzione all'ora
   legale (fuso 2) da fine marzo a fine ottobre.
4. **Calcolo**: `python3 scripts/sole.py --lat … --lon … --data … --altezza … --fuso 1`
   per ogni spigolo significativo (altezza rispetto al suolo ricevente).
5. **Applicazione**: per ogni oggetto ricevente (facciata vicina, giardino,
   piazza, falda FV) indica in quali ore è in ombra.
6. **Output**: tabelle per data, sintesi delle ore di soleggiamento perse,
   confronto tra opzioni di massa.

## Errori da evitare

- Usare il nord della tavola invece di quello geografico.
- Dimenticare la differenza di quota tra edificio e superficie ricevente.

## Risorse

`scripts/sole.py` — posizione del sole e ombre (solo libreria standard).
