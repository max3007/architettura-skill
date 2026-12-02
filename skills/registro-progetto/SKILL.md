---
name: registro-progetto
description: "Tiene in un unico registro datato di progetto le azioni, le questioni aperte, le decisioni (chi, quando, perché, cosa sostituiscono) e i rischi (impatto, probabilità, mitigazione, responsabile): nulla si cancella, le voci chiuse scendono in fondo con l'esito. Usare per \"registro di progetto\", \"lista azioni\", \"registro decisioni\", \"registro rischi\", \"issue log\", \"chi doveva fare cosa\". Lo aggiornano anche altre skill (verbali, ordine del giorno, analisi); produce l'estratto per la riunione e il report settimanale."
license: MIT
metadata:
  titolo: "Registro di progetto"
  sintesi: "Azioni, questioni, decisioni e rischi in un registro datato"
  area: "studio"
  tag: "Gestione progetto, Riunioni"
  sostituisce: "project-tracker"
---

# Registro di progetto

Mesi dopo, la domanda sarà "chi ha deciso di cambiare il pavimento, e
perché?". Il registro risponde.

## Procedura

1. Crea `docs/registro-progetto.md` da `assets/registro-modello.md`.
2. **Voci**: ogni voce con ID, data, autore. Decisioni con chi ha deciso, il
   perché, cosa sostituiscono. Rischi con valutazione e mitigazione.
3. **Aggiornamenti**: stato e data; chiusura con esito; spostamento in "Chiuse".
4. **Estratti**: azioni aperte per responsabile, decisioni dell'ultimo mese,
   rischi alti; base per `/report-settimanale`.

## Regole

- Nulla si cancella.
- Una decisione senza "chi" e "perché" non è registrata.

## Risorse

`assets/registro-modello.md` — modello.
