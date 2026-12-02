---
name: lettura-programma-funzionale
description: "Legge un programma funzionale, un documento preliminare alla progettazione o un elenco di spazi per capire su cosa poggiano i numeri: superfici nette o lorde, parametri per utente, standard di settore (scolastici, sanitari, uffici) citati o impliciti, coefficienti di distribuzione, crescita futura, spazi mancanti (tecnici, distributivi, depositi), doppi conteggi. Usare per \"leggi il programma\", \"da dove vengono queste superfici\", \"il programma è realistico\", \"superfici richieste\", \"documento preliminare\". Restituisce i numeri ricalcolati con le assunzioni esplicite e le domande da porre."
license: MIT
metadata:
  titolo: "Lettura programma funzionale"
  sintesi: "Su cosa poggiano i numeri di un programma funzionale"
  area: "progettazione"
  tag: "Programma, Lettura documenti, Avvio progetto"
  sostituisce: "program-reader"
---

# Lettura programma funzionale

Un programma dice "1.200 m²" senza dire se sono netti, lordi o calpestabili, né
quanto spazio distributivo e tecnico presuppone. La differenza può valere il
30% della superficie.

## Procedura

1. **Struttura**: elenco spazi, quantità, superfici unitarie, totali.
2. **Natura dei numeri**: netti o lordi? Se netti, quale coefficiente di
   distribuzione e servizi è previsto per arrivare al lordo? Se non è scritto, è
   la prima domanda.
3. **Parametri**: superfici per utente o per posto, standard di settore citati
   (testo fornito); parametri impliciti ricostruiti e segnalati.
4. **Mancanze**: locali tecnici, depositi, servizi igienici, spazi per
   impianti, distribuzione verticale, aree esterne.
5. **Controlli aritmetici**: totali, doppi conteggi, unità.
6. **Output**: tabella ricalcolata (netto → lordo con coefficienti dichiarati),
   assunzioni, domande per il committente.

## Errori da evitare

- Confrontare la superficie del programma con la SL del piano senza conversione.
