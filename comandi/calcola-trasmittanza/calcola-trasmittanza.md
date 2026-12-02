---
description: "Calcola la trasmittanza termica U di una stratigrafia opaca (UNI EN ISO 6946): somma delle resistenze dei singoli strati s/λ, resistenze superficiali interna ed esterna per la direzione del flusso, intercapedini d'aria con resistenza fornita, correzioni dichiarate; con conduttività e resistenze prese da schede tecniche o norme indicate dall'utente. Mostra tutti i passaggi."
argument-hint: "<stratigrafia: spessori e conduttività> [tipo di elemento e flusso]"
titolo: "Calcola trasmittanza"
sintesi: "Trasmittanza U di una stratigrafia dai λ che fornisci"
area: involucro-energia
tag: "Energia, Calcolo"
sostituisce: "lookup-r-value"
---

# Calcola trasmittanza

Calcolo semplice e trasparente, utile per confronti e predimensionamenti. Ponti termici e strati disomogenei richiedono metodi specifici.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- strati dall'interno all'esterno: materiale, spessore (m), λ (W/mK) con fonte
- resistenze superficiali Rsi e Rse con fonte (dipendono dalla direzione del flusso)
- eventuali intercapedini o strati con resistenza R dichiarata

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Calcola R = s/λ per ogni strato.
2. Somma Rtot = Rsi + ΣR + Rse.
3. U = 1/Rtot.
4. Mostra il contributo percentuale di ogni strato.

## Formato di output

```markdown
| Strato | s (m) | λ (W/mK) | R (m²K/W) | Fonte |
|---|---|---|---|---|
| Rsi | | | | |
| … | | | | |
| Rse | | | | |

**Rtot =** … m²K/W  **U =** … W/m²K
```

## Vincoli

- Nessun λ o resistenza da memoria.
- Arrotondamenti dichiarati; nessuna correzione non richiesta.
- Per strati disomogenei (telai, travetti, fissaggi) segnalare che serve il metodo appropriato.
