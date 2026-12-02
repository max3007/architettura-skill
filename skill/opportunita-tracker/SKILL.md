---
name: opportunita-tracker
description: "Tiene il registro di tutte le opportunità di lavoro dello studio dalla prima segnalazione all'esito (vinta, persa, rinunciata): fonte (committente diretto, gara, concorso, segnalazione), importo atteso, probabilità, fase (contatto, preventivo, offerta, attesa esito), scadenze, ore e costi spesi per ciascuna, esito e motivazione, concorrente vincitore e ribasso nelle gare. Usare per \"pipeline\", \"opportunità in corso\", \"gare in preparazione\", \"tasso di successo\", \"quanto ci costano le gare\". Calcola valore ponderato del portafoglio, tasso di successo per tipo e costo medio per offerta."
license: MIT
metadata:
  titolo: "Opportunità tracker"
  sintesi: "Ogni opportunità dalla prima voce all'esito, e quanto è costata"
  area: "studio"
  tag: "Studio, Gare, Strategia"
  sostituisce: "pipeline-tracker"
---

# Opportunità tracker

Il costo delle offerte perse è il costo nascosto di uno studio. Misurarlo
cambia le decisioni su dove partecipare.

## Procedura

1. Registro `docs/studio/opportunita.md`:
   `ID | Data | Fonte | Committente | Oggetto | Importo compenso | Probabilità | Fase | Scadenza | Ore spese | Costi | Esito | Motivazione | Note`.
2. **Aggiornamenti** di fase e ore spese.
3. **Esito**: vinta/persa/rinunciata, motivazione, per le gare graduatoria,
   punteggi tecnico ed economico, ribasso del vincitore.
4. **Indicatori**: valore ponderato (importo × probabilità), tasso di successo
   per fonte e tipo, costo medio per offerta, ore per euro acquisito.
5. Collegamento con `valutazione-partecipazione-gara`.

## Errori da evitare

- Non registrare le ore spese sulle offerte perse.
