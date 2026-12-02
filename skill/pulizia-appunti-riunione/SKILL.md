---
name: pulizia-appunti-riunione
description: "Trasforma appunti grezzi di una riunione (testo veloce, trascrizione, note vocali trascritte, foto di una lavagna) in un verbale strutturato: data, luogo, partecipanti, punti discussi, decisioni prese con chi ha deciso, azioni con responsabile e scadenza, questioni aperte, prossima riunione. Usare per \"pulisci gli appunti\", \"fai il verbale\", \"trasforma in azioni\", \"riassunto della riunione\", \"verbale di riunione\". Non inventa decisioni o scadenze non presenti negli appunti: le segnala come da confermare; aggiunge le azioni al registro di progetto."
license: MIT
metadata:
  titolo: "Pulizia appunti riunione"
  sintesi: "Da appunti grezzi a verbale con decisioni e azioni"
  area: "studio"
  tag: "Riunioni, Gestione progetto"
  sostituisce: "meeting-notes-cleaner"
---

# Pulizia appunti riunione

Un verbale vale per le decisioni e le azioni che contiene. Tutto il resto è
contesto.

## Procedura

1. **Intestazione**: progetto, data, luogo o modalità, partecipanti e assenti.
2. **Estrazione** dagli appunti:
   - decisioni (chi ha deciso, cosa);
   - azioni (cosa, chi, entro quando);
   - questioni aperte (chi deve rispondere);
   - informazioni rilevanti.
3. **Incertezze**: decisioni, nomi o date non chiari nel testo → `da confermare`.
4. **Verbale** in Markdown, con elenco azioni in tabella.
5. **Registro**: aggiungi azioni e decisioni a `registro-progetto`.
6. **Invio**: proponi il testo per l'invio ai partecipanti con richiesta di
   osservazioni entro un termine.

## Regole

- Mai scadenze o responsabili inventati.
