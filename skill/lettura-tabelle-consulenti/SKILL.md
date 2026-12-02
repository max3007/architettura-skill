---
name: lettura-tabelle-consulenti
description: "Legge le tabelle di un consulente (abachi di macchine e terminali, tabelle di carichi, elenco serrande, schema dei quadri, elenco apparecchi illuminanti, tabelle di trasmittanze) per ciò che significano per l'architettura: dimensioni, pesi, posizioni, alimentazioni, aperture in facciata, finiture visibili, quantità rispetto alle piante. Usare per \"leggi l'abaco del consulente\", \"tabella macchine\", \"schedule impianti\", \"elenco terminali\", \"cosa implica questa tabella\". Verifica che le quantità della tabella coincidano con quelle disegnate."
license: MIT
metadata:
  titolo: "Lettura tabelle consulenti"
  sintesi: "Cosa significa per l'architettura una tabella del consulente"
  area: "strutture-impianti"
  tag: "Coordinamento, Lettura documenti, Impianti"
  sostituisce: "schedule-reader"
---

# Lettura tabelle consulenti

Le tabelle dei consulenti contengono informazioni architettoniche travestite
da dati tecnici: un peso è un carico, una portata è una griglia in facciata, un
apparecchio è un foro nel controsoffitto.

## Procedura

1. **Tabella**: autore, revisione, tipo, unità.
2. **Traduzione**: per ogni colonna, cosa implica per l'architettura (peso →
   struttura; dimensioni → spazio; portata → griglia o presa; potenza → quadro
   e montanti; finitura → disegno del soffitto o della facciata).
3. **Quantità**: conta gli elementi in tabella e in pianta; differenze per piano.
4. **Mancanze**: colonne utili assenti (peso, rumore, colore, classe).
5. **Output**: elenco delle implicazioni e delle discordanze.

## Errori da evitare

- Fidarsi del totale in tabella senza contare in pianta.
