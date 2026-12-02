---
name: critica-progetto
description: "Fornisce una critica strutturata di un progetto (piante, sezioni, prospetti, render, relazione) su sei assi: idea e coerenza, rapporto con il contesto, organizzazione funzionale, spazio e luce, costruzione e materia, sostenibilità e durata. Per ogni asse indica punti di forza, criticità, domande aperte e una priorità. Usare per \"critica del progetto\", \"revisione di progetto\", \"cosa ne pensi\", \"pin-up\", \"crit\", \"preparare la revisione con il committente o il concorso\". Salva la critica datata in docs/critiche/ per confrontare le versioni. È un parere argomentato, non una verifica di conformità."
license: MIT
metadata:
  titolo: "Critica progetto"
  sintesi: "Una critica strutturata su sei assi, confrontabile tra versioni"
  area: "progettazione"
  tag: "Revisione, Concept, Concorsi"
  sostituisce: "design-critic"
---

# Critica progetto

Una critica utile è specifica, argomentata e ordinata per priorità. Questa skill
la struttura su sei assi e la conserva, così la versione successiva si può
confrontare con la precedente.

## I sei assi

1. **Idea e coerenza.** C'è un'idea leggibile? Il progetto la sostiene in ogni
   scala o la abbandona?
2. **Contesto.** Rapporto con lotto, strada, edifici vicini, paesaggio, storia.
3. **Organizzazione.** Programma, percorsi, adiacenze, flessibilità.
4. **Spazio e luce.** Sequenze, proporzioni, sezioni, luce naturale.
5. **Costruzione e materia.** Struttura, involucro, dettaglio, coerenza tra
   immagine e costruibilità.
6. **Sostenibilità e durata.** Energia, materiali, manutenzione, adattabilità.

## Procedura

1. Indice: `python3 scripts/registro.py init --dir docs/critiche --titolo "Critiche di progetto" --colonne "Data,Versione,Fase,Priorità alta,File"`
2. Chiedi fase, obiettivi dichiarati, a chi serve la critica (team, committente,
   giuria) e i materiali.
3. Per ogni asse: **forze** (2–3), **criticità** (con dove si vedono:
   tavola, vista), **domande**, **priorità** (alta/media/bassa).
4. Sintesi: le tre azioni che migliorerebbero di più il progetto.
5. Se esiste una critica precedente: cosa è stato risolto, cosa no, cosa è nuovo.
6. Salva `docs/critiche/AAAA-MM-GG-v<x>.md` e aggiorna l'indice.

## Regole

- Ogni criticità indica dove si vede.
- Niente aggettivi senza argomento ("debole", "interessante").
- Si critica il progetto rispetto ai suoi obiettivi, non a un gusto.

## Errori da evitare

- Una lista di difetti senza priorità.
- Confondere critica e verifica normativa.
