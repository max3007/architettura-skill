---
name: lettura-foto-cantiere
description: "Legge una fotografia di cantiere o di un edificio esistente per ciò che mostra e ciò che non può mostrare: elementi riconoscibili, stato di avanzamento, conformità visiva al progetto (posizione, sequenza degli strati, presenza di nastri, risvolti, sigillature, ancoraggi), difetti visibili, rischi per la sicurezza; dichiara ciò che non è verificabile da foto (spessori, prestazioni, ciò che sta dietro, scala senza riferimento). Usare per \"guarda questa foto\", \"è posato bene?\", \"documentazione fotografica\", \"foto del cantiere\", \"cosa vedi in questa immagine\". Utile per verbali di sopralluogo e prove di corretta posa."
license: MIT
metadata:
  titolo: "Lettura foto cantiere"
  sintesi: "Cosa mostra una foto di cantiere e cosa non può mostrare"
  area: "cantiere"
  tag: "Cantiere, Direzione lavori, Sopralluogo"
  sostituisce: "photo-reader"
---

# Lettura foto cantiere

Una foto prova ciò che si vede, nel momento in cui è stata scattata. Il resto è
interpretazione, e va scritto come tale.

## Procedura

1. **Metadati**: data e ora, luogo, autore, direzione di ripresa se nota.
2. **Osservazione**: elementi riconoscibili, materiali, stato della lavorazione.
3. **Confronto** con il progetto (se fornito): posizione, sequenza degli strati,
   accessori di posa visibili.
4. **Difetti e rischi** visibili, con la parte dell'immagine.
5. **Limiti**: ciò che la foto non può provare (spessori, prestazioni, parti
   nascoste, misure senza riferimento).
6. **Output**: `visto | dedotto | non verificabile`, e cosa fotografare o
   verificare in più.

## Errori da evitare

- Dichiarare "posato correttamente" ciò che è coperto.
