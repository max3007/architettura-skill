---
name: sito-progetto-builder
description: "Trasforma un PDF di progetto o una cartella di immagini in una singola pagina web autonoma (un file HTML con immagini incorporate o in una cartella) da inviare come link o pubblicare: copertina, testo breve, immagini con didascalie, tavole principali, dati essenziali, crediti. Usare per \"pagina web del progetto\", \"sito per presentare il progetto\", \"condividere il progetto con un link\", \"portfolio di un progetto\", \"pagina per il committente\". Ottimizza le immagini, rispetta i diritti sulle immagini e i dati personali, non pubblica nulla senza conferma."
license: MIT
metadata:
  titolo: "Sito progetto builder"
  sintesi: "Da PDF o immagini a una pagina web da inviare con un link"
  area: "progettazione"
  tag: "Comunicazione, Presentazione"
  sostituisce: "project-website-builder"
---

# Sito progetto builder

Un committente o una giuria apre un link sul telefono più volentieri di un PDF
da 80 MB. Questa skill produce una pagina sola, leggera e leggibile ovunque.

## Procedura

1. **Materiali**: PDF o immagini, testo, crediti (autori, fotografi,
   collaboratori, consulenti), dati del progetto da mostrare (e quelli da NON
   mostrare: indirizzi privati, nomi dei committenti, planimetrie di abitazioni
   private se non autorizzate).
2. **Estrazione**: pagine del PDF come immagini (se disponibili strumenti come
   PyMuPDF o pdftoppm), ridimensionate (lato lungo ≈ 2000 px) e compresse.
3. **Struttura**: copertina con titolo e immagine; testo breve (150–300
   parole); galleria con didascalie; tavole principali ingrandibili; scheda dati;
   crediti; contatti.
4. **Realizzazione**: HTML e CSS in un unico file o in una cartella con le
   immagini; nessuna dipendenza esterna; leggibile da mobile; testi in italiano.
5. **Verifica**: peso totale, visualizzazione da mobile, testi alternativi
   delle immagini, diritti sulle foto.
6. **Pubblicazione**: solo su conferma esplicita e dove indicato dall'utente.

## Errori da evitare

- Pubblicare foto senza crediti o senza autorizzazione del fotografo.
- Pagine da decine di MB per immagini non compresse.
