---
name: audit-modello-bim
description: "Controlla un modello BIM (Revit, Archicad, IFC) per le abitudini che lo rendono lento, sbagliato o non condivisibile: coerenza con il capitolato informativo e il piano di gestione informativa (UNI 11337, UNI EN ISO 19650, obblighi dell'allegato I.9 D.Lgs. 36/2023 per i lavori pubblici), livelli di fabbisogno informativo (LOIN), coordinate e punto di rilevamento, livelli e griglie, classificazione e parametri, famiglie/oggetti pesanti o importati da CAD, elementi duplicati o sovrapposti, avvisi, viste e tavole, esportazione IFC e proprietà, clash detection tra discipline. Usare per \"audit del modello\", \"model health\", \"controllo IFC\", \"capitolato informativo\", \"il modello è lento\". Restituisce i problemi con priorità e correzione."
license: MIT
metadata:
  titolo: "Audit modello BIM"
  sintesi: "Controlla un modello BIM per ciò che lo rende lento, errato o non condivisibile"
  area: "cantiere"
  tag: "BIM, Qualità, Lavori pubblici"
  sostituisce: "model-health-audit"
---

# Audit modello BIM

Nei lavori pubblici il BIM è obbligatorio oltre le soglie e le date del codice
dei contratti. Il modello deve rispondere al capitolato informativo, non solo
"funzionare".

## Procedura

1. **Requisiti**: capitolato informativo, offerta di gestione informativa / piano
   di gestione informativa, LOIN per fase, formati di scambio (IFC versione),
   ambiente di condivisione dei dati.
2. **Impostazione**: coordinate condivise e georeferenziazione, unità, livelli e
   griglie coerenti tra discipline, nomenclatura dei file secondo lo schema.
3. **Contenuto**: classificazione e parametri richiesti, elementi senza
   classificazione, duplicati, sovrapposti, oggetti generici al posto di
   categorie corrette.
4. **Prestazioni**: dimensione del file, CAD importati, famiglie/oggetti pesanti,
   avvisi, viste inutilizzate, gruppi.
5. **Scambio**: esportazione IFC con mappatura delle proprietà; verifica su
   viewer indipendente.
6. **Coordinamento**: clash detection e gestione delle issue (BCF), collegate a
   `registro-coordinamento`.
7. **Output**: problemi con priorità, correzione, responsabile.

## Errori da evitare

- Consegnare un IFC mai aperto in un visualizzatore indipendente.
