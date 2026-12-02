---
name: abachi-builder
description: "Costruisce un abaco (porte, serramenti, finiture dei locali, locali con superfici e requisiti, sanitari, apparecchi illuminanti) che regga il confronto con i disegni: codici univoci coerenti con le piante, colonne necessarie a chi deve fare il prezzo e a chi deve verificare (dimensioni nette, verso, classe EI e ferramenta antipanico, prestazioni acustiche e termiche, accessibilità, finiture), regole di compilazione, controllo incrociato con piante e capitolato. Usare per \"crea l'abaco porte\", \"abaco serramenti\", \"tabella finiture\", \"room data sheet\", \"abaco locali\". Produce CSV/Markdown e l'elenco delle discordanze con le piante."
license: MIT
metadata:
  titolo: "Abachi builder"
  sintesi: "Un abaco di porte, serramenti o finiture che resiste al confronto con i disegni"
  area: "cantiere"
  tag: "Elaborati, Capitolati, Computo"
  sostituisce: "schedule-builder"
---

# Abachi builder

Un abaco serve se ogni codice in pianta ha una riga e ogni riga ha un codice in
pianta, e se contiene ciò che serve per prezzare e verificare.

## Procedura

1. **Tipo** di abaco e destinatari (computista, serramentista, professionista
   antincendio, verificatore).
2. **Colonne** per tipo (per le porte: codice, locale da/a, luce netta L×H,
   tipo, verso, materiale, telaio, EI e accessori obbligatori, maniglione
   antipanico, Rw, accessibilità, ferramenta, finitura, note).
3. **Codifica** univoca e regole (tipo + progressivo, o per locale).
4. **Compilazione** dalle piante e dalle verifiche (`compartimentazione`,
   `progetto-esodo`, `relazione-legge-10`).
5. **Controllo incrociato**: codici in pianta senza riga, righe senza codice,
   dimensioni diverse, classi EI non coerenti con i compartimenti.
6. **Output** CSV e Markdown; voci di capitolato collegate.

## Errori da evitare

- Abaco aggiornato e piante no (o viceversa) dopo una revisione.
