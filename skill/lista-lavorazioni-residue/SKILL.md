---
name: lista-lavorazioni-residue
description: "Tiene la lista delle lavorazioni residue e dei difetti da eliminare (punch list) dalla visita di constatazione alla chiusura: per ogni voce posizione (edificio, piano, locale), descrizione, foto, lavorazione e impresa o subappaltatore responsabile, priorità, termine, stato, verifica del DL. Usare per \"lista lavorazioni residue\", \"punch list\", \"difetti da sistemare\", \"verbale di constatazione\", \"lista dei ritocchi\", \"spunta finale\". Collega la lista al certificato di ultimazione con il termine assegnato e produce la versione da inviare all'impresa."
license: MIT
metadata:
  titolo: "Lista lavorazioni residue"
  sintesi: "Lavorazioni residue e difetti con posizione, impresa, termine e stato"
  area: "cantiere"
  tag: "Direzione lavori, Chiusura lavori"
  sostituisce: "punch-list"
---

# Lista lavorazioni residue

Il certificato di ultimazione può assegnare un termine per completare
lavorazioni di piccola entità: la lista serve a renderle precise e verificabili.

## Procedura

1. Crea `docs/residue/lista.md` da `assets/lista-modello.md`.
2. **Sopralluogo** per zone, in un ordine fisso; ogni voce con ID, posizione,
   descrizione verificabile ("manca il battiscopa sul lato nord", non "finire
   battiscopa"), foto, lavorazione, responsabile, priorità.
3. **Termine** collegato al certificato di ultimazione o al contratto.
4. **Aggiornamenti**: stato (`aperta`, `eseguita dall'impresa`, `verificata
   DL`, `contestata`), data e chi verifica.
5. **Estratti** per impresa o subappaltatore.

## Errori da evitare

- Voci vaghe che non si possono verificare.
- Chiudere una voce su dichiarazione dell'impresa senza verifica.

## Risorse

`assets/lista-modello.md` — modello della lista.
