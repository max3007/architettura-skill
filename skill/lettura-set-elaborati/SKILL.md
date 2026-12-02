---
name: lettura-set-elaborati
description: "Legge un intero set di elaborati e dice che tipo di set è e cosa contiene: fase e scopo (titolo edilizio, gara, esecutivo, costruttivo, as-built), discipline presenti e assenti, elenco elaborati ricostruito dai cartigli, revisioni e date, coerenza interna (codici, richiami), livello di dettaglio rispetto allo scopo dichiarato, documenti tipicamente attesi che mancano. Usare per \"cosa c'è in questo set\", \"analizza questo pacchetto di tavole\", \"che fase è questo progetto\", \"ho ricevuto il progetto, da dove parto\". Restituisce una sintesi del set e una lista di mancanze."
license: MIT
metadata:
  titolo: "Lettura set elaborati"
  sintesi: "Leggi un intero set e dì che tipo di set è e cosa manca"
  area: "cantiere"
  tag: "Lettura documenti, Elaborati"
  sostituisce: "set-reader"
---

# Lettura set elaborati

Quando si riceve un progetto altrui, la prima domanda è: per cosa è stato fatto?
Un set per il permesso di costruire non è un esecutivo, anche se ha 150 tavole.

## Procedura

1. **Inventario** dai cartigli: codici, titoli, scale, revisioni, date,
   firme (usa `segnalibri-tavole-pdf` per l'estrazione).
2. **Discipline** presenti e assenti.
3. **Fase** dedotta da scale, contenuti e intestazioni, confrontata con quella
   dichiarata.
4. **Coerenza**: codici duplicati o mancanti, revisioni miste, richiami rotti.
5. **Mancanze** rispetto alla fase dichiarata (`checklist-elaborati`).
6. **Output**: sintesi in dieci righe, elenco elaborati ricostruito, mancanze,
   domande per chi ha consegnato il set.

## Errori da evitare

- Trattare un set da titolo edilizio come base per la gara.
