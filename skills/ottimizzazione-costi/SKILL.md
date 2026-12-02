---
name: ottimizzazione-costi
description: "Smista un elenco di proposte di riduzione dei costi (value engineering, migliorie dell'impresa, tagli richiesti dal committente) in accettare, alternativa da valutare, respingere: per ciascuna risparmio dichiarato e verificato, effetti su prestazioni, normativa (energia, acustica, fuoco, CAM, accessibilità), titoli edilizi e pratiche, durabilità e manutenzione, garanzie, immagine del progetto, tempi; costo nascosto (riprogettazione, varianti, ritardi). Usare per \"value engineering\", \"riduzione costi\", \"proposte migliorative\", \"tagli al progetto\", \"cosa si può risparmiare\". Restituisce una tabella decisionale con motivazioni."
license: MIT
metadata:
  titolo: "Ottimizzazione costi"
  sintesi: "Smista le proposte di risparmio in accetta, valuta, respingi"
  area: "cantiere"
  tag: "Costi, Varianti, Decisioni"
  sostituisce: "value-engineering-advisor"
---

# Ottimizzazione costi

Ogni risparmio ha un costo da qualche parte: prestazioni, manutenzione,
pratiche da rifare. La tabella lo rende esplicito prima della decisione.

## Procedura

1. **Proposte** con descrizione e risparmio dichiarato (da chi, su quale base).
2. **Verifica del risparmio** con computo e prezzi (fonte); costi indotti
   (riprogettazione, aggiornamento pratiche, varianti).
3. **Effetti** su: prestazioni e requisiti cogenti, titoli e pratiche, CAM e
   protocolli, durabilità, manutenzione, garanzie, programma.
4. **Classificazione**: `accettare` (nessun effetto rilevante), `valutare come
   alternativa` (effetto accettabile da decidere), `respingere` (viola un
   requisito o costa più di quanto risparmia).
5. **Tabella** e decisioni richieste al committente; registrazione delle
   varianti in `varianti-tracker`.

## Errori da evitare

- Accettare un isolante "equivalente" che cambia la classe di reazione al fuoco.
