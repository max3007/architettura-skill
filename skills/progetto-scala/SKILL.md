---
name: progetto-scala
description: "Verifica una rampa di scale (alzata, pedata, relazione 2a+p, larghezza, numero di gradini per rampa, pianerottoli, parapetti e corrimano, altezza libera) rispetto ai limiti che l'utente fornisce dalle fonti applicabili: DM 236/1989 per le parti comuni, regolamento edilizio comunale, Codice di prevenzione incendi per le scale d'esodo, D.Lgs. 81/2008 per i luoghi di lavoro, UNI 10804/UNI EN per parapetti dove richiamate. Usare per \"verifica scala\", \"alzata e pedata\", \"dimensionare una scala\", \"scala condominiale\", \"scala d'esodo\". Calcola la geometria da dislivello e ingombro; non contiene limiti e marca come non verificata ogni voce senza fonte."
license: MIT
metadata:
  titolo: "Progetto scala"
  sintesi: "Dimensiona e verifica una rampa di scale con i limiti delle tue fonti"
  area: "normativa"
  tag: "Progettazione, Verifica, Accessibilità"
  sostituisce: "design-stair"
---

# Progetto scala

Una scala in Italia risponde a più fonti contemporaneamente: le norme sulle
barriere architettoniche per le parti comuni, il regolamento edilizio del Comune,
la prevenzione incendi se è una via d'esodo, la sicurezza sul lavoro se serve un
luogo di lavoro. Questa skill fa i conti e li tiene separati per fonte.

## Ambito e limiti — leggere prima

**Cosa fa.** Dal dislivello tra i piani finiti e dallo spazio disponibile ricava
numero di alzate, alzata e pedata, sviluppo in pianta, pianerottoli; poi
confronta ogni grandezza con il limite che fornisci, fonte per fonte.

**Cosa non fa.**

- Non contiene limiti. Nemmeno quelli "che tutti conoscono".
- Non verifica la struttura della scala né la resistenza al fuoco del vano.
- Non progetta montascale o servoscala (vedi `progetto-ascensore`).
- Non decide quali fonti si applicano: lo stabilisci tu al Passo 1.

## Procedura

### Passo 1. Destinazione e fonti

Chiedi: tipo di edificio e uso della scala (interna a unità immobiliare, parte
comune, esodo, luogo di lavoro, aperta al pubblico); fonti applicabili e loro
versione; comune per il regolamento edilizio; se la scala deve garantire anche
accessibilità/visitabilità (DM 236/89) o solo dimensioni ordinarie.

Leggi `docs/profilo-normativo.md` se esiste.

### Passo 2. Geometria

Dati: dislivello tra pavimenti finiti (attenzione a massetti e finiture),
ingombro disponibile, forma (rettilinea, a L, a U, elicoidale), larghezza netta
tra parapetto e parete o tra corrimano.

Calcolo:

- numero di alzate n = dislivello / alzata obiettivo, arrotondato; alzata reale =
  dislivello / n;
- pedata dalla relazione indicata dalla fonte (se la fonte usa 2a+p, chiedi
  l'intervallo ammesso);
- sviluppo in pianta = (n − 1 per rampa) × pedata, più pianerottoli.

Mostra sempre almeno due soluzioni (es. n e n+1 alzate).

### Passo 3. Verifica per fonte

| Grandezza | Valore | Limite | Fonte e articolo | Esito |
|---|---|---|---|---|
| Alzata | | | | |
| Pedata | | | | |
| 2a+p (o altra relazione) | | | | |
| Larghezza netta rampa | | | | |
| Gradini per rampa | | | | |
| Profondità pianerottoli | | | | |
| Altezza parapetto / corrimano | | | | |
| Aperture nel parapetto | | | | |
| Altezza libera sopra la linea dei gradini | | | | |
| Gradini a ventaglio / sporgenza del naso | | | | |

Una riga per fonte quando più fonti regolano la stessa grandezza: vince la più
restrittiva, e la tabella lo deve mostrare.

### Passo 4. Esito

Riepilogo, voci non verificate, e la soluzione geometrica che soddisfa tutte le
fonti fornite (se esiste). Chiudi: "Limiti forniti da te; geometria calcolata dal
dislivello indicato, non misurata sul disegno."

## Regole

- Dislivello sempre tra pavimenti **finiti**.
- Alzate tutte uguali nella stessa rampa: se il calcolo non lo consente, dillo.
- Non arrotondare l'alzata per farla rientrare nel limite.

## Errori da evitare

- Verificare solo il regolamento edilizio e dimenticare la regola antincendio
  di una scala che è via d'esodo.
- Misurare la larghezza al rustico invece che netta tra corrimano.
- Dimenticare la caduta nel vuoto del pozzo scala nei parapetti.

## Dove cercare (senza valori)

DM 236/1989 (punti 4.1.10 e 8.1.10 per le scale); regolamento edilizio comunale;
Codice di prevenzione incendi S.4 per le scale d'esodo; D.Lgs. 81/2008, Allegato
IV, per i luoghi di lavoro; NTC 2018 per i carichi sui parapetti.
