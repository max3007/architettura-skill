---
name: verifica-condensa
description: "Traccia il profilo di temperatura e di pressione di vapore attraverso una stratigrafia e trova dove si raggiunge la saturazione (metodo di Glaser secondo UNI EN ISO 13788, condizioni mensili), e verifica il rischio di muffa sulla superficie interna (fattore di temperatura fRsi): conduttività, spessori e fattori di resistenza al vapore dei materiali forniti dall'utente o da schede, condizioni climatiche esterne e interne dalla norma indicata (UNI 10349, classi di umidità). Usare per \"verifica di condensa\", \"diagramma di Glaser\", \"verifica igrometrica\", \"rischio muffa\", \"punto di rugiada\", \"fRsi\". Ricorda i limiti del metodo stazionario e quando serve un'analisi dinamica (UNI EN 15026)."
license: MIT
metadata:
  titolo: "Verifica condensa"
  sintesi: "Profilo di temperatura e vapore e punto di condensa nella stratigrafia"
  area: "involucro-energia"
  tag: "Involucro, Calcolo, Verifica"
  sostituisce: "condensation-check"
---

# Verifica condensa

La verifica igrometrica è richiesta dai requisiti minimi energetici per molti
interventi, e serve comunque per capire se un pacchetto può bagnarsi.

## Procedura

1. **Stratigrafia** dall'interno: spessore s, conduttività λ, fattore μ (o sd)
   per ogni strato, con fonte (scheda tecnica, UNI 10351, UNI EN ISO 10456).
   Resistenze superficiali dalla norma indicata.
2. **Condizioni**: temperatura e umidità esterne mensili (fonte), interne
   (temperatura di progetto e classe di umidità o valore fornito).
3. **Profilo termico**: R totale, flusso q = ΔT / R, temperature alle interfacce.
4. **Pressioni**: di saturazione alle temperature calcolate (formula della norma),
   pressione di vapore reale lungo lo spessore in funzione di sd.
5. **Condensa**: dove la pressione reale supera quella di saturazione;
   quantità accumulata e rievaporazione su base annua.
6. **Muffa**: fRsi di progetto contro fRsi minimo per il mese critico.
7. **Esito e limiti**: il metodo non considera capillarità, pioggia battente,
   umidità di costruzione: per murature storiche, isolamento interno e legno,
   suggerisci la simulazione dinamica.

| Interfaccia | T (°C) | psat (Pa) | p (Pa) | Condensa |
|---|---|---|---|---|

## Errori da evitare

- Usare μ di un materiale "simile" senza scheda.
- Concludere "nessun rischio" su isolamento interno di muratura storica con Glaser.
