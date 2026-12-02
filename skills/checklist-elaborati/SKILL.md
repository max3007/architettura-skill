---
name: checklist-elaborati
description: "Fornisce la checklist degli elaborati per la fase in corso: per i lavori pubblici i livelli del D.Lgs. 36/2023 (progetto di fattibilità tecnico-economica ed esecutivo, contenuti dell'allegato I.7), per i privati i livelli d'uso corrente (studio di fattibilità, preliminare, definitivo per titolo edilizio, esecutivo, costruttivo) e gli elaborati richiesti dal titolo edilizio, dal deposito strutturale, dalla pratica VVF, dall'autorizzazione paesaggistica. Per ogni elaborato: contenuti minimi, scala, disciplina, coordinamenti da verificare. Usare per \"elenco elaborati della fase\", \"cosa serve per il PFTE\", \"checklist esecutivo\", \"tavole per il permesso di costruire\". Salva in docs/checklist/."
license: MIT
metadata:
  titolo: "Checklist elaborati"
  sintesi: "La checklist degli elaborati per la fase in cui sei"
  area: "cantiere"
  tag: "Elaborati, Lavori pubblici, Titoli abilitativi"
  sostituisce: "drawing-checklist"
---

# Checklist elaborati

Ogni fase ha i suoi elaborati e ogni ente i suoi. La checklist filtrata per
fase e procedimenti evita la richiesta di integrazioni per un elaborato mancante.

## Procedura

1. Indice: `python3 scripts/registro.py init --dir docs/checklist --titolo "Checklist elaborati" --colonne "Data,Fase,Procedimenti,Voci,Mancanti,File"`
2. **Fase** e **regime** (pubblico/privato) e **procedimenti** collegati (titolo
   edilizio, sismica, VVF, paesaggio, ASL, energia).
3. **Fonti** dei contenuti minimi: allegato I.7 D.Lgs. 36/2023 (testo fornito),
   modulistica edilizia unificata regionale, DM 7/8/2012 per VVF, DPCM
   12/12/2005 per la relazione paesaggistica, NTC per il progetto strutturale.
4. **Checklist**: `Elaborato | Contenuti minimi | Scala | Disciplina | Fonte | Stato | Note`;
   per relazioni specialistiche e tavole.
5. **Coordinamenti** da verificare prima dell'emissione (quadro normativo vs
   piante, computo vs elaborati, capitolato vs abachi).
6. Salva `docs/checklist/<fase>-<data>.md` e aggiorna l'indice.

## Errori da evitare

- Usare la checklist di un privato per un PFTE pubblico.
