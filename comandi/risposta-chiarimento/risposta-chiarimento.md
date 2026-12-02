---
description: "Redige la risposta della direzione lavori o del progettista a una richiesta di chiarimento dell'impresa: risposta tecnica precisa con riferimenti, dichiarazione esplicita sugli effetti (nessuna variazione di importo e tempo, oppure rimando alla procedura di variante), elaborati integrativi, termini."
argument-hint: "<richiesta> <risposta tecnica>"
titolo: "Risposta a richiesta di chiarimento"
sintesi: "Rispondere senza regalare perimetro, costi o tempi"
area: cantiere
tag: "Direzione lavori, Corrispondenza"
sostituisce: "draft-rfi-response"
---

# Risposta a richiesta di chiarimento

Una risposta che modifica il progetto senza dirlo è una variante non governata.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- richiesta di chiarimento
- risposta tecnica
- riferimenti

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Rispondi alla domanda e solo a quella.
2. Dichiara gli effetti.
3. Registra in `richieste-chiarimento-tracker`.

## Formato di output

```markdown
# Risposta alla richiesta n. <n>

Risposta: …
Riferimenti: …
Effetti: la presente risposta costituisce chiarimento e non comporta variazioni di importo né di tempo. / La modifica sarà gestita con …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
