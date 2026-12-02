---
description: "Spiega in parole semplici un passaggio della relazione geologica o geotecnica (falda, categoria di sottosuolo, liquefazione, fondazioni raccomandate, cedimenti, scavi e sostegni, prescrizioni per il cantiere) e cosa comporta per il progetto architettonico e per il committente, in costi e tempi."
argument-hint: "<passaggio della relazione> [domanda]"
titolo: "Spiega geotecnica"
sintesi: "Una raccomandazione della relazione geologica in parole semplici"
area: normativa
tag: "Spiegazione, Fondazioni"
sostituisce: "explain-soils"
---

# Spiega geotecnica

Per una lettura completa della relazione usa la skill `revisione-relazione-geologica`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- passaggio della relazione con pagina
- domanda dell'utente o del committente

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Spiega il passaggio senza tecnicismi inutili.
2. Conseguenze per il progetto (quote, interrati, fondazioni).
3. Conseguenze per costi e tempi, se deducibili.
4. Domande da porre al geologo.

## Formato di output

```markdown
# Cosa dice la relazione — <tema>

**In breve:** …
**Per il progetto:** …
**Per costi e tempi:** …
**Domande al geologo:** …
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
