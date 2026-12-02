---
name: lettura-correzioni-grafiche
description: "Legge una tavola corretta a mano o con annotazioni digitali (correzioni del capoprogetto, osservazioni del committente, del RUP, della DL, del verificatore, dell'impresa) e la trasforma in un elenco di azioni che qualcuno può eseguire: posizione, cosa cambiare, chi, priorità, domande dove la correzione è ambigua o in conflitto con altre tavole. Usare per \"leggi le correzioni\", \"redline\", \"trasforma le annotazioni in lista\", \"osservazioni sul PDF\", \"markup\". Non interpreta oltre ciò che si legge; segnala le annotazioni illeggibili."
license: MIT
metadata:
  titolo: "Lettura correzioni grafiche"
  sintesi: "Da una tavola annotata a una lista di azioni eseguibili"
  area: "cantiere"
  tag: "Elaborati, Revisione, Gestione progetto"
  sostituisce: "markup-reader"
---

# Lettura correzioni grafiche

Le correzioni a mano sono veloci da scrivere e lente da eseguire. Trasformarle
in una lista evita di dimenticarne metà.

## Procedura

1. **Tavola**: codice, revisione, autore delle annotazioni, data.
2. **Annotazioni** numerate in ordine di lettura (da sinistra a destra, dall'alto
   in basso) con posizione (griglia, locale, quota).
3. **Per ciascuna**: cosa chiede, tipo (`modifica`, `domanda`, `verifica`,
   `refuso`), tavole collegate che cambiano di conseguenza, chi esegue,
   priorità.
4. **Ambiguità e conflitti** con altre annotazioni o tavole: domanda all'autore.
5. **Output**: lista azioni, domande, annotazioni illeggibili.

## Errori da evitare

- Correggere la pianta e dimenticare la sezione e l'abaco collegati.
