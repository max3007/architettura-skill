---
name: richieste-chiarimento-tracker
description: "Tiene il registro delle richieste di chiarimento dell'impresa e delle risposte della direzione lavori o del progettista (RFI), con data, oggetto, elaborati coinvolti, tempo di risposta rispetto al termine contrattuale, effetto su costi e tempi, e osserva gli schemi che le singole risposte nascondono: discipline o tavole con più richieste, richieste che preparano riserve, ritardi di risposta che diventano giustificazioni di ritardo. Usare per \"registro RFI\", \"richieste di chiarimento\", \"quante domande sull'impianto elettrico\", \"tempi di risposta\". Produce statistiche e allarmi."
license: MIT
metadata:
  titolo: "Richieste di chiarimento tracker"
  sintesi: "Registro delle richieste di chiarimento e degli schemi che nascondono"
  area: "cantiere"
  tag: "Direzione lavori, Gestione progetto"
  sostituisce: "rfi-tracker"
---

# Richieste di chiarimento tracker

Una richiesta di chiarimento è una domanda; venti sulla stessa tavola sono un
problema di progetto; una risposta in ritardo è una giustificazione di ritardo
per l'impresa.

## Procedura

1. Registro `docs/chiarimenti/registro.md`:
   `N. | Data ricezione | Oggetto | Elaborati | Disciplina | Richiesta di | Termine risposta | Data risposta | Giorni | Effetto costo | Effetto tempo | Stato`.
2. **Termini** di risposta dal contratto (fonte).
3. **Schemi**: richieste per disciplina e tavola; tempi medi di risposta;
   richieste con effetto economico dichiarato (possibili riserve); richieste
   ripetute sullo stesso tema.
4. **Allarmi**: risposte scadute, temi ricorrenti, richieste che toccano
   elaborati in revisione.
5. **Report** periodico per la riunione di cantiere.

## Errori da evitare

- Rispondere via telefono senza registrare.
