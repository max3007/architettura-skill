---
name: audit-standard-grafici
description: "Controlla un set di tavole per le convenzioni che lo rendono leggibile, non per ciò che rappresenta: cartigli completi e coerenti (codice, titolo, scala, revisione, data, firme e timbri), codifica degli elaborati coerente con l'elenco (anche secondo UNI 11337/ISO 19650 se richiesto), nord e scala grafica, legende, spessori e tipi di linea, campiture, quotature, nomi e codici dei locali, richiami a sezioni e dettagli esistenti, tabella revisioni e nuvolette, orientamento e formati (UNI EN ISO 5457). Usare per \"audit grafico\", \"controllo standard di disegno\", \"tavole pronte per l'emissione?\", \"cartigli\". Restituisce le non conformità per tavola."
license: MIT
metadata:
  titolo: "Audit standard grafici"
  sintesi: "Controlla le convenzioni che rendono leggibile un set di tavole"
  area: "cantiere"
  tag: "Elaborati, Revisione, Qualità"
  sostituisce: "drawing-standards-audit"
---

# Audit standard grafici

Un set con richiami a dettagli inesistenti o cartigli incoerenti genera
richieste di chiarimento e integrazioni, anche se il progetto è giusto.

## Procedura

1. **Standard** di riferimento: manuale grafico dello studio, capitolato
   informativo BIM, norme indicate (UNI EN ISO 5457 formati, UNI EN ISO 128
   linee, UNI 11337 codifiche).
2. **Per tavola**: cartiglio completo; codice coerente con l'elenco; scala e
   nord; legenda; quote; nomi dei locali; tabella revisioni e nuvolette.
3. **Richiami incrociati**: ogni sezione e dettaglio richiamato esiste nella
   tavola indicata e viceversa.
4. **Set**: elenco elaborati coerente con i cartigli; formati; numerazione
   senza buchi.
5. **Output**: tabella `Tavola | Voce | Problema | Gravità`, sintesi.

## Errori da evitare

- Emettere un set con richiami a dettagli spostati in un'altra tavola.
