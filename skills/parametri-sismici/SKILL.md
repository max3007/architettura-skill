---
name: parametri-sismici
description: "Registra i parametri di pericolosità sismica di un sito secondo le NTC 2018 e da dove viene ciascuno: vita nominale VN, classe d'uso e CU, periodo di riferimento VR, TR per SLO/SLD/SLV/SLC, ag, F0 e Tc* interpolati dai quattro nodi del reticolo di riferimento forniti dall'utente, categoria di sottosuolo e topografica con SS, CC, ST. Usare per \"parametri sismici\", \"spettro di progetto\", \"ag del sito\", \"zona sismica\", \"reticolo NTC\", \"categoria di sottosuolo\". Include uno script che fa i calcoli dell'Allegato A; non contiene la tabella dei nodi né la classificazione sismica comunale, che l'utente fornisce con la fonte. Non sostituisce lo strutturista né la relazione geologica."
license: MIT
metadata:
  titolo: "Parametri sismici"
  sintesi: "Parametri NTC 2018 del sito dai nodi del reticolo, con la fonte di ognuno"
  area: "normativa"
  tag: "Sismica, Strutture, Progetto preliminare"
  sostituisce: "seismic-lookup"
---

# Parametri sismici

L'originale interrogava un servizio web americano. In Italia la pericolosità di
base è definita su un reticolo di nodi (NTC, Allegati A e B) e il valore nel sito
si ottiene per interpolazione: un calcolo semplice, che però va fatto con i nodi
giusti e documentato.

## Ambito e limiti — leggere prima

**Cosa fa.** Raccoglie VN, classe d'uso, coordinate, i valori dei 4 nodi che
circondano il sito e le categorie di sottosuolo e topografica; esegue
`scripts/parametri_sismici.py` e scrive una scheda in `docs/sismica/` con ogni
valore e la sua provenienza.

**Cosa non fa.** Non scarica la tabella dei nodi; non stabilisce la categoria di
sottosuolo (la dà la relazione geologica/geotecnica con prove, es. Vs,eq); non
sceglie VN o classe d'uso (decisione del progettista e del committente); non
fa analisi di risposta sismica locale; non costruisce lo spettro completo né
il fattore di comportamento.

## Procedura

1. **Dati del progetto.** Coordinate del sito in WGS84 o ED50 (le coordinate
   dell'Allegato B sono in ED50: dichiara quale sistema usi e se hai
   convertito), VN, classe d'uso con motivazione. Zona sismica comunale e regime
   autorizzativo regionale (autorizzazione o deposito) con la fonte.
2. **Nodi.** Chiedi un CSV `ID,LAT,LON,TR,ag,F0,Tc` con i 4 nodi del reticolo che
   contengono il sito e l'unità di ag (nella tabella di riferimento ag è in g/10).
   Verifica che il sito cada dentro la maglia: se un nodo è molto più distante
   degli altri, segnalalo.
3. **Calcolo.**
   `python3 scripts/parametri_sismici.py --nodi nodi.csv --lat <lat> --lon <lon> --vn 50 --classe-uso II --ag-unita g/10 --sottosuolo C --topografica T1`
   Lo script applica le costanti indicate nella sua intestazione: confrontale con
   il testo vigente prima di usare i risultati e dichiaralo nella scheda.
4. **Scheda** `docs/sismica/<sito>.md`:

| Parametro | Valore | Fonte |
|---|---|---|
| Coordinate e datum | | utente |
| Zona sismica comunale | | delibera regionale (citare) |
| VN, classe d'uso, CU, VR | | progettista / NTC 2.4 |
| Nodi del reticolo | ID e distanze | Allegato B (file fornito) |
| ag, F0, Tc* per SLO/SLD/SLV/SLC | | calcolo Allegato A |
| Categoria di sottosuolo | | relazione geologica (pagina) |
| Categoria topografica | | relazione / rilievo |
| SS, CC, ST | | NTC Tab. 3.2.IV-V |

5. **Avvertenze.** Riporta le estrapolazioni segnalate dallo script, e ricorda che
   la categoria di sottosuolo semplificata non è ammessa in alcuni casi
   (suoli suscettibili di liquefazione, categorie non riconducibili).

## Regole

- Ogni valore ha la sua fonte; i nodi si citano per ID.
- Il datum delle coordinate si dichiara sempre.
- La scheda si aggiorna quando arriva la relazione geologica definitiva.

## Errori da evitare

- Usare ag in g/10 come se fosse in g.
- Prendere i nodi più vicini invece dei 4 vertici della maglia che contiene il sito.
- Confondere la zona sismica amministrativa con la pericolosità di progetto.

## Risorse

- `scripts/parametri_sismici.py` — calcolo VR, TR, interpolazione e coefficienti.
- `assets/nodi-esempio-valori-fittizi.csv` — formato del CSV, **valori fittizi**.
