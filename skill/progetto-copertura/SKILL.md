---
name: progetto-copertura
description: "Compone il pacchetto di una copertura (piana calda, rovescia, zavorrata, pedonabile, a verde secondo UNI 11235, a falde ventilata in legno o laterocemento) e posiziona gli strati di controllo che una copertura non può far asciugare: pendenze, barriera o freno al vapore, isolamento e sua resistenza a compressione, impermeabilizzazione e sua protezione, ventilazione sottomanto, carichi (neve, verde, impianti), reazione al fuoco esterna (classe BROOF), fotovoltaico integrato. Usare per \"pacchetto di copertura\", \"tetto piano\", \"tetto verde\", \"tetto ventilato\", \"copertura in legno\", \"stratigrafia copertura\". Restituisce la stratigrafia con funzioni, verifiche e nodi."
license: MIT
metadata:
  titolo: "Progetto copertura"
  sintesi: "Pacchetto di copertura e strati di controllo che non può far asciugare"
  area: "involucro-energia"
  tag: "Involucro, Coperture, Energia"
  sostituisce: "design-roof-assembly"
---

# Progetto copertura

Una copertura asciuga poco: ciò che entra resta. La sequenza degli strati e
la continuità ai bordi decidono la durata.

## Procedura

1. **Tipo e uso**: praticabile, pedonabile, carrabile, verde intensivo o
   estensivo, impianti, fotovoltaico.
2. **Pendenze**: con massetto o isolamento in pendenza; pendenza minima della
   membrana scelta (scheda del produttore).
3. **Stratigrafia** con funzione di ogni strato: supporto, barriera/freno al
   vapore (verifica in `verifica-condensa`), isolamento (λ, resistenza a
   compressione per l'uso), impermeabilizzazione (tipo, strati), separazione,
   protezione o zavorra, finitura. Per tetti a falde: ventilazione, tenuta
   all'aria sul lato caldo.
4. **Carichi**: neve (`azioni-neve-vento`), terreno saturo per il verde,
   impianti: da comunicare allo strutturista.
5. **Fuoco**: classe di comportamento al fuoco esterno se richiesta.
6. **Nodi**: parapetti (`progetto-parapetto-copertura`), bocchettoni, lucernari,
   giunti, basamenti degli impianti.
7. **Output**: stratigrafia, trasmittanza calcolata (`/calcola-trasmittanza`),
   verifiche, nodi da disegnare.

## Errori da evitare

- Barriera al vapore assente sotto un tetto caldo su ambienti umidi.
- Tetto verde senza strato antiradice certificato.
