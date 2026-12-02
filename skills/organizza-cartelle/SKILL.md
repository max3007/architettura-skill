---
name: organizza-cartelle
description: "Riordina una cartella di progetto disordinata in una struttura che l'utente approva prima di spostare qualsiasi file: proposta di tassonomia (per fase, disciplina, ente, tipo di documento, o secondo lo schema dello studio e la codifica UNI 11337/ISO 19650), regole di nomina dei file (data AAAA-MM-GG, codice, revisione), elenco degli spostamenti previsti, gestione dei duplicati e delle versioni, registro delle operazioni per poterle annullare. Usare per \"organizza la cartella\", \"riordina i file del progetto\", \"struttura cartelle studio\", \"rinomina i file\", \"archiviazione\". Non cancella niente e non sposta senza conferma."
license: MIT
metadata:
  titolo: "Organizza cartelle"
  sintesi: "Riordina una cartella con una tassonomia che approvi prima"
  area: "studio"
  tag: "Studio, Gestione documenti"
  sostituisce: "file-organizer"
---

# Organizza cartelle

Spostare file senza un piano approvato produce un disordine diverso. Prima la
tassonomia e l'elenco degli spostamenti, poi, dopo l'ok, le operazioni.

## Procedura

1. **Inventario** della cartella: numero di file, tipi, date, dimensioni,
   duplicati (stesso contenuto), versioni (stesso nome con suffissi).
2. **Tassonomia** proposta, adattata al progetto (es. `00_Contratto`,
   `01_Rilievi`, `02_Progetto/ARC`, `03_Pratiche/SUE`, `03_Pratiche/VVF`,
   `04_Gara`, `05_Cantiere/Verbali`, `06_Chiusura`), o schema dello studio.
3. **Regole dei nomi**: `AAAA-MM-GG_codice_descrizione_revN.ext`.
4. **Piano** degli spostamenti e rinomine (tabella da → a); duplicati in una
   cartella `_da_verificare`, mai cancellati.
5. **Conferma** dell'utente, poi esecuzione con registro `_registro_spostamenti.csv`
   per poter annullare.
6. **Verifica** finale: conteggio file prima e dopo.

## Regole

- Mai cancellare. Mai sovrascrivere. Mai spostare senza conferma.
