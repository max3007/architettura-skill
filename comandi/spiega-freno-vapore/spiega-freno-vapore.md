---
description: "Spiega cosa fa uno strato di controllo del vapore (barriera, freno, freno igrovariabile) nella stratigrafia indicata, se è al posto giusto rispetto al clima e all'umidità interna, cosa succede se manca o è interrotto, e quando serve una verifica (Glaser o dinamica)."
argument-hint: "<stratigrafia> [clima e uso]"
titolo: "Spiega freno al vapore"
sintesi: "A cosa serve uno strato di controllo del vapore, qui"
area: involucro-energia
tag: "Involucro, Spiegazione"
sostituisce: "explain-vapor-retarder"
---

# Spiega freno al vapore

Per la verifica numerica usa `verifica-condensa`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- stratigrafia con sd o μ degli strati
- clima e uso dei locali

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Spiega la funzione nello specifico pacchetto.
2. Valuta la posizione.
3. Rischi e verifiche consigliate.

## Formato di output

```markdown
**Funzione:** …
**Posizione:** corretta / da verificare / errata — perché
**Rischi:** …
**Verifica consigliata:** …
```

## Vincoli

- Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.
- Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.
- Cita sempre il punto del testo da cui viene ogni affermazione.
