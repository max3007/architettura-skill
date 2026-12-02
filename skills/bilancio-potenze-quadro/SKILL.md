---
name: bilancio-potenze-quadro
description: "Somma la potenza installata di un quadro o di un'utenza dalle schede degli apparecchi e applica i coefficienti di utilizzazione e contemporaneità che l'utente fornisce, per stimare la potenza da richiedere al distributore, la taglia del contatore, lo spazio per quadri e montanti, e l'effetto sulla scelta tra gas e tutto elettrico (pompe di calore, induzione, ricarica veicoli elettrici). Usare per \"potenza impegnata\", \"bilancio delle potenze\", \"quanti kW servono\", \"tutto elettrico\", \"potenza contatore\", \"colonnine di ricarica\". Stima per decisioni architettoniche; il progetto elettrico (DM 37/2008, CEI 64-8) spetta al progettista dell'impianto."
license: MIT
metadata:
  titolo: "Bilancio potenze quadro"
  sintesi: "Potenza installata e richiesta con i tuoi coefficienti"
  area: "strutture-impianti"
  tag: "Impianti, Calcolo, Energia"
  sostituisce: "design-panel-load"
---

# Bilancio potenze quadro

La scelta "tutto elettrico" cambia la potenza da chiedere al distributore, che
può richiedere una cabina. Saperlo presto è una decisione di progetto, non un
dettaglio impiantistico.

## Procedura

1. **Utenze** con potenza nominale da scheda: illuminazione, prese, pompe di
   calore, induzione, ascensori, ventilazione, ricarica veicoli elettrici,
   apparecchiature speciali.
2. **Coefficienti** di utilizzazione e contemporaneità forniti
   dall'impiantista o dalla fonte indicata; mai inventati.
3. **Calcolo**: Pinstallata = Σ Pn; Prichiesta = Σ Pn × ku × kc (per gruppi).
4. **Conseguenze**: potenza per unità e totale, soglia oltre la quale il
   distributore richiede un locale o una cabina (da verificare con il
   distributore), spazio per quadri e montanti, gestione dei carichi.
5. **Output**: tabella per utenza e gruppo, totali, conseguenze sul progetto.

## Errori da evitare

- Sommare potenze termiche e elettriche delle pompe di calore.
