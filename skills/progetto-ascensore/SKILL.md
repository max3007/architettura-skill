---
name: progetto-ascensore
description: "Riserva lo spazio per l'ascensore: vano, fossa, extracorsa (testata), locale macchina o soluzione senza locale macchina, porte e sbarchi, con le dimensioni fornite dal produttore e i requisiti del DPR 162/1999 e UNI EN 81-20/50 per le testate e le fosse ridotte (se ammesse), del DM 236/1989 per cabine e piattaforme di distribuzione accessibili, e della regola antincendio (ascensore antincendio o di soccorso, filtri). Include piattaforme elevatrici (Direttiva Macchine) e servoscala. Usare per \"vano ascensore\", \"fossa ascensore\", \"testata\", \"ascensore in edificio esistente\", \"piattaforma elevatrice\", \"ascensore accessibile\". Restituisce ingombri e interfacce con struttura, impianti e copertura."
license: MIT
metadata:
  titolo: "Progetto ascensore"
  sintesi: "Spazio per vano, fossa, testata e macchina, prima della scelta del modello"
  area: "strutture-impianti"
  tag: "Impianti, Accessibilità, Esistente"
  sostituisce: "design-elevator"
---

# Progetto ascensore

L'ascensore si scopre impossibile quando manca la fossa (falda, fondazioni) o
la testata (copertura, vincolo paesaggistico). Questa skill tiene insieme vano,
fossa, testata e accessibilità prima di scegliere il modello.

## Procedura

1. **Tipo**: ascensore (DPR 162/1999), piattaforma elevatrice (Direttiva
   Macchine, velocità e corsa limitate), servoscala. Per uso pubblico o
   residenziale, numero e portata da consulente o studio del traffico.
2. **Dimensioni** da scheda del produttore per la portata scelta: vano netto,
   fossa, testata, porte; requisiti di cabina e porte per l'accessibilità (DM
   236/89, testo fornito); spazio di sbarco.
3. **Fossa e testata**: profondità disponibile (falda, fondazioni, impianti),
   altezza disponibile in copertura (sagoma, vincoli); soluzioni ridotte solo se
   la norma lo consente e con le misure di sicurezza previste.
4. **Struttura**: pareti del vano (c.a., muratura, acciaio e vetro), ancoraggi
   delle guide, carichi in fossa e in testata.
5. **Antincendio**: ascensore antincendio o di soccorso se richiesto, filtri,
   compartimentazione del vano.
6. **Impianti**: alimentazione, illuminazione del vano, ventilazione, linea
   telefonica di allarme.
7. **Output**: ingombri, interfacce e domande al produttore.

## Errori da evitare

- Fossa disegnata senza sapere dove sono le fondazioni esistenti.
- Testata che sfora la sagoma in zona vincolata.
