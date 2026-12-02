---
name: revisione-prospetti
description: "Legge un prospetto per ciò che decide e per ciò che appiattisce: allineamenti e ritmo, rapporto pieni-vuoti, profondità di logge e sporti non visibili in proiezione, materiali e giunti, coerenza con piante e sezioni (aperture, quote, parapetti, pluviali, griglie impiantistiche, unità esterne), altezze e quote ai fini urbanistici, coerenza con il contesto e con le prescrizioni paesaggistiche. Usare per \"revisione prospetti\", \"controlla le facciate\", \"prospetto non torna con le piante\", \"elaborati per la commissione paesaggio\". Restituisce un elenco di incoerenze e di decisioni non prese."
license: MIT
metadata:
  titolo: "Revisione prospetti"
  sintesi: "Cosa decide un prospetto e cosa nasconde la proiezione"
  area: "progettazione"
  tag: "Revisione, Elaborati, Paesaggio"
  sostituisce: "elevation-review"
---

# Revisione prospetti

Il prospetto è il disegno più guardato e meno verificato. Spesso non coincide
con le piante, e omette proprio gli elementi che poi rovinano la facciata:
pluviali, griglie, condizionatori, contatori.

## Procedura

1. **Coerenza con le piante**: ogni apertura in pianta c'è in prospetto, con la
   stessa larghezza e posizione; parapetti e davanzali alle quote della sezione.
2. **Elementi tecnici**: pluviali e discendenti, griglie di ventilazione,
   unità esterne, canne fumarie, contatori, cassette, antenne, linee vita.
3. **Profondità**: logge, aggetti, rientranze non leggibili in proiezione:
   chiedi o indica sezioni o assonometrie.
4. **Materiali e giunti**: campiture, giunti di dilatazione, cambi di materiale
   in corrispondenza di spigoli e non a metà parete.
5. **Quote urbanistiche**: altezza dell'edificio secondo la definizione locale,
   misurata come prescritto.
6. **Contesto**: allineamenti con gli edifici vicini, prescrizioni del piano o
   della Soprintendenza.
7. **Output.**

| # | Prospetto | Posizione | Problema | Tipo | Tavole coinvolte | Azione |
|---|---|---|---|---|---|---|

## Errori da evitare

- Prospetto "pulito" per la commissione paesaggio e poi unità esterne in facciata.
