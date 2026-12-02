---
description: "Legge le condizioni e le note di un'offerta d'impresa o di fornitore e separa i costi reali dalle clausole che spostano rischi sul committente (esclusioni, 'salvo diversa indicazione', prezzi validi fino a, revisione prezzi, oneri a carico del committente, tempi condizionati), traducendole in linguaggio chiaro."
argument-hint: "<testo dell'offerta>"
titolo: "Spiega offerta"
sintesi: "Separa costi reali e trasferimenti di rischio nel testo di un'offerta"
area: cantiere
tag: "Costi, Spiegazione"
sostituisce: "explain-bid"
---

# Spiega offerta

Per il confronto tra più offerte usa `analisi-offerte`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- testo dell'offerta

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Estrai condizioni e note.
2. Classifica: costo, esclusione, rischio trasferito.
3. Domande da porre.

## Formato di output

```markdown
| Clausola | Significato | Tipo | Effetto | Domanda |
|---|---|---|---|---|
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
