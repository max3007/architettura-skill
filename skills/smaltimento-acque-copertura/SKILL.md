---
name: smaltimento-acque-copertura
description: "Porta l'acqua fuori dalla copertura e dice dove va quando un bocchettone si ostruisce: superfici di raccolta, intensità di pioggia di progetto fornita (dati della norma o dell'ente, UNI EN 12056-3), numero e posizione dei bocchettoni, diametri dei pluviali dalle tabelle fornite, canali di gronda, troppopieni di emergenza o sistema sifonico, pendenze e compluvi, recapito al piede (rete, vasca di laminazione, invarianza idraulica regionale). Usare per \"pluviali\", \"bocchettoni\", \"scarico acque meteoriche\", \"troppopieno\", \"gronde\", \"invarianza idraulica\". Restituisce il dimensionamento indicativo e lo schema di funzionamento in caso di ostruzione."
license: MIT
metadata:
  titolo: "Smaltimento acque di copertura"
  sintesi: "Togli l'acqua dalla copertura e dì dove va se un bocchettone si ostruisce"
  area: "involucro-energia"
  tag: "Coperture, Impianti, Calcolo"
  sostituisce: "design-roof-drainage"
---

# Smaltimento acque di copertura

Su una copertura piana con parapetto, un bocchettone ostruito e nessun
troppopieno trasformano la copertura in una vasca. Il dimensionamento parte da lì.

## Procedura

1. **Aree** di raccolta per bocchettone (superficie in pianta più eventuali
   pareti verticali secondo il metodo indicato).
2. **Pioggia** di progetto: intensità con durata e periodo di ritorno, dalla
   norma o dal regolamento dell'ente gestore (fonte).
3. **Portata** Q = i × A × C (coefficiente di deflusso fornito).
4. **Bocchettoni e pluviali**: capacità dalle schede o tabelle fornite; numero
   minimo (almeno due per area chiusa da parapetti, o regola indicata).
5. **Emergenza**: troppopieni a quota inferiore al risvolto, scarico visibile;
   carico sulla struttura con il livello d'acqua massimo.
6. **Recapito**: rete pubblica, dispersione, vasca; invarianza idraulica se
   prevista dalla norma regionale.
7. **Output**: tabella per bocchettone, schema dei troppopieni, note per lo
   strutturista e il progettista delle reti.

## Errori da evitare

- Pluviali interni senza ispezioni.
- Troppopieno posto sopra la quota del risvolto della guaina.
