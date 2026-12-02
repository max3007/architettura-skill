---
name: programma-spazi
description: "Tiene il programma degli spazi lungo il progetto: elenco dei locali con superficie obiettivo, superficie progettata a ogni fase, scostamenti, motivazioni e decisioni, totali netti e lordi con il coefficiente dichiarato. Usare per \"programma degli spazi\", \"tabella superfici\", \"confronto programma-progetto\", \"room data\", \"superfici richieste vs progettate\". Scrive docs/programma/programma.md dal modello e lo aggiorna senza perdere la storia."
license: MIT
metadata:
  titolo: "Programma spazi"
  sintesi: "Locali, superfici obiettivo e progettate, e come cambiano"
  area: "progettazione"
  tag: "Programma, Gestione progetto"
  sostituisce: "space-program"
---

# Programma spazi

Il programma si muove a ogni fase; se nessuno tiene il conto, alla fine nessuno
sa perché la biblioteca è più piccola del 15%.

## Procedura

1. Se non esiste, crea `docs/programma/programma.md` da
   `assets/programma-modello.md`.
2. **Obiettivi** per locale dal brief o dal programma funzionale (con fonte).
3. **Aggiornamento di fase**: per ogni locale la superficie progettata (da
   tavola e revisione), scostamento assoluto e percentuale, motivazione.
4. **Soglie** di scostamento concordate (es. ±5%): oltre, serve una decisione
   registrata (chi, quando).
5. **Totali**: netti per gruppo funzionale, coefficiente netto/lordo, lordo.
6. **Storico**: le colonne di fase precedenti restano.

## Regole

- Ogni superficie progettata dichiara la tavola e la revisione.
- Lo scostamento oltre soglia senza decisione è segnalato.

## Risorse

`assets/programma-modello.md` — modello della tabella.
