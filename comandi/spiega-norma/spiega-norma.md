---
description: "Spiega in italiano semplice un articolo di legge, decreto, regolamento o regola tecnica incollato dall'utente: cosa chiede, a chi, a quali condizioni, con quali eccezioni, e cosa significa per il progetto indicato. Non integra il testo a memoria."
argument-hint: "<testo dell'articolo o riferimento> [contesto del progetto]"
titolo: "Spiega norma"
sintesi: "Un articolo di legge o di regolamento in parole semplici"
area: normativa
tag: "Spiegazione, Normativa"
sostituisce: "explain-code"
---

# Spiega norma

Rende leggibile un articolo senza perderne le condizioni. Per scomporlo in requisiti verificabili usa la skill `lettura-norma`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- testo dell'articolo con atto, numero e versione
- contesto: tipo di intervento e progetto (facoltativo)

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Identifica atto e versione; se manca la data della versione, chiedila.
2. Spiega in 5–10 righe: obbligo, destinatari, condizioni, eccezioni, conseguenze.
3. Applica al contesto, se fornito: cosa cambia per il progetto.
4. Elenca i rinvii ad altri testi non forniti e le ambiguità.

## Formato di output

```markdown
# <atto, articolo>

**In breve:** <una frase>

**Cosa chiede:** …
**A chi e quando:** …
**Eccezioni:** …
**Per il tuo progetto:** …

**Rinvii non letti:** …
**Punti ambigui:** …
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
