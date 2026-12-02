---
description: "Scrive una nota generale per un set di tavole (quote, tolleranze, prevalenze tra documenti, coordinamento con impianti e strutture, verifiche in opera) che dica qualcosa di verificabile e stia sulla tavola giusta, evitando le note di rito che non si applicano o contraddicono il capitolato."
argument-hint: "<tema> <set di tavole>"
titolo: "Nota generale di tavola"
sintesi: "Una nota generale che dica qualcosa, sulla tavola giusta"
area: cantiere
tag: "Elaborati, Capitolati"
sostituisce: "draft-general-note"
---

# Nota generale di tavola

Le note generali copiate da altri progetti sono una fonte classica di riserve.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- tema
- set e tavola di destinazione
- capitolato

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Verifica che il tema non sia già nel capitolato (evita doppioni contraddittori) e quale documento prevale.
2. Scrivi la nota in forma verificabile: chi fa cosa, con quale tolleranza, con quale verifica.
3. Indica la tavola di destinazione (prima tavola della disciplina o tavola delle note generali) e le tavole che la richiamano.
4. Elimina dal set le note superate o duplicate segnalandole.

## Formato di output

```markdown
NOTA <n> — <testo>
```

## Vincoli

- Niente note generiche di rito.
- Coerenza con il capitolato.
