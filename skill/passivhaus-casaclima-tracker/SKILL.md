---
name: passivhaus-casaclima-tracker
description: "Traccia la prestazione modellata di un edificio rispetto ai criteri di certificazione scelti: Passivhaus del Passive House Institute (Classic, Plus, Premium, EnerPHit) calcolati con PHPP, CasaClima/KlimaHaus (classi Gold, A, B, Nature, R) calcolati con ProCasaClima, nZEB nazionale. I criteri e le soglie li fornisce l'utente dal documento ufficiale della versione in uso; lo script confronta valori e limiti (fabbisogni di riscaldamento e raffrescamento, carico termico, tenuta all'aria n50, energia primaria rinnovabile, frequenza di surriscaldamento, efficienza complessiva) e segnala margini e criteri non verificati. Usare per \"Passivhaus\", \"CasaClima\", \"PHPP\", \"KlimaHaus\", \"criteri di certificazione\", \"siamo dentro i limiti?\"."
license: MIT
metadata:
  titolo: "Passivhaus e CasaClima tracker"
  sintesi: "Prestazioni modellate contro i criteri del protocollo scelto"
  area: "involucro-energia"
  tag: "Energia, Certificazioni, Sostenibilità"
  sostituisce: "passive-house-tracker"
---

# Passivhaus e CasaClima tracker

In Italia convivono Passivhaus (PHI) e CasaClima, diffuso ben oltre l'Alto
Adige. I criteri cambiano con versione e classe: qui li fornisci tu dal
documento ufficiale e il tracker tiene il confronto a ogni iterazione del modello.

## Procedura

1. **Protocollo, versione, classe** e documento dei criteri (con data).
2. **Criteri**: copia `assets/criteri-modello.csv` in `docs/certificazione/`
   e inserisci per ogni criterio limite, verso (max/min), unità e fonte.
3. **Valori** dal modello (PHPP, ProCasaClima, software certificato) con
   versione del file e data.
4. **Confronto**: `python3 scripts/confronta_criteri.py docs/certificazione/criteri.csv --tolleranza 0.05`
5. **Riepilogo**: criteri non conformi o al limite, cosa li muove (ponti termici,
   ombreggiamenti, tenuta all'aria, impianti), storico delle iterazioni.
6. **Cantiere**: collega il criterio di tenuta all'aria a `tenuta-aria-tracker`.

## Regole

- Ogni valore porta la versione del file di calcolo.
- Un criterio "conforme al limite" va trattato come rischio.

## Risorse

- `scripts/confronta_criteri.py` — confronto valore/limite (nessun criterio incluso).
- `assets/criteri-modello.csv` — intestazione.
