---
name: valutazione-partecipazione-gara
description: "Valuta se partecipare a una gara o a un'opportunità prima di spendere tempo: requisiti di partecipazione (capacità economico-finanziaria, tecnico-professionale, servizi analoghi per ID opere e importi, giovane professionista nei raggruppamenti, iscrizioni), possibilità di raggruppamento (RTP) o avvalimento, criteri di aggiudicazione e pesi dell'offerta tecnica, probabilità di vittoria rispetto ai concorrenti probabili, compenso a base d'asta rispetto al DM 17/06/2016 e ribasso atteso, costo della partecipazione, carico dello studio, rischio e valore strategico. Usare per \"partecipare alla gara?\", \"go/no go\", \"valutazione bando\", \"abbiamo i requisiti?\", \"concorso di progettazione\". Restituisce un punteggio motivato e una decisione consigliata."
license: MIT
metadata:
  titolo: "Valutazione partecipazione gara"
  sintesi: "Decidi se partecipare a una gara prima che ti costi"
  area: "studio"
  tag: "Gare, Strategia, Studio"
  sostituisce: "go-no-go-review"
---

# Valutazione partecipazione gara

Un'offerta tecnica per una gara di progettazione costa settimane di lavoro. La
decisione di partecipare merita mezz'ora di analisi strutturata.

## Procedura

1. **Bando e disciplinare**: oggetto, importo a base d'asta, ID opere,
   requisiti, criteri e sub-criteri con pesi, scadenze, sopralluogo obbligatorio.
2. **Requisiti**: confronto con il curriculum dello studio (servizi per ID
   opera e importi, fatturato, personale); mancanze colmabili con RTP o
   avvalimento.
3. **Fattori** con punteggio 1–5 e peso dichiarato: requisiti, coerenza con
   l'esperienza, relazione con la stazione appaltante, concorrenti probabili,
   compenso e margine atteso, costo della partecipazione, carico dello studio,
   valore strategico, rischi (tempi, contenzioso, pagamenti).
4. **Decisione**: partecipare, partecipare in RTP con…, non partecipare; con
   motivazione e condizioni.
5. Registrazione in `opportunita-tracker`.

## Errori da evitare

- Partecipare "per esserci" senza requisiti di punta adeguati.
