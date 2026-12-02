---
name: riconciliazione-budget
description: "Chiude la distanza tra programma e budget: stima parametrica per parti d'opera con costi unitari forniti dall'utente (prezzari regionali, dati storici dello studio, stime del computista), costruzione del quadro economico (lavori, oneri della sicurezza, somme a disposizione, spese tecniche, IVA, imprevisti), confronto con il budget e scenari di riduzione che dicono cosa si toglie e quanto vale. Usare per \"il progetto costa troppo\", \"budget e programma\", \"quadro economico\", \"riduzione di superficie\", \"stima parametrica\", \"cosa tagliamo\". Non inventa costi unitari."
license: MIT
metadata:
  titolo: "Riconciliazione budget"
  sintesi: "Chiudi il divario tra programma e budget e dai un prezzo a ciò che si taglia"
  area: "progettazione"
  tag: "Costi, Programma, Fattibilità"
  sostituisce: "budget-reconciliation"
---

# Riconciliazione budget

Quando programma e budget non tornano, la discussione deve essere su cosa si
toglie e quanto vale, non su percentuali di sconto generiche.

## Ambito e limiti — leggere prima

**Cosa fa.** Stima parametrica per macro-voci con costi unitari forniti,
costruisce il quadro economico, calcola lo scarto e propone scenari quantificati.
**Non fa** il computo metrico (vedi `computo-metrico-builder`), non fornisce
costi unitari, non sostituisce il computista.

## Procedura

1. **Budget.** Importo, cosa comprende (solo lavori? IVA? spese tecniche?).
   Per lavori pubblici, struttura del quadro economico secondo l'allegato al
   codice dei contratti indicato dall'utente.
2. **Programma** in superfici per tipologia (nuovo, ristrutturazione pesante,
   leggera, esterni, interrati).
3. **Costi unitari** per tipologia con fonte e data (prezzario, interventi
   analoghi dello studio, stima dell'impresa); aggiornamento all'oggi se
   indicato.
4. **Quadro economico.** Lavori, oneri sicurezza, imprevisti, spese tecniche,
   allacci, IVA, altre somme.
5. **Scarto** e **scenari**: riduzione di superficie, cambio di standard, fasi,
   lotti, alternative tecniche. Per ognuno: risparmio stimato, effetto sul
   programma, rischio.

| Scenario | Cosa cambia | Risparmio | Effetto su programma | Rischio | Decisione richiesta a |
|---|---|---|---|---|---|

## Regole

- Ogni costo unitario ha fonte e data.
- Si confrontano sempre importi omogenei (con/senza IVA, con/senza spese).

## Errori da evitare

- Ridurre gli imprevisti per far tornare il quadro.
- Dimenticare allacci, bonifiche, demolizioni, arredi.
