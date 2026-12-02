---
name: revisione-tavole-strutturali
description: "Legge il progetto strutturale (carpenterie, armature, dettagli, relazione) dal lato dell'architetto: allineamento di pilastri e travi con le piante, altezze delle travi rispetto a controsoffitti e aperture, ribassi e risalti per bagni e terrazzi, forometrie per impianti e cavedi, sbalzi e balconi (ponti termici, pendenze), giunti, quote di fondazione e interrati, coerenza con la relazione geologica, elementi in vista. Usare per \"revisione strutture\", \"carpenterie\", \"le travi non tornano\", \"coordinamento con lo strutturista\", \"forometrie nei solai\". Restituisce i conflitti con tavola e posizione."
license: MIT
metadata:
  titolo: "Revisione tavole strutturali"
  sintesi: "Leggi il progetto strutturale dal lato dell'architetto"
  area: "strutture-impianti"
  tag: "Strutture, Coordinamento, Revisione"
  sostituisce: "structural-drawing-review"
---

# Revisione tavole strutturali

Le carpenterie decidono dove saranno le travi, i ribassi e i fori. L'architetto
deve controllarle con le proprie tavole sotto gli occhi: dopo il getto non si
torna indietro.

## Procedura

1. **Base** architettonica di riferimento e revisione.
2. **Allineamenti**: pilastri e muri rispetto a pareti, facciate, arredi;
   ingombri delle sezioni rispetto alle finiture.
3. **Travi e solai**: altezze rispetto a controsoffitti, porte, finestre (travi
   che tagliano le aperture), ribassi per docce a filo e terrazzi, risalti.
4. **Forometrie**: cavedi, scarichi, canali, ascensori, scale: presenti in
   carpenteria con le dimensioni corrette?
5. **Sbalzi e balconi**: tipo di collegamento (taglio termico), pendenze,
   gocciolatoi, spessori per l'impermeabilizzazione.
6. **Interrati e fondazioni**: quote, impermeabilizzazione, fossa ascensore,
   vasche, giunti.
7. **Elementi in vista**: finitura del calcestruzzo, casseri, smussi.
8. **Output**: registro dei conflitti con tavola strutturale, tavola
   architettonica, posizione, proposta.

## Errori da evitare

- Scoprire in cantiere che la doccia a filo non ha il ribasso.
