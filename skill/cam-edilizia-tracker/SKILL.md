---
name: cam-edilizia-tracker
description: "Tiene la verifica dei Criteri Ambientali Minimi per l'edilizia (DM 23 giugno 2022 e successive modifiche) obbligatori negli appalti pubblici di progettazione e lavori (art. 57 D.Lgs. 36/2023): criteri per il progetto di interventi edilizi (inserimento naturalistico, permeabilità, prestazioni energetiche, qualità dell'aria, acustica, luce naturale, materiali con contenuto di riciclato e relative certificazioni, disassemblabilità), criteri per il cantiere, criteri premianti. Usare per \"CAM edilizia\", \"relazione CAM\", \"criteri ambientali minimi\", \"verifica CAM\", \"materiali riciclati CAM\". Costruisce la tabella criterio per criterio con elaborato di riferimento e mezzo di verifica, dal testo del decreto fornito o letto dall'utente."
license: MIT
metadata:
  titolo: "CAM edilizia tracker"
  sintesi: "Criteri Ambientali Minimi: criterio, elaborato e mezzo di verifica"
  area: "involucro-energia"
  tag: "Sostenibilità, Lavori pubblici, Verifica"
---

# CAM edilizia tracker

Nei lavori pubblici i CAM non sono facoltativi: il progetto deve dimostrare il
rispetto di ogni criterio applicabile con una relazione e con i mezzi di verifica
che il decreto indica. Questa skill tiene la tabella che sostiene la relazione.

## Ambito e limiti — leggere prima

**Cosa fa.** Costruisce in `docs/cam/` una tabella con un riga per criterio
applicabile (testo del decreto fornito), l'elaborato che lo soddisfa, il mezzo
di verifica, lo stato; prepara la struttura della relazione CAM.

**Cosa non fa.** Non riproduce il decreto a memoria: lavora sul testo vigente che
fornisci (verifica le modifiche successive); non certifica i materiali; non
decide l'applicabilità di un criterio senza motivazione.

## Procedura

1. Indice: `python3 scripts/registro.py init --dir docs/cam --titolo "Verifiche CAM" --colonne "Data,Fase,Criteri applicabili,Soddisfatti,Aperti,File"`
2. **Testo e versione** del decreto con data; tipo di affidamento e fase
   (PFTE, esecutivo, lavori).
3. **Criteri**: per sezione del decreto, elenca i criteri con codice e titolo.
   Per ciascuno: applicabile sì/no con motivazione.
4. **Tabella** `docs/cam/<progetto>-cam.csv`:
   `Codice,Criterio,Applicabile,Motivazione,Elaborato,Mezzo di verifica,Responsabile,Stato,Note`.
5. **Materiali**: per i criteri sul contenuto di riciclato o recuperato,
   elenca i materiali del computo, la percentuale richiesta (dal testo) e le
   certificazioni accettate; da riportare nel capitolato.
6. **Cantiere**: criteri per l'impresa da inserire nel capitolato speciale.
7. **Relazione**: struttura per criterio, con rimando agli elaborati.

## Regole

- Ogni criterio non applicabile ha la motivazione scritta.
- Le percentuali e i requisiti si citano dal testo vigente, con articolo.

## Errori da evitare

- Inserire i CAM nella relazione senza tradurli in voci di capitolato.
- Usare la versione dei CAM superata.

## Risorse

`scripts/registro.py` — indice delle verifiche in `docs/cam/`.
