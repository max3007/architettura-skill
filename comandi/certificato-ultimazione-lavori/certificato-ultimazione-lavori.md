---
description: "Redige il certificato di ultimazione dei lavori della direzione lavori dopo la constatazione in contraddittorio, verificando che la data sia reale: lavorazioni effettivamente ultimate, lavorazioni di piccola entità non incidenti sull'uso ammesse con termine per completarle (se il contratto o la norma lo prevedono), confronto con il termine contrattuale per penali o premi."
argument-hint: "<data proposta> <stato dei lavori>"
titolo: "Certificato di ultimazione lavori"
sintesi: "Il certificato, e la verifica che la data dichiarata sia reale"
area: cantiere
tag: "Direzione lavori, Chiusura lavori"
sostituisce: "draft-substantial-completion"
---

# Certificato di ultimazione lavori

La data del certificato ha effetti su penali, collaudo e garanzie.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- data proposta dall'impresa
- esito della visita
- lavorazioni residue
- termine contrattuale

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Verifica lo stato e le residue (`lista-lavorazioni-residue`).
2. Calcola ritardo o anticipo rispetto al termine.
3. Redigi il certificato.

## Formato di output

```markdown
# Certificato di ultimazione lavori

In data <…>, in contraddittorio con …, si è constatato che i lavori sono stati ultimati in data <…>, salvo le lavorazioni di piccola entità elencate in allegato da completare entro <…>.
Termine contrattuale: …  Ritardo/anticipo: …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
