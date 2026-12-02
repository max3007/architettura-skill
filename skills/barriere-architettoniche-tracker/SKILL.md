---
name: barriere-architettoniche-tracker
description: "Costruisce e aggiorna la checklist di conformità alla normativa sul superamento delle barriere architettoniche per un progetto: livelli di accessibilità, visitabilità e adattabilità (L. 13/1989, DM 236/1989), edifici pubblici e aperti al pubblico (DPR 503/1996), artt. 77-82 DPR 380/2001, norme regionali. Usare per \"checklist barriere architettoniche\", \"relazione L. 13/89\", \"dichiarazione di conformità barriere\", \"tracker accessibilità\", \"visitabilità\", \"adattabilità\". Produce un CSV voce per voce in docs/barriere/ con stato, riferimento e tavola, e prepara la base per la relazione tecnica e la dichiarazione del progettista. Non stabilisce l'esito di una voce senza misura e fonte."
license: MIT
metadata:
  titolo: "Barriere architettoniche tracker"
  sintesi: "Checklist di accessibilità, visitabilità e adattabilità per il progetto"
  area: "normativa"
  tag: "Accessibilità, Verifica, Titoli abilitativi"
  sostituisce: "ada-tracker"
---

# Barriere architettoniche tracker

La dichiarazione di conformità alla normativa sulle barriere architettoniche
allegata al titolo edilizio è una firma del progettista. Questo tracker tiene
traccia di ogni voce che la sostiene: dove si trova nel progetto, con quale
misura, in base a quale punto della norma.

## Ambito e limiti — leggere prima

**Cosa fa.** Crea in `docs/barriere/` un CSV con una riga per requisito
applicabile, raggruppato per ambito (spazi esterni, parcheggi, accessi, percorsi
orizzontali, scale e rampe, ascensori, unità immobiliari, servizi igienici,
arredi fissi, segnaletica), e ne tiene lo stato.

**Cosa non fa.** Non decide quale livello si applica a quale parte (lo dichiari
tu in base al tipo di edificio e alla destinazione); non fornisce misure; non
sostituisce la relazione tecnica e la dichiarazione firmate dal progettista.

## Procedura

1. **Inizializza** (una volta per progetto):
   `python3 scripts/registro.py init --dir docs/barriere --titolo "Barriere architettoniche" --colonne "Data,Progetto,Fonti,Righe,CSV,Note"`
2. **Classifica.** Tipo di edificio (residenziale privato, pubblico, aperto al
   pubblico, luogo di lavoro), intervento (nuova costruzione, ristrutturazione
   integrale, intervento parziale), numero di piani e unità, presenza di
   ascensore. Per ogni parte del progetto: accessibilità, visitabilità o
   adattabilità, con la motivazione e il punto di norma.
3. **Costruisci il CSV** `docs/barriere/<progetto>-checklist.csv` con colonne:
   `ID,Ambito,Requisito,Livello,Fonte,Limite,Valore_progetto,Tavola,Stato,Note`.
   Stato: `conforme`, `non conforme`, `da verificare`, `non applicabile` (con
   motivo), `soluzione alternativa` (con relazione, art. 7.5 DM 236/89).
4. **Compila** con l'utente per ambito. Limite e valore li fornisce l'utente o
   un file indicato; mai a memoria.
5. **Riepiloga** in Markdown: conteggi per stato, voci aperte, soluzioni
   alternative che richiedono relazione, elementi da inserire negli elaborati
   (es. ascensore futuro per adattabilità, spazi riservati).
6. **Registra** il riepilogo:
   `python3 scripts/registro.py aggiungi --dir docs/barriere --valore Progetto=... --valore Righe=... --valore CSV=...`

## Regole

- `non applicabile` sempre con motivo.
- Le soluzioni alternative sono possibili solo se la fonte lo consente e vanno
  motivate: la skill prepara la traccia, non la valutazione.
- Ogni aggiornamento conserva le righe precedenti; gli stati cambiano con data.

## Errori da evitare

- Trattare l'adattabilità come "si farà poi": gli spazi vanno dimostrati oggi
  negli elaborati.
- Dimenticare parcheggi riservati, percorsi esterni e segnaletica.
- Confondere la conformità del bagno con quella del percorso per arrivarci.

## Dove cercare (senza valori)

L. 13/1989; DM 236/1989 (criteri di progettazione e specifiche tecniche); DPR
503/1996; DPR 380/2001 artt. 77-82; leggi regionali e regolamenti edilizi;
D.Lgs. 81/2008 per i luoghi di lavoro.

## Risorse

`scripts/registro.py` — crea e aggiorna l'indice in `docs/barriere/`.
