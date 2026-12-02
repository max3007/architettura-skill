---
name: progetto-ventilazione
description: "Calcola le portate d'aria esterna per zona dalla tabella che l'utente fornisce (UNI 10339 per gli impianti aeraulici, UNI EN 16798-1 per le categorie di qualità dell'ambiente interno, regolamento d'igiene, CAM edilizia, requisiti per i luoghi di lavoro): per persona, per superficie o per ricambi orari, con affollamento di progetto; somma per unità di trattamento, verifica dei ricambi minimi e confronto con la ventilazione naturale; prepara gli ingombri di UTA, prese ed espulsioni. Usare per \"portata aria esterna\", \"ricambi d'aria\", \"VMC\", \"ventilazione meccanica controllata\", \"UNI 10339\", \"quanta aria serve\". Non contiene valori: li chiede."
license: MIT
metadata:
  titolo: "Progetto ventilazione"
  sintesi: "Portate d'aria esterna per zona dalla tabella che fornisci"
  area: "strutture-impianti"
  tag: "Impianti, Comfort, Calcolo"
  sostituisce: "design-ventilation"
---

# Progetto ventilazione

Le portate d'aria esterna determinano la taglia delle macchine, le sezioni dei
canali, le prese in facciata. Si calcolano per zona con la tabella giusta.

## Procedura

1. **Fonte**: norma o regolamento e categoria scelta (es. categoria II UNI EN
   16798-1), tabelle fornite dall'utente.
2. **Zone**: destinazione, superficie, affollamento di progetto (da
   `affollamento` se pertinente o da dati del committente), presenza di
   inquinanti specifici.
3. **Calcolo**: portata = persone × q_persona + superficie × q_superficie (o il
   metodo della fonte); bagni e cucine in estrazione con il criterio fornito.
4. **Bilancio** per unità di trattamento: immissione, estrazione, transiti.
5. **Ingombri**: UTA (da scheda per la portata), recuperatore, canali
   principali (`dimensionamento-canali`), prese ed espulsioni con distanze.
6. **Output**: tabella per zona, totali per UTA, interfacce architettoniche.

## Errori da evitare

- Usare l'affollamento antincendio come affollamento di progetto per la
  ventilazione (di solito molto diverso).
- Presa d'aria vicino all'espulsione o a una strada trafficata.
