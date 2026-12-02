---
name: verifica-capacita-lotto
description: "Fa i conti di quanto si può costruire su un lotto con i limiti forniti: capacità edificatoria da indice (fondiario o territoriale, edificabilità o utilizzazione), rapporto di copertura, altezza massima e numero di piani, distanze che riducono l'area di sedime, permeabilità, parcheggi, esistente da detrarre o da recuperare, premialità e incentivi indicati dall'utente. Usare per \"quanto posso costruire\", \"test fit\", \"capacità edificatoria\", \"studio di fattibilità volumetrica\", \"quanti appartamenti ci stanno\". Restituisce il limite che governa e le alternative, con i calcoli in chiaro."
license: MIT
metadata:
  titolo: "Verifica capacità lotto"
  sintesi: "I conti su quanto si costruisce sul lotto con i tuoi limiti"
  area: "progettazione"
  tag: "Fattibilità, Urbanistica, Calcolo"
  sostituisce: "test-fit"
---

# Verifica capacità lotto

Su un lotto governa sempre un limite solo: l'indice, la copertura, l'altezza o
le distanze. Trovarlo subito evita di disegnare masse impossibili.

## Procedura

1. **Limiti** da `sintesi-urbanistica` o forniti con fonte: indice e definizione
   di superficie/volume, copertura, altezza e modo di misurarla, distanze,
   permeabilità, parcheggi, premialità (es. per efficienza energetica o
   rigenerazione, con il testo regionale).
2. **Lotto**: superficie (catastale e rilevata), forma, esistente legittimo.
3. **Calcoli**:
   - capacità da indice = superficie × indice (± esistente);
   - impronta massima = superficie × copertura, ridotta dall'area di sedime
     ammessa dalle distanze;
   - piani possibili = altezza massima / interpiano;
   - capacità geometrica = impronta × piani × coefficiente lordo/SL.
4. **Limite che governa**: il minimo tra capacità normativa e geometrica.
5. **Resa**: unità o superfici nette ottenibili con il taglio medio fornito.
6. **Output**: tabella dei calcoli, limite governante, due o tre masse
   alternative con resa.

## Errori da evitare

- Calcolare con la superficie catastale quando il piano usa quella reale.
- Dimenticare che parcheggi e permeabilità consumano il lotto.
