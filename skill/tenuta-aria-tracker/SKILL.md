---
name: tenuta-aria-tracker
description: "Segue un obiettivo di tenuta all'aria (n50 o q50, metodo e condizioni di prova) dal capitolato al cantiere fino al Blower Door Test (UNI EN ISO 9972): definizione del volume e dell'involucro di prova, strato di tenuta per ogni elemento, responsabile per lavorazione, test intermedio a strato ancora accessibile, ricerca delle perdite, test finale, rapporto. Usare per \"tenuta all'aria\", \"blower door\", \"n50\", \"test di tenuta\", \"CasaClima/Passivhaus test\", \"airtightness\". Registra lo stato di ogni fase in docs/tenuta-aria/."
license: MIT
metadata:
  titolo: "Tenuta all'aria tracker"
  sintesi: "Un obiettivo di tenuta all'aria dal capitolato al Blower Door Test"
  area: "involucro-energia"
  tag: "Involucro, Cantiere, Certificazioni"
  sostituisce: "airtightness-tracker"
---

# Tenuta all'aria tracker

La tenuta all'aria si perde tra un mestiere e l'altro: l'elettricista che fora
il freno vapore, il serramentista che non nastra. Il test finale arriva troppo
tardi per riparare: serve un test intermedio e un responsabile per ogni strato.

## Procedura

1. **Obiettivo**: grandezza (n50, q50), valore, metodo di prova (UNI EN ISO 9972
   e metodo del protocollo), fonte (capitolato, CasaClima, Passivhaus, CAM).
2. **Involucro di prova** e volume interno di riferimento, calcolati come
   richiede il metodo: allega il calcolo.
3. **Strato di tenuta** per elemento (pareti, solai, copertura, serramenti,
   attraversamenti) con materiale e lavorazione responsabile.
4. **Piano dei controlli**: ispezioni visive per fase, test intermedio
   (strato ancora accessibile), test finale; chi esegue (tecnico qualificato).
5. **Registro** `docs/tenuta-aria/registro.md`: data, fase, esito, perdite
   trovate con posizione, azioni.
6. **Rapporto finale**: valore misurato, confronto con l'obiettivo, condizioni
   di prova.

## Errori da evitare

- Test intermedio fatto dopo la chiusura dei controsoffitti.
- Volume calcolato diversamente da come lo calcola il protocollo.
