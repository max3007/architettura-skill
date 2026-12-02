---
description: "Spiega in parole semplici un articolo delle Norme Tecniche di Attuazione del piano urbanistico comunale (PRG, PGT, PUC, PI, PO) applicato al lotto e all'intervento indicati: cosa si può fare, con quali parametri e procedure, quali rinvii a definizioni del regolamento edilizio contano."
argument-hint: "<testo dell'articolo delle NTA> <lotto e intervento>"
titolo: "Spiega NTA"
sintesi: "Un articolo delle norme tecniche del piano, applicato al tuo lotto"
area: normativa
tag: "Spiegazione, Urbanistica"
sostituisce: "explain-zoning"
---

# Spiega NTA

Per domande più ampie sul piano usa la skill `lettura-prg-comunale`; per la scheda completa del lotto `sintesi-urbanistica`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- testo dell'articolo (e definizioni richiamate)
- lotto, zona, intervento

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Identifica piano, articolo, versione e stato (vigente/adottato).
2. Spiega destinazioni, parametri, modalità di intervento.
3. Applica al lotto e all'intervento.
4. Segnala rinvii a definizioni e norme generali non forniti.

## Formato di output

```markdown
# NTA art. <n> — <titolo>

**In breve:** …
**Destinazioni:** …
**Parametri (citati):** …
**Modalità di intervento:** …
**Per il tuo lotto:** …
**Da verificare:** …
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
