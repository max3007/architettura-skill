---
name: revisione-costruibilita
description: "Legge un set di progetto con gli occhi di chi deve costruirlo: sequenze di posa impossibili, tolleranze incompatibili tra mestieri, dettagli che non si possono eseguire nell'ordine previsto, accessi di cantiere, gru e stoccaggi, materiali a lunga consegna, lavorazioni in quota, interferenze tra impianti, scelte che obbligano a un solo fornitore, informazioni mancanti per fare il prezzo. Usare per \"revisione di costruibilità\", \"constructability\", \"il progetto è costruibile?\", \"rivedi l'esecutivo prima della gara\", \"cosa chiederà l'impresa\". Scrive un rapporto in docs/costruibilita/ con le osservazioni per tavola."
license: MIT
metadata:
  titolo: "Revisione costruibilità"
  sintesi: "Leggi il progetto con gli occhi di chi lo deve costruire"
  area: "cantiere"
  tag: "Revisione, Gare, Dettagli"
  sostituisce: "constructability-review"
---

# Revisione costruibilità

Le richieste di chiarimento e le riserve dell'impresa si possono prevedere:
nascono quasi sempre dagli stessi punti. Meglio trovarli prima della gara.

## Assi

1. **Sequenza**: ogni dettaglio si può eseguire nell'ordine in cui arrivano i
   mestieri?
2. **Tolleranze**: struttura in c.a. (centimetri) contro serramenti e facciate
   (millimetri): dove si assorbe la differenza?
3. **Informazione**: c'è tutto per fare il prezzo e costruire? (quote, materiali,
   prestazioni, quantità)
4. **Logistica**: accessi, gru, stoccaggi, ponteggi, occupazione di suolo pubblico.
5. **Approvvigionamento**: materiali e componenti a lunga consegna, fornitori
   unici, prodotti nominati senza equivalenti.
6. **Sicurezza**: lavori in quota, demolizioni, interferenze (input al CSP).
7. **Impianti**: spazi di montaggio e manutenzione, interferenze.
8. **Coerenza** tra elaborati e capitolato.

## Procedura

1. Rapporto `docs/costruibilita/AAAA-MM-GG.md`: per ogni osservazione asse,
   tavola, posizione, problema, conseguenza (costo, tempo, chiarimento,
   riserva), proposta.
2. Sintesi delle dieci osservazioni più costose.

## Errori da evitare

- Prescrivere un prodotto specifico senza "o equivalente" in un appalto pubblico.
