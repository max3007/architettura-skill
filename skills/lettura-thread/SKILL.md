---
name: lettura-thread
description: "Legge una catena di email, PEC o messaggi (WhatsApp, chat di progetto) e dice cosa è stato davvero deciso, da chi e quando, cosa è rimasto in sospeso, quali richieste non hanno avuto risposta, quali affermazioni potrebbero contare in un contenzioso o in una variante. Usare per \"cosa si è deciso in questa mail\", \"riassumi il thread\", \"chi ha approvato\", \"leggi questa catena di messaggi\", \"ricostruisci la conversazione\". Distingue decisioni, proposte e opinioni; cita il messaggio e la data; segnala decisioni prese da chi non aveva titolo."
license: MIT
metadata:
  titolo: "Lettura thread"
  sintesi: "Cosa è stato davvero deciso in una catena di email o messaggi"
  area: "studio"
  tag: "Comunicazione, Lettura documenti, Contenzioso"
  sostituisce: "thread-reader"
---

# Lettura thread

Dopo trenta messaggi nessuno ricorda chi ha detto sì a cosa. La lettura
ricostruisce le decisioni e chi le ha prese.

## Procedura

1. **Ordine** cronologico dei messaggi (le risposte citate possono confondere).
2. **Partecipanti** e loro ruolo e titolo a decidere.
3. **Classificazione** dei contenuti: `decisione`, `proposta`, `richiesta`,
   `informazione`, `opinione`, con messaggio e data.
4. **Sospesi**: richieste senza risposta, proposte non accettate esplicitamente.
5. **Rischi**: decisioni con effetti su costi o tempi non formalizzate;
   decisioni di chi non aveva titolo.
6. **Output**: sintesi, tabella delle decisioni, sospesi, proposta di email di
   conferma (`/scrivi-email`) e aggiornamento di `registro-progetto`.

## Errori da evitare

- Trattare un "ok" generico come approvazione di una variante.
