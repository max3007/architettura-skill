---
name: confronto-documenti
description: "Confronta due versioni di un documento (capitolato, contratto, disciplinare d'incarico, relazione, bando, verbale) e trova le modifiche che nessuno ha segnalato: aggiunte, soppressioni e modifiche testuali, cambi di numeri, date, importi, percentuali, termini, obblighi spostati da una parte all'altra, riferimenti normativi aggiornati. Usare per \"confronta le versioni\", \"cosa è cambiato nel contratto\", \"redline\", \"differenze tra bozza e definitivo\", \"document diff\". Classifica le modifiche per impatto e cita la posizione in entrambe le versioni."
license: MIT
metadata:
  titolo: "Confronto documenti"
  sintesi: "Confronta due versioni di un documento e trova ciò che non è stato detto"
  area: "cantiere"
  tag: "Lettura documenti, Contratti, Revisione"
  sostituisce: "document-diff"
---

# Confronto documenti

"Abbiamo cambiato solo qualche refuso" è la frase che precede le modifiche più
costose. Il confronto le rende visibili.

## Procedura

1. **Versioni** A e B con data e autore; formato (testo, PDF con testo, scansione).
2. **Allineamento** per articoli o paragrafi (la numerazione può cambiare).
3. **Differenze**: aggiunte, soppressioni, modifiche. Per i PDF con testo,
   estrai il testo (es. PyMuPDF) e confronta; per le scansioni dichiara il
   limite.
4. **Classificazione** per impatto: `sostanziale` (obblighi, importi, termini,
   responsabilità, penali, garanzie), `rilevante` (riferimenti, definizioni),
   `formale`.
5. **Output**:

| # | Posizione A | Posizione B | Testo A | Testo B | Tipo | Impatto | Nota |
|---|---|---|---|---|---|---|---|

6. Sintesi delle modifiche sostanziali in cima.

## Errori da evitare

- Trascurare le modifiche negli allegati e nelle definizioni.
