---
name: revisione-stratigrafia
description: "Legge una stratigrafia o un pacchetto costruito da altri (parete, copertura, solaio contro terra, sistema a cappotto, facciata ventilata) e dice cosa non fa: strato di tenuta all'acqua e all'aria mancante o ambiguo, posizione del controllo del vapore rispetto al clima, isolamento interrotto, compatibilità dei materiali, reazione al fuoco delle facciate (guida tecnica VVF sulle facciate), durabilità, prestazione dichiarata senza documento, spessori non realistici. Usare per \"rivedi questa stratigrafia\", \"il pacchetto funziona?\", \"assembly review\", \"controlla il cappotto\". Restituisce osservazioni per strato con il documento mancante."
license: MIT
metadata:
  titolo: "Revisione stratigrafia"
  sintesi: "Leggi una stratigrafia altrui e dì cosa non fa"
  area: "involucro-energia"
  tag: "Involucro, Revisione"
  sostituisce: "assembly-review"
---

# Revisione stratigrafia

Una stratigrafia è un elenco di materiali; un involucro è un insieme di
funzioni. La revisione chiede, per ogni funzione, chi la svolge.

## Procedura

1. **Stratigrafia** dall'interno all'esterno con spessori e materiali, clima,
   uso degli ambienti interni (umidità).
2. **Funzioni**: per ogni strato di controllo (acqua, aria, vapore, calore,
   fuoco, acustica, struttura) quale materiale lo svolge.
3. **Problemi tipici**: barriera al vapore sul lato sbagliato; due strati a
   bassa permeabilità che intrappolano umidità; isolamenti combustibili in
   facciata senza le misure richieste dalla guida tecnica VVF; tasselli e
   profili di partenza non previsti; prestazione U dichiarata senza calcolo.
4. **Documenti** mancanti: calcolo di trasmittanza, verifica igrometrica
   (`verifica-condensa`), classe di reazione al fuoco, ETA del sistema a cappotto.
5. **Output**: tabella per strato con osservazione, gravità, documento richiesto.

## Errori da evitare

- Valutare un cappotto senza sapere se è un sistema certificato (ETA) o
  componenti assemblati.
