---
name: bagno-accessibile
description: "Progetta o verifica un servizio igienico accessibile (DM 236/1989 punti 4.1.6 e 8.1.6, DPR 503/1996 per edifici pubblici, regolamenti regionali e comunali) partendo dagli spazi di manovra e di accostamento che si sovrappongono, non da una lista di apparecchi. Usare per \"bagno disabili\", \"bagno accessibile\", \"servizio igienico accessibile\", \"bagno visitabile\", \"spazio di rotazione\", \"accostamento laterale al wc\". Restituisce una pianta quotata descritta, la verifica di ogni spazio con il limite fornito dall'utente e i conflitti tra porta, apparecchi e ausili. Non fornisce le misure da memoria."
license: MIT
metadata:
  titolo: "Bagno accessibile"
  sintesi: "Disegna un bagno accessibile dagli spazi di manovra che si sovrappongono"
  area: "normativa"
  tag: "Accessibilità, Progettazione"
  sostituisce: "design-accessible-restroom"
---

# Bagno accessibile

Un bagno accessibile fallisce quasi sempre per una sovrapposizione: la porta che
apre nello spazio di rotazione, il lavabo che occupa l'accostamento al wc, il
maniglione sul lato sbagliato. Si progetta dagli spazi liberi, poi si mettono gli
apparecchi.

## Ambito e limiti — leggere prima

**Cosa fa.** Dalle dimensioni del locale e dalla posizione della porta, colloca
spazio di rotazione, spazi di accostamento (wc, lavabo, doccia/vasca, bidet se
previsto) e verifica ognuno contro il limite che fornisci. Segnala le
sovrapposizioni ammesse dalla fonte e quelle no.

**Cosa non fa.** Non fornisce misure; non decide il livello di prestazione
richiesto (accessibilità, visitabilità, adattabilità); non verifica il percorso
fino al bagno (vedi `barriere-architettoniche-tracker`).

## Procedura

1. **Livello richiesto.** Edificio privato (L. 13/1989, DM 236/89), pubblico o
   aperto al pubblico (DPR 503/96), luogo di lavoro, struttura ricettiva o
   sanitaria con norme regionali. Quale livello: accessibile, visitabile,
   adattabile? Chiedi le fonti e i limiti, o il testo da incollare.
2. **Locale.** Dimensioni nette interne, posizione e larghezza della porta, verso
   di apertura (preferenze della fonte per porte scorrevoli o verso l'esterno),
   posizione degli scarichi esistenti.
3. **Spazi liberi prima degli apparecchi.** Colloca lo spazio di rotazione; poi
   lo spazio di accostamento laterale e frontale al wc, frontale al lavabo,
   l'area della doccia a pavimento. Indica quali si sovrappongono.
4. **Apparecchi e ausili.** Wc (distanza asse-parete, altezza), lavabo (tipo
   senza colonna, altezza bordo), maniglioni e corrimano, campanello d'allarme,
   specchio, rubinetteria a leva, doccia con sedile.
5. **Verifica.**

| Elemento | Valore di progetto | Limite | Fonte e punto | Esito |
|---|---|---|---|---|

6. **Conflitti.** Elenco delle sovrapposizioni non ammesse e proposta di
   correzione (spostare la porta, ruotare il wc, cambiare verso), con l'effetto
   sugli spazi.

## Regole

- Misure sempre nette a finiture eseguite (rivestimenti compresi).
- La porta aperta non deve invadere spazi che la fonte richiede liberi.
- Ogni misura riporta la fonte; senza fonte la riga è non verificata.

## Errori da evitare

- Contare lo spazio sotto il lavabo come spazio di manovra senza che la fonte lo
  consenta.
- Mettere il maniglione ribaltabile sul lato dell'accostamento fisso.
- Dimenticare il campanello di emergenza e la sua posizione raggiungibile da terra.

## Dove cercare (senza valori)

DM 236/1989, punti 4.1.6 (servizi igienici) e 8.1.6 (specifiche), 8.0.2 (spazi di
manovra); DPR 503/1996; leggi regionali sulle barriere architettoniche; per
luoghi di lavoro D.Lgs. 81/2008 Allegato IV.
