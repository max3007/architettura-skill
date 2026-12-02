---
description: "Legge uno schema di quadro elettrico o una tabella dei circuiti e spiega cosa significa per l'architettura: dimensioni e posizione del quadro e spazi di manovra, circuiti per locale e punti di utilizzo, potenze rilevanti, linee dedicate (pompe di calore, induzione, ricarica), protezioni differenziali, linee di sicurezza e loro percorsi."
argument-hint: "<documenti o dati> [domanda]"
titolo: "Spiega schema del quadro"
sintesi: "Cosa significa uno schema elettrico per l'architettura"
area: strutture-impianti
tag: "Coordinamento, Spiegazione"
sostituisce: "explain-panel-schedule"
---

# Spiega schema del quadro

Non verifica il progetto elettrico (CEI 64-8): ne estrae ciò che serve alla progettazione architettonica.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- schema o tabella del quadro
- piante con la posizione del quadro

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Spiega struttura e circuiti.
2. Estrai requisiti di spazio e posizione.
3. Segnala incoerenze con le piante.

## Formato di output

```markdown
# Quadro <sigla>

**Cosa alimenta:** …
**Spazio richiesto:** …
**Incoerenze con le piante:** …
```

## Vincoli

- Nessun valore tecnico da memoria: dimensioni e dati vengono da schede, tavole o consulenti.
- Il risultato supporta il coordinamento e non sostituisce il progettista dell'impianto o della struttura.
