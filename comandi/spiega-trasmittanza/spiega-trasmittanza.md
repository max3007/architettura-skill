---
description: "Spiega in parole semplici cosa significa la trasmittanza U di un elemento, quali strati la determinano, quanto conta rispetto ai limiti e ai consumi, e cosa la cambia (spessori, materiali, ponti termici), anche per spiegarlo al committente."
argument-hint: "<stratigrafia o valore U> [domanda]"
titolo: "Spiega trasmittanza"
sintesi: "Cosa significa la U di un elemento e cosa la muove"
area: involucro-energia
tag: "Energia, Spiegazione"
sostituisce: "explain-u-value"
---

# Spiega trasmittanza

Per il calcolo usa `/calcola-trasmittanza`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- stratigrafia o valore
- domanda

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Spiega la grandezza e l'unità.
2. Indica gli strati che contano di più.
3. Effetti di possibili modifiche.

## Formato di output

```markdown
**Cosa significa:** …
**Cosa la determina qui:** …
**Cosa la migliorerebbe:** …
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
