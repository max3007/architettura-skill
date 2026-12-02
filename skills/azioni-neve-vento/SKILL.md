---
name: azioni-neve-vento
description: "Raccoglie i parametri di sito per le azioni di neve e vento e per la temperatura secondo le NTC 2018 (§3.3 vento, §3.4 neve, §3.5 temperatura) e la Circolare 7/2019: zona, altitudine sul livello del mare, classe di rugosità e categoria di esposizione, coefficiente topografico, periodo di ritorno, coefficienti di forma delle coperture e accumuli. Usare per \"carico neve\", \"azione del vento\", \"zona vento\", \"qsk\", \"pressione cinetica\", \"categoria di esposizione\", \"criteri di progetto del sito\". Produce una scheda dei criteri con fonte per ogni dato e calcola i valori caratteristici con le formule e le tabelle fornite dall'utente o citate dal testo vigente."
license: MIT
metadata:
  titolo: "Azioni neve e vento"
  sintesi: "Parametri di sito per neve, vento e temperatura secondo le NTC"
  area: "normativa"
  tag: "Strutture, Involucro, Progetto preliminare"
  sostituisce: "wind-snow-lookup"
---

# Azioni neve e vento

Le azioni climatiche condizionano coperture, facciate continue, parapetti e
fissaggi: i dati di sito servono all'architetto ben prima della relazione di
calcolo. Questa skill li raccoglie in una scheda condivisa con lo strutturista e
il facciatista.

## Ambito e limiti — leggere prima

**Cosa fa.** Determina la zona per neve e vento dalla provincia/regione e dalle
mappe fornite, registra altitudine, rugosità, esposizione e topografia, e
calcola i valori caratteristici con i parametri dell'utente o del testo citato.

**Cosa non fa.** Non sostituisce la relazione di calcolo; non tratta effetti
dinamici, galleria del vento, edifici alti o forme non coperte dai coefficienti
di normativa; non sceglie il periodo di ritorno diverso da quello di norma senza
indicazione del progettista strutturale.

## Procedura

1. **Sito.** Comune e provincia, altitudine sul livello del mare (fonte: rilievo,
   CTR), distanza dalla costa, morfologia (crinale, pendio, pianura), ostacoli.
2. **Neve.** Zona; valore di riferimento al suolo e dipendenza dalla quota
   (formule della tabella NTC, fornite o citate); coefficiente di esposizione e
   termico; coefficienti di forma per la geometria della copertura, inclusi
   accumuli contro parapetti, volumi emergenti, coperture a quote diverse.
3. **Vento.** Zona, velocità base di riferimento e parametri di quota; classe di
   rugosità del terreno e categoria di esposizione (con motivazione: la scelta è
   frequentemente contestata); coefficiente topografico; pressione cinetica di
   riferimento; coefficienti di pressione per pareti e copertura, zone d'angolo.
4. **Temperatura.** Valori estremi dell'aria per la zona (utili a giunti,
   facciate, impianti).
5. **Scheda** con: dato | valore | fonte (tabella/figura/pagina) | note.
   Evidenzia i valori che governano parapetti e facciate.

## Regole

- Ogni parametro ha fonte e paragrafo; le scelte (rugosità, esposizione)
  hanno anche la motivazione scritta.
- Le formule usate si riportano accanto al risultato.
- Se lo strutturista ha già fissato i parametri, la scheda li riprende e cita
  la sua relazione: niente doppie fonti discordanti.

## Errori da evitare

- Usare la quota del capoluogo invece di quella del sito.
- Scegliere la rugosità A (aree urbane dense) per un edificio isolato ai margini.
- Dimenticare gli accumuli di neve dietro parapetti e cambi di quota.
