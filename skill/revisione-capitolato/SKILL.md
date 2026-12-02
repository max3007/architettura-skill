---
name: revisione-capitolato
description: "Controlla un capitolato speciale d'appalto (parte tecnica e amministrativa) per lacune e coordinamento con gli elaborati: prodotti e prestazioni non coerenti con abachi e relazioni (EI, Uw, Rw, classi di reazione al fuoco), norme ritirate o superate, marchi senza \"o equivalente\" negli appalti pubblici, prove e campionature mancanti, CAM non tradotti in prescrizioni, contraddizioni tra parte amministrativa e tecnica (penali, tempi, pagamenti, collaudi), clausole che spostano rischi non quantificati. Usare per \"rivedi il capitolato\", \"controllo del capitolato speciale\", \"spec review\", \"capitolato coerente con le tavole?\". Restituisce osservazioni per articolo con gravità."
license: MIT
metadata:
  titolo: "Revisione capitolato"
  sintesi: "Controlla il capitolato per lacune e coerenza con gli elaborati"
  area: "cantiere"
  tag: "Capitolati, Revisione, Gare"
  sostituisce: "spec-review"
---

# Revisione capitolato

Il capitolato prevale spesso sui disegni in caso di contrasto (dipende dal
contratto): un errore nel capitolato vale come un errore di progetto.

## Procedura

1. **Documenti**: capitolato (parti), elaborati, computo ed elenco prezzi,
   relazioni specialistiche, schema di contratto; ordine di prevalenza dei
   documenti contrattuali.
2. **Coerenza tecnica**: prestazioni nel capitolato vs abachi e relazioni
   (fuoco, energia, acustica); materiali vs computo.
3. **Norme**: edizioni citate vigenti? norme ritirate?
4. **Appalti pubblici**: specifiche tecniche non discriminatorie (marchi con "o
   equivalente"), CAM come prescrizioni verificabili.
5. **Controlli**: campionature, prove in corso d'opera, collaudi, documentazione
   finale richiesta (DoP, schede, certificati).
6. **Parte amministrativa** (osservazioni, non pareri legali): tempi, penali,
   pagamenti, sospensioni, varianti, garanzie coerenti con il contratto.
7. **Output**: `Articolo | Osservazione | Riferimento incrociato | Gravità |
   Proposta`.

## Errori da evitare

- Prestazione al fuoco diversa tra capitolato e abaco porte.
