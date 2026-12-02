---
name: revisione-impianti
description: "Legge il progetto degli impianti meccanici, elettrici e idrico-sanitari dal punto di vista dell'architetto: spazi e percorsi (cavedi, controsoffitti, locali tecnici), conflitti con struttura e finiture, terminali visibili, unità esterne, impatto acustico, coerenza con i requisiti energetici e con la relazione Legge 10, accessibilità per manutenzione, compartimentazioni attraversate. Usare per \"revisione impianti\", \"MEP review\", \"coordinamento impianti\", \"impianti e architettura\", \"dove passano gli impianti\". Restituisce i conflitti per categoria e le decisioni da prendere."
license: MIT
metadata:
  titolo: "Revisione impianti"
  sintesi: "Leggi il progetto impianti per spazi, percorsi e conflitti"
  area: "strutture-impianti"
  tag: "Impianti, Coordinamento, Revisione"
  sostituisce: "mep-review"
---

# Revisione impianti

Il progetto degli impianti sta dentro l'architettura. Questa revisione chiede,
sistema per sistema: dove passa, quanto spazio prende, cosa si vede, come si
mantiene.

## Procedura

1. **Sistemi**: generazione, distribuzione e terminali per riscaldamento,
   raffrescamento, ventilazione, idrico-sanitario, scarichi, gas, elettrico,
   speciali, antincendio.
2. **Per sistema**: spazi tecnici richiesti vs disponibili; dorsali e cavedi
   (allineati tra i piani?); attraversamenti di strutture e compartimenti;
   terminali e loro posizione; unità esterne; rumore.
3. **Coerenza** con relazione energetica (generatori, rendimenti, rinnovabili),
   con il progetto antincendio (serrande, rivelatori, sprinkler), con
   l'acustica.
4. **Manutenzione**: botole, accessi ai filtri, sostituzione delle macchine.
5. **Output**: registro dei conflitti e delle decisioni per sistema, da
   riportare in `registro-coordinamento`.

## Errori da evitare

- Cavedi che si spostano da un piano all'altro.
- Terminali disegnati sopra arredi fissi o travi.
