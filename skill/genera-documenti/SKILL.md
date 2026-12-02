---
name: genera-documenti
description: "Trasforma testi in Markdown prodotti dalle altre skill (relazioni, verbali, lettere, tabelle, quadri comparativi) in documenti Word (.docx), Excel (.xlsx) o PDF pronti da trasmettere: intestazione dello studio, dati del progetto, numerazione delle pagine, tabelle formattate, firme e timbri come segnaposto, nome file secondo la codifica degli elaborati. Usare per \"trasforma in Word\", \"esporta in PDF\", \"fai l'Excel di questa tabella\", \"documento da allegare alla PEC\", \"impagina la relazione\". Usa le librerie disponibili nell'ambiente (python-docx, openpyxl, pandoc o strumenti equivalenti) e verifica il risultato aprendolo."
license: MIT
metadata:
  titolo: "Genera documenti"
  sintesi: "Da Markdown a Word, Excel o PDF pronti da trasmettere"
  area: "studio"
  tag: "Documenti, Comunicazione"
  sostituisce: "aec-doc-gen"
---

# Genera documenti

Le skill producono Markdown; gli enti e i committenti vogliono PDF firmati e
fogli di calcolo. Questa skill fa il passaggio con un'impaginazione coerente.

## Procedura

1. **Sorgente** Markdown e **formato** richiesto; destinatario e uso
   (deposito, PEC, gara, interno).
2. **Modello**: intestazione dello studio (dati forniti dall'utente), dati del
   progetto, codice elaborato e revisione, piè di pagina con numerazione.
3. **Strumento**: controlla cosa è installato (pandoc, python-docx, openpyxl,
   librerie PDF); se manca, proponi l'installazione o un'alternativa.
4. **Conversione**: tabelle con intestazioni ripetute, titoli con stili,
   elenchi, segnaposto per firma e timbro (la firma digitale si appone dopo,
   con lo strumento dell'utente: PAdES/CAdES).
5. **Verifica**: apri il file prodotto, controlla tabelle e caratteri accentati,
   numero di pagine; per i depositi, formato PDF/A se richiesto dal portale.
6. **Nome file** secondo la codifica (`registro-elaborati`).

## Errori da evitare

- Inviare un PDF non conforme al formato richiesto dal portale (es. PDF/A).
