---
name: offerta-tecnica-builder
description: "Costruisce l'offerta tecnica per una gara di servizi di architettura e ingegneria aggiudicata con l'offerta economicamente più vantaggiosa (D.Lgs. 36/2023) o la risposta a una richiesta di offerta privata, rispondendo esattamente a ciò che è chiesto e nell'ordine dei criteri del disciplinare: struttura per criterio e sub-criterio con il peso, limiti di pagine e formato, servizi analoghi da presentare, relazione metodologica (approccio, organizzazione, gruppo di lavoro, tempi, strumenti BIM, CAM), proposte migliorative ammissibili, coerenza con i requisiti dichiarati nel DGUE. Usare per \"offerta tecnica\", \"relazione metodologica\", \"risposta al bando\", \"criteri di valutazione\", \"RFP\". Verifica che ogni sub-criterio abbia una risposta riconoscibile."
license: MIT
metadata:
  titolo: "Offerta tecnica builder"
  sintesi: "Un'offerta tecnica che risponde a ciò che è chiesto, nell'ordine dei criteri"
  area: "studio"
  tag: "Gare, Lavori pubblici, Comunicazione"
  sostituisce: "rfp-response-builder"
---

# Offerta tecnica builder

La commissione assegna punti seguendo i criteri del disciplinare. Un'offerta
bella ma ordinata diversamente obbliga la commissione a cercare: e ciò che non
trova non riceve punti.

## Procedura

1. **Disciplinare**: criteri, sub-criteri, pesi, criteri motivazionali, limiti
   (pagine, formato, carattere, schede), elementi che causano esclusione
   (es. elementi economici nell'offerta tecnica).
2. **Struttura**: un capitolo per criterio, stesso ordine e stessi titoli del
   disciplinare; spazio proporzionale al peso.
3. **Contenuti** per sub-criterio: cosa chiede il criterio motivazionale e la
   risposta concreta (non generica); servizi analoghi scelti per pertinenza
   (`requisiti-gara-builder`).
4. **Gruppo di lavoro**: ruoli, nomi, qualifiche, coerenti con il DGUE e con
   gli eventuali requisiti minimi; RTP e quote.
5. **Controlli**: limiti rispettati, nessun dato economico, coerenza con
   documentazione amministrativa, ogni sub-criterio trova risposta in una
   sezione riconoscibile.
6. **Output**: indice, testi per capitolo, tabella di controllo
   criterio→sezione→pagina.

## Errori da evitare

- Copiare una relazione metodologica da un'altra gara.
- Superare il numero di pagine: le pagine in eccesso spesso non si valutano.
