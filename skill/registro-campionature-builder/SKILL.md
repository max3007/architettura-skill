---
name: registro-campionature-builder
description: "Costruisce dal capitolato e dagli elaborati il registro delle campionature e dei documenti da sottoporre all'approvazione della direzione lavori (campioni fisici, schede tecniche, DoP e marcatura CE, certificazioni, costruttivi d'officina, calcoli, mock-up, prove): una riga per elemento con articolo di capitolato, tipo di documento, chi lo presenta, data prevista rispetto al cronoprogramma e tempo di approvazione, approvatori (DL, progettista, consulenti, committente), stato. Usare per \"registro campionature\", \"submittal log\", \"elenco dei materiali da approvare\", \"piano delle campionature\". Mette in evidenza i materiali a lunga consegna."
license: MIT
metadata:
  titolo: "Registro campionature builder"
  sintesi: "Il registro delle campionature da approvare, ricavato dal capitolato"
  area: "cantiere"
  tag: "Campionature, Direzione lavori, Cronoprogramma"
  sostituisce: "submittal-log-builder"
---

# Registro campionature builder

Ogni materiale da approvare ha un tempo di fornitura. Il registro, costruito
all'inizio, collega le approvazioni al programma lavori.

## Procedura

1. **Fonti**: capitolato (articoli che richiedono approvazione), abachi, computo.
2. **Righe**: `ID | Articolo | Elemento | Tipo (campione, scheda, DoP, costruttivo, calcolo, mock-up, prova) | Presentato da | Data prevista | Giorni di approvazione | Approvatori | Lunga consegna | Stato`.
3. **Date** dal cronoprogramma: data di posa meno fornitura meno approvazione.
4. **Priorità**: materiali a lunga consegna e quelli su attività critiche.
5. **Output**: registro, calendario delle presentazioni, elenco critici.

## Errori da evitare

- Chiedere la campionatura del serramento quando è già in produzione.
