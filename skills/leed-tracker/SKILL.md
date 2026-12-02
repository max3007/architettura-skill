---
name: leed-tracker
description: "Costruisce e aggiorna la scorecard LEED di un progetto (v4.1 o v5, BD+C, ID+C, O+M, secondo la versione scelta) e stima il livello di certificazione: l'utente fornisce la scorecard ufficiale USGBC (crediti, prerequisiti, punti massimi, soglie) e dichiara lo stato di ogni credito (Sì / Forse / No / NA); lo script somma i punti certi e potenziali e segnala i prerequisiti aperti. Collega i crediti ai requisiti italiani che li sostengono (CAM, Legge 10, DPCM acustico, regolamento d'igiene). Usare per \"scorecard LEED\", \"punteggio LEED\", \"tracker LEED\", \"LEED Gold\", \"crediti LEED\". Non decide se un credito è ottenibile: lo decide il LEED AP con il team."
license: MIT
metadata:
  titolo: "LEED tracker"
  sintesi: "Scorecard LEED con punteggio e livello previsto"
  area: "involucro-energia"
  tag: "Sostenibilità, Certificazioni, Verifica"
  sostituisce: "leed-tracker"
---

# LEED tracker

LEED è diffuso in Italia soprattutto per uffici, logistica e grandi interventi
privati. L'originale americano conteneva la scorecard v4.1 con i punteggi; qui
la scorecard la fornisci tu dalla versione ufficiale, così non invecchia senza
che nessuno se ne accorga (LEED v5 è in vigore dal 2025 accanto alla v4.1).

## Ambito e limiti — leggere prima

**Cosa fa.** Inizializza `docs/leed/<progetto>-scorecard.csv` dal modello,
la compila con i crediti della scorecard ufficiale fornita, registra lo stato,
calcola punti e livello con `scripts/punteggio.py`, scrive un riepilogo.

**Cosa non fa.** Non contiene crediti o punteggi; non decide l'ottenibilità; non
prepara la documentazione per GBCI.

## Procedura

1. **Protocollo e versione**: sistema di rating, versione, soglie di
   certificazione (dal documento ufficiale). Conferma con l'utente.
2. **Scorecard**: copia `assets/scorecard-modello.csv` e inserisci crediti e
   prerequisiti con punti massimi, citando la fonte (file della scorecard).
3. **Stato**: per ogni credito, Sì / Forse / No / NA, punti dichiarati, nota con
   il responsabile e il documento che lo sosterrà.
4. **Calcolo**: `python3 scripts/punteggio.py docs/leed/<progetto>-scorecard.csv --soglie "Certified=..,Silver=..,Gold=..,Platinum=.."`
5. **Riepilogo**: punti certi e potenziali, livello, prerequisiti aperti,
   crediti "Forse" con maggiore valore e la decisione che li sbloccherebbe.
6. **Collegamenti italiani**: per ciascun credito indica se è sostenuto da un
   obbligo nazionale (CAM, requisiti energetici, acustica) o da una scelta.

## Regole

- Un prerequisito non confermato rende nulla la stima: va detto in testa.
- La versione del protocollo si scrive in ogni riepilogo.

## Risorse

- `scripts/punteggio.py` — somma per categoria e livello (nessun dato incluso).
- `assets/scorecard-modello.csv` — intestazione della scorecard.
