---
name: analisi-offerte
description: "Analizza le offerte delle imprese prima dell'affidamento: confronto voce per voce con il computo metrico, prezzi fuori scala, voci mancanti o a corpo, esclusioni e condizioni (oneri della sicurezza, ponteggi, allacci, oneri di discarica, varianti, revisione prezzi), tempi, garanzie, subappalti e qualificazione (SOA per categorie OG/OS), offerte migliorative. Per gli appalti pubblici richiama la verifica di anomalia (art. 110 D.Lgs. 36/2023) e i criteri del disciplinare. Usare per \"confronto offerte\", \"analisi preventivi imprese\", \"quadro comparativo\", \"offerta anomala\", \"quale impresa scegliere\". Scrive un quadro comparativo e un elenco di chiarimenti da chiedere."
license: MIT
metadata:
  titolo: "Analisi offerte"
  sintesi: "Confronta le offerte delle imprese su perimetro, esclusioni e condizioni"
  area: "cantiere"
  tag: "Costi, Appalto, Gare"
  sostituisce: "bid-review"
---

# Analisi offerte

L'offerta più bassa spesso è quella che esclude di più. Il confronto si fa sul
perimetro, poi sul prezzo.

## Procedura

1. **Base**: computo metrico di gara (o lista lavorazioni), capitolato, schema
   di contratto. Offerte ricevute con data.
2. **Perimetro**: per ogni offerta, voci prezzate, a corpo, mancanti, aggiunte;
   esclusioni dichiarate e implicite (oneri della sicurezza, ponteggi, noli,
   trasporti a discarica, allacci, pulizie, assistenze murarie agli impianti).
3. **Prezzi**: confronto voce per voce; scostamenti oltre soglia dichiarata
   rispetto alla media o al prezzo di riferimento (prezzario indicato).
4. **Condizioni**: tempi, penali accettate, anticipazioni, pagamenti, garanzie,
   revisione prezzi, validità dell'offerta.
5. **Qualificazione**: SOA per categorie e classifiche (lavori pubblici),
   subappalti dichiarati, DURC, esperienza.
6. **Normalizzazione**: offerte riportate allo stesso perimetro (aggiungendo
   le voci mancanti con prezzo di riferimento dichiarato).
7. **Output**: quadro comparativo, chiarimenti per impresa, raccomandazione
   separata. Per appalti pubblici: solo supporto al RUP e alla commissione.

## Errori da evitare

- Confrontare i totali prima di normalizzare il perimetro.
