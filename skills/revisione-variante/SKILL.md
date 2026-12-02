---
name: revisione-variante
description: "Esamina una variante o una modifica in corso d'opera prima della firma: descrizione e causa, ammissibilità (lavori pubblici: art. 120 D.Lgs. 36/2023 e allegato II.14; lavori privati: artt. 1659-1661 c.c. e contratto), perimetro tecnico, nuovi prezzi (analisi o prezzario indicato), quantità, effetto sui tempi, sulla sicurezza (aggiornamento PSC), sui titoli edilizi (variante al permesso, SCIA in variante, pratica sismica o VVF), sulla relazione energetica e sui CAM. Usare per \"variante in corso d'opera\", \"perizia di variante\", \"nuovi prezzi\", \"change order\", \"ordine di variazione\", \"l'impresa chiede di più\". Restituisce un parere tecnico strutturato e i documenti da produrre."
license: MIT
metadata:
  titolo: "Revisione variante"
  sintesi: "Perimetro, prezzi e tempi di una variante prima di firmarla"
  area: "cantiere"
  tag: "Varianti, Direzione lavori, Costi"
  sostituisce: "change-order-review"
---

# Revisione variante

Una variante tocca contemporaneamente contratto, prezzi, tempi, sicurezza e
titoli edilizi. Se ne manca uno, il problema torna al collaudo.

## Procedura

1. **Descrizione** e **causa** (errore progettuale, richiesta del committente,
   imprevisto geologico, norma sopravvenuta, miglioria dell'impresa).
2. **Ammissibilità** secondo il regime (pubblico/privato) e il contratto: testo
   fornito; limiti di importo e presupposti.
3. **Perimetro**: lavorazioni aggiunte, soppresse, modificate; elaborati
   coinvolti.
4. **Prezzi**: prezzi contrattuali applicabili; nuovi prezzi con analisi
   (costo materiali, manodopera, noli, spese generali e utile dichiarati) o da
   prezzario indicato; ribasso d'asta dove previsto.
5. **Tempi**: proroga richiesta e sua giustificazione sul percorso critico.
6. **Effetti collaterali**: PSC e oneri della sicurezza, titoli edilizi,
   strutture e sismica, VVF, relazione energetica, CAM, collaudo.
7. **Output**: parere con quantificazione, documenti da produrre (perizia,
   atto di sottomissione, verbale di concordamento nuovi prezzi, variante al
   titolo), registrazione in `varianti-tracker`.

## Errori da evitare

- Eseguire la variante prima dell'approvazione e del titolo edilizio necessario.
