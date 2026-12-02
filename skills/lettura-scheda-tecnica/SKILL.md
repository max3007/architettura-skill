---
name: lettura-scheda-tecnica
description: "Legge la scheda tecnica di un'apparecchiatura o di un prodotto (pompa di calore, UTA, caldaia, quadro, ascensore, serramento, sistema di facciata, prodotto per l'impermeabilizzazione) per ciò che l'edificio deve dare: ingombri e spazi di servizio, pesi e carichi, alimentazioni elettriche e idrauliche, scarichi e condense, aria comburente e di raffreddamento, rumore (potenza e pressione sonora), condizioni di posa e limiti d'uso, certificazioni (marcatura CE, DoP, classi), manutenzione. Usare per \"leggi la scheda tecnica\", \"cosa serve per installare\", \"cut sheet\", \"dati di targa\", \"requisiti di installazione\". Restituisce un elenco di requisiti verso il progetto."
license: MIT
metadata:
  titolo: "Lettura scheda tecnica"
  sintesi: "Cosa l'edificio deve dare a un'apparecchiatura o a un prodotto"
  area: "strutture-impianti"
  tag: "Impianti, Lettura documenti, Campionature"
  sostituisce: "equipment-reader"
---

# Lettura scheda tecnica

La scheda tecnica è scritta per vendere; in fondo, in piccolo, contiene ciò che
il progetto deve garantire. Questa skill lo porta in primo piano.

## Procedura

1. **Identificazione**: produttore, modello, versione, data della scheda.
2. **Requisiti verso l'edificio**:

| Tema | Requisito | Pagina | Elaborato che lo recepisce |
|---|---|---|---|
| Ingombro e spazi di servizio | | | |
| Peso e carichi | | | |
| Elettrico (tensione, potenza, protezioni) | | | |
| Idraulico, scarichi, condense | | | |
| Aria (comburente, raffreddamento, distanze) | | | |
| Rumore (potenza/pressione e distanza) | | | |
| Condizioni di posa e limiti d'uso | | | |
| Certificazioni e documenti (CE, DoP, rapporti di prova) | | | |
| Manutenzione e accessi | | | |

3. **Mancanze**: dati necessari non presenti in scheda, da chiedere al produttore.
4. **Coerenza** con capitolato e progetto.

## Errori da evitare

- Prendere la pressione sonora "a 10 m in campo libero" come valore in un cortile.
