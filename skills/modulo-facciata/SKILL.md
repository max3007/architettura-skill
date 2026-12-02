---
name: modulo-facciata
description: "Divide un prospetto in moduli e pannelli (facciata ventilata, facciata continua, rivestimenti in lastre, frangisole) e mostra come si distribuiscono i resti, opzione per opzione: modulo di base da formati commerciali e fughe, allineamento con interpiani, aperture, pilastri e angoli, posizione dei giunti strutturali, pezzi speciali e tagli, scarti di materiale. Usare per \"modulo di facciata\", \"partizione dei pannelli\", \"griglia di facciata\", \"formato delle lastre\", \"dove vanno i tagli\". Restituisce per ogni opzione numero di pezzi interi, tagli, pezzi speciali e scarto."
license: MIT
metadata:
  titolo: "Modulo facciata"
  sintesi: "Dividi il prospetto in pannelli e gestisci i resti, opzione per opzione"
  area: "involucro-energia"
  tag: "Involucro, Calcolo, Prospetti"
  sostituisce: "facade-module"
---

# Modulo facciata

Una facciata modulare è bella dove il modulo torna e brutta dove non torna:
agli angoli, alle aperture, in sommità. Conviene decidere dove mettere i resti.

## Procedura

1. **Dati**: dimensioni della facciata, interpiani, aperture, pilastri, angoli,
   giunti; formati commerciali dei pannelli (scheda) e larghezza delle fughe.
2. **Opzioni** di modulo (orizzontale e verticale) e di allineamento
   (centrato, da un angolo, sulle aperture).
3. **Calcolo** per opzione: pannelli interi, tagliati (dimensioni), speciali
   (angoli, imbotti), scarto percentuale.
4. **Resti**: dove cadono (angolo, sommità, attacco a terra) e se sono più
   piccoli del minimo realizzabile.
5. **Output**: tabella delle opzioni e raccomandazione.

## Errori da evitare

- Dimenticare la larghezza delle fughe nella somma.
- Resti di pochi centimetri agli angoli.
