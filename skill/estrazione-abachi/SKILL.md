---
name: estrazione-abachi
description: "Estrae da un PDF di tavole gli abachi di porte, finestre/serramenti, finiture dei locali e apparecchiature e li normalizza in CSV con colonne standard italiane (codice, dimensioni, materiale, resistenza al fuoco EI, prestazioni Uw e g, apertura, ferramenta, finiture di pavimenti, pareti, soffitti), conservando le colonne non riconosciute e segnando le righe lette con incertezza. Usare per \"estrai l'abaco porte\", \"abaco serramenti in Excel\", \"tabella finiture in CSV\", \"schedule extractor\", \"contare i serramenti\". Lettura visiva delle pagine da parte di Claude, poi normalizzazione con script; confronta i totali con le piante se richiesto."
license: MIT
metadata:
  titolo: "Estrazione abachi"
  sintesi: "Dagli abachi in PDF a CSV puliti di porte, finestre e finiture"
  area: "cantiere"
  tag: "Elaborati, Computo, Dati"
  sostituisce: "schedule-extractor"
---

# Estrazione abachi

Gli abachi servono al computista, al serramentista, al professionista
antincendio. Spesso esistono solo dentro il PDF. Questa skill li porta fuori in
un formato coerente.

## Procedura

1. **Pagine**: individua le tavole degli abachi (dall'elenco elaborati o
   scorrendo i cartigli).
2. **Lettura**: per ogni pagina trascrivi intestazioni e righe in JSON
   (formato nello script), segnando in `righe_incerte` le righe con dubbi
   (testo piccolo, celle unite, note a piè di tabella).
3. **Normalizzazione**:
   `python3 scripts/normalizza_abaco.py --raw abaco.json --tipo porte --out docs/abachi/porte.csv --anteprima docs/abachi/porte.md`
4. **Controlli**: conteggio per tipo; confronto con i codici presenti nelle
   piante se richiesto; porte tagliafuoco con classe e ferramenta (maniglione,
   chiudiporta); serramenti con Uw e g coerenti con la relazione energetica.
5. **Rapporto**: righe estratte, incerte, colonne non riconosciute, discordanze.

## Regole

- Le righe incerte non si "aggiustano": si segnalano.
- Le unità (cm, mm, m) si dichiarano nel CSV o in nota.

## Risorse

`scripts/normalizza_abaco.py` — sinonimi italiani delle intestazioni e CSV standard.
