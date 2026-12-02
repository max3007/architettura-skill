---
name: lettura-provvedimento-ente
description: "Legge un atto ricevuto da un ente (permesso di costruire con prescrizioni, autorizzazione paesaggistica, parere della Soprintendenza o della commissione paesaggio, parere di conformità VVF, verbale di conferenza dei servizi, ordinanza, diffida, sospensione, diniego, parere ASL) e dice cosa richiede davvero: prescrizioni vincolanti, condizioni sospensive, raccomandazioni, termini, adempimenti prima dell'inizio lavori e prima dell'agibilità, termini e modi di impugnazione. Usare per \"cosa mi chiede questo atto\", \"prescrizioni del permesso\", \"parere con prescrizioni\", \"diffida\", \"cosa devo fare entro quando\". Restituisce un elenco di adempimenti datati con il riferimento al testo."
license: MIT
metadata:
  titolo: "Lettura provvedimento ente"
  sintesi: "Cosa richiede davvero un atto ricevuto da Comune, VVF o Soprintendenza"
  area: "normativa"
  tag: "Lettura documenti, Titoli abilitativi, Scadenze"
  sostituisce: "submission-reader"
---

# Lettura provvedimento ente

Un permesso "con prescrizioni" o un parere "favorevole condizionato" contiene
obblighi che spesso si scoprono in cantiere. Questa skill li estrae subito.

## Ambito e limiti — leggere prima

**Cosa fa.** Classifica ogni frase operativa dell'atto, ne individua il
destinatario, il termine e il momento (prima dell'inizio lavori, in corso
d'opera, prima della SCA), e costruisce l'elenco degli adempimenti.

**Cosa non fa.** Non valuta la legittimità dell'atto né l'opportunità di
impugnarlo (lo segnala e rimanda a `avvocato-edilizia`); non calcola i termini
d'impugnazione senza la fonte, ma li ricorda come da verificare.

## Procedura

1. **Atto.** Ente, tipo, protocollo, data di notifica (decorrenza dei termini),
   procedimento cui si riferisce.
2. **Dispositivo e motivazione.** Separare cosa l'atto decide da perché.
3. **Classificazione.**

| # | Testo | Tipo | Destinatario | Momento | Termine | Adempimento | Prova da produrre |
|---|---|---|---|---|---|---|---|

   Tipi: `prescrizione vincolante`, `condizione sospensiva`, `raccomandazione`,
   `richiesta documentale`, `avvertenza`.
4. **Effetti sul progetto.** Cosa cambia negli elaborati; se serve una variante.
5. **Calendario.** Adempimenti ordinati per data e da aggiungere a
   `titoli-abilitativi-tracker`.

## Regole

- Si cita il testo; nessuna prescrizione riassunta senza riferimento.
- La data di notifica si chiede sempre.

## Errori da evitare

- Trattare una prescrizione come raccomandazione.
- Dimenticare le prescrizioni rivolte al direttore dei lavori.
