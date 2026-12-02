---
name: compensi-tracker
description: "Tiene, per ogni incarico, il compenso maturato rispetto a quello fatturato e incassato, fattura per fattura: fasi e percentuali del disciplinare, prestazioni aggiuntive approvate, acconti, avvisi di parcella e fatture elettroniche, contributo integrativo Inarcassa e IVA, scadenze di pagamento e ritardi, crediti da sollecitare. Usare per \"tracker fatturazione\", \"quanto abbiamo fatturato\", \"compensi maturati\", \"parcelle da emettere\", \"crediti verso il committente\". Segnala il lavoro svolto e non fatturato e le fatture scadute."
license: MIT
metadata:
  titolo: "Compensi tracker"
  sintesi: "Compenso maturato contro fatturato e incassato, fattura per fattura"
  area: "studio"
  tag: "Compensi, Studio, Gestione"
  sostituisce: "fee-tracker"
---

# Compensi tracker

Il problema di cassa di uno studio non è quasi mai il compenso basso: è il
lavoro fatto e non fatturato, o fatturato e non incassato.

## Procedura

1. Crea `docs/compensi/<incarico>-tracker.md` da `assets/tracker-modello.md`.
2. **Contratto**: compenso per fase e prestazione (dal disciplinare), condizioni
   di pagamento, prestazioni aggiuntive approvate (con atto).
3. **Maturato**: avanzamento per fase (percentuale dichiarata con criterio).
4. **Emesso e incassato**: avvisi di parcella, fatture (numero, data, imponibile,
   contributo integrativo, IVA), pagamenti.
5. **Viste**: maturato non fatturato, fatturato non incassato, scadute oltre N
   giorni, prestazioni svolte senza atto (vedi `/richiesta-prestazioni-aggiuntive`).

## Errori da evitare

- Iniziare una prestazione aggiuntiva prima dell'accordo scritto.

## Risorse

`assets/tracker-modello.md` — modello.
