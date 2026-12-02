---
description: "Spiega in parole semplici un dettaglio costruttivo, una sezione o un richiamo di una tavola: cosa rappresenta, strati e materiali, sequenza di costruzione, funzione di ogni elemento, per il committente, un collaboratore junior o l'impresa."
argument-hint: "<tavola o dettaglio> [domanda]"
titolo: "Spiega tavola"
sintesi: "Un dettaglio, una sezione o un richiamo in parole semplici"
area: cantiere
tag: "Elaborati, Spiegazione"
sostituisce: "explain-drawing"
---

# Spiega tavola

Per una lettura completa della tavola usa `lettura-tavola`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- tavola o dettaglio
- domanda e destinatario

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Descrivi cosa rappresenta.
2. Spiega strati e funzioni nell'ordine di costruzione.
3. Segnala ciò che non è leggibile.

## Formato di output

```markdown
**Cosa rappresenta:** …
**Strati (dall'interno):** …
**Come si costruisce:** …
**Da chiarire:** …
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
