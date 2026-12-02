---
name: analisi-viste
description: "Studia cosa vede ogni locale e cosa lo protegge: viste di pregio e viste da schermare, introspezione dai vicini e dalla strada, distanza e angolo rispetto agli edifici di fronte, privacy di camere e bagni, vedute e luci ai sensi del codice civile, impatto visivo del progetto da punti di vista pubblici (per la relazione paesaggistica). Usare per \"analisi delle viste\", \"introspezione\", \"privacy\", \"vista sul paesaggio\", \"fotoinserimenti\", \"punti di vista per la commissione paesaggio\". Restituisce una tabella per locale e un elenco di punti di vista pubblici da documentare."
license: MIT
metadata:
  titolo: "Analisi viste"
  sintesi: "Cosa vede ogni locale, chi lo vede e come proteggerlo"
  area: "progettazione"
  tag: "Contesto, Paesaggio, Comfort"
  sostituisce: "view-analysis"
---

# Analisi viste

Le viste valgono, sul mercato e nella vita quotidiana; l'introspezione toglie
valore allo stesso modo. E la vista del progetto dall'esterno è ciò che giudica
la commissione paesaggio.

## Procedura

1. **Verso l'esterno**: per ogni locale principale, direzione, cosa si vede
   (pregio, neutro, da schermare), distanza dall'ostacolo, altezza dell'occhio.
2. **Verso l'interno**: da dove si vede dentro (strada, finestre dei vicini,
   terrazze), distanza e angolo; locali sensibili (camere, bagni).
3. **Contromisure**: orientamento, frangisole, schermature vegetali, vetri
   satinati, logge, quote dei davanzali.
4. **Codice civile**: aperture verso il vicino (vedute e luci, artt. 900-907):
   rimando a `distanze-legali`.
5. **Punti di vista pubblici** per la valutazione paesaggistica: strade,
   belvedere, percorsi, con coordinate e motivazione, per fotoinserimenti.

## Output

| Locale | Vista | Qualità | Introspezione da | Distanza | Contromisura |
|---|---|---|---|---|---|

## Errori da evitare

- Scegliere i punti di vista per i fotoinserimenti dove il progetto si vede meno.
