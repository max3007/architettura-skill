---
name: segnalibri-tavole-pdf
description: "Aggiunge segnalibri gerarchici a un PDF unico di elaborati (set per titolo edilizio, gara, cantiere) e ne crea l'elenco: legge il codice e il titolo di ogni tavola dal cartiglio, raggruppa per disciplina (ARC, STR, IM, IE, IA, AI, SIC) o per fase o per edificio secondo lo schema scelto, applica i segnalibri senza toccare l'originale e scrive l'elenco elaborati in CSV. Usare per \"segnalibri PDF\", \"indicizzare il set di tavole\", \"elenco elaborati dal PDF\", \"PDF navigabile\", \"bookmark\". Segnala tavole senza codice leggibile e incoerenze tra elenco e cartigli."
license: MIT
metadata:
  titolo: "Segnalibri tavole PDF"
  sintesi: "Segnalibri e elenco elaborati per un PDF unico di tavole"
  area: "cantiere"
  tag: "Elaborati, PDF, Gestione documenti"
  sostituisce: "drawing-set-bookmarker"
---

# Segnalibri tavole PDF

Un PDF di 200 tavole senza segnalibri non si legge. Con i segnalibri e un elenco
coerente con i cartigli, chi istruisce o chi costruisce trova la tavola in due clic.

## Procedura

1. Prerequisito: `pip install PyMuPDF`.
2. **Lettura**: per ogni pagina estrai codice e titolo dal cartiglio (testo del
   PDF; se assente, leggi a vista e segnala). Puoi usare la funzione di lettura
   di `confronto-tavole/scripts/abbina_tavole.py` come riferimento.
3. **Schema** di raggruppamento scelto dall'utente: per disciplina, per
   edificio/lotto, per fase; ordine dei gruppi.
4. **Albero** JSON (`gruppi` → `figli` con `etichetta` e `pagina`), mostrato
   all'utente per conferma.
5. **Applicazione**:
   `python3 scripts/applica_segnalibri.py --pdf set.pdf --albero segnalibri.json --out set-segnalibri.pdf`
6. **Elenco elaborati** CSV: `Codice,Titolo,Scala,Revisione,Data,Pagina`; confronta
   con l'elenco ufficiale se fornito e segnala le differenze.

## Regole

- Mai sovrascrivere il PDF originale.
- Le pagine senza codice leggibile si elencano, non si indovinano.

## Risorse

`scripts/applica_segnalibri.py` — applica l'albero (PyMuPDF).
