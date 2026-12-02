---
name: ore-commessa-tracker
description: "Confronta le ore lavorate su una commessa con il compenso per fase e con le ore a budget, per vedere lo sforamento quando è ancora piccolo: budget di ore per fase e figura derivato dal compenso e dal costo orario, ore consuntive da timesheet, avanzamento dichiarato, previsione a finire, margine, prestazioni fuori contratto che consumano ore. Usare per \"ore sulla commessa\", \"siamo in perdita su questo progetto?\", \"budget ore\", \"utilization\", \"margine di commessa\", \"timesheet\". Segnala le fasi oltre soglia e le cause probabili."
license: MIT
metadata:
  titolo: "Ore commessa tracker"
  sintesi: "Ore contro compenso per fase: vedi lo sforamento finché è piccolo"
  area: "studio"
  tag: "Studio, Compensi, Gestione"
  sostituisce: "utilization-tracker"
---

# Ore commessa tracker

Quando lo sforamento si vede in fattura è troppo tardi. Il confronto tra ore
consumate e avanzamento della fase lo mostra a metà strada.

## Procedura

1. **Budget**: compenso per fase (`calcolo-compenso`, disciplinare), costo
   orario per figura (dato dello studio), ore a budget per fase e figura.
2. **Consuntivo**: ore da timesheet per fase e figura, periodo.
3. **Avanzamento** per fase con criterio dichiarato (elaborati prodotti, non ore).
4. **Indicatori**: ore consumate / ore a budget vs avanzamento; previsione a
   finire; margine atteso.
5. **Cause**: varianti non riconosciute (`/richiesta-prestazioni-aggiuntive`),
   revisioni ripetute, riunioni, attese.
6. **Output**: tabella per fase, allarmi, azioni.

## Errori da evitare

- Stimare l'avanzamento dalle ore spese.
