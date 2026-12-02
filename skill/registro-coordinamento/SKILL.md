---
name: registro-coordinamento
description: "Tiene il registro dei conflitti di coordinamento tra discipline (architettura, strutture, impianti, antincendio, facciate, acustica) fino a quando entrambe le serie di elaborati mostrano la stessa soluzione: descrizione, posizione, discipline coinvolte, origine (revisione tavole, clash detection BIM, cantiere), soluzione decisa, chi aggiorna cosa, revisione in cui è risolto, verifica. Usare per \"registro di coordinamento\", \"clash\", \"interferenze\", \"issue log BIM\", \"BCF\", \"conflitti tra discipline\". Un conflitto si chiude solo quando la soluzione compare negli elaborati di tutte le discipline coinvolte."
license: MIT
metadata:
  titolo: "Registro coordinamento"
  sintesi: "Segui un conflitto finché tutte le tavole mostrano la stessa soluzione"
  area: "cantiere"
  tag: "Coordinamento, BIM, Gestione progetto"
  sostituisce: "coordination-log"
---

# Registro coordinamento

Un conflitto "risolto in riunione" ma non negli elaborati torna in cantiere.
Il registro chiude un conflitto solo quando entrambe le discipline l'hanno
recepito nelle tavole.

## Procedura

1. Registro `docs/coordinamento/registro.md` con colonne:
   `ID | Data | Origine | Posizione (piano, griglia, locale) | Discipline | Descrizione | Soluzione | Azioni (chi aggiorna cosa) | Rev. di chiusura per disciplina | Stato`.
2. **Stati**: `aperto`, `soluzione decisa`, `in aggiornamento`, `verificato`,
   `chiuso`.
3. **Ingressi**: da `revisione-tavole-consulenti`, `revisione-tavole-strutturali`,
   `revisione-impianti`, clash detection (`audit-modello-bim`), cantiere.
4. **Verifica**: alla revisione successiva controlla che la soluzione compaia
   in tutte le tavole coinvolte (usa `confronto-tavole`).
5. **Riunione**: elenco dei conflitti aperti per disciplina e scadenza.

## Errori da evitare

- Chiudere un conflitto perché una sola disciplina ha aggiornato.
