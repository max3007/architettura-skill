---
name: calcolo-compenso
description: "Stima il compenso di un incarico di progettazione e direzione lavori in più modi e lo ripartisce per fase: metodo del DM 17/06/2016 (CP = V×G×Q×P con P = 0,03 + 10/V^0,4 e spese ex art. 5) con script incluso, G e Q letti dall'utente nelle tavole Z-1 e Z-2; confronto con stima a tempo (ore × costo orario per figura), percentuale sul costo di costruzione e riferimenti di mercato forniti; verifica rispetto all'equo compenso (L. 49/2023) e, nei lavori pubblici, al calcolo della base d'asta per i servizi di ingegneria e architettura. Usare per \"calcolo parcella\", \"compenso DM 17/06/2016\", \"decreto parametri\", \"quanto chiedere\", \"preventivo d'onorario\", \"equo compenso\", \"base d'asta servizi tecnici\". Scrive la stima in docs/compensi/."
license: MIT
metadata:
  titolo: "Calcolo compenso"
  sintesi: "Stima il compenso con il DM 17/06/2016 e altri metodi, ripartito per fase"
  area: "studio"
  tag: "Compensi, Studio, Lavori pubblici"
  sostituisce: "fee-estimator"
---

# Calcolo compenso

In Italia il DM 17/06/2016 è il riferimento obbligatorio per le basi d'asta dei
servizi tecnici pubblici e, con la legge sull'equo compenso, un parametro anche
verso committenti forti. Il calcolo è semplice; gli errori stanno nella scelta
delle categorie, del valore delle opere e delle prestazioni.

## Ambito e limiti — leggere prima

**Cosa fa.** Costruisce il JSON delle opere (ID opera, V, G) e delle prestazioni
(Q) con i valori che leggi nel DM, esegue `scripts/compenso_dm2016.py`, confronta
con altri metodi e ripartisce per fase.

**Cosa non fa.** Non contiene le tavole Z-1 e Z-2 (G e Q): li fornisci tu,
citando la riga; non decide le prestazioni da includere; non sostituisce il
preventivo scritto obbligatorio (L. 124/2017) né il disciplinare.

## Procedura

1. **Incarico**: prestazioni richieste per fase (PFTE, esecutivo, DL, CSP/CSE,
   pratiche, collaudi, rilievi), opere e importi stimati per categoria.
2. **Categorie**: ID opera (es. edilizia, strutture, impianti) e G dalla tavola
   Z-1 con riga citata; V per categoria (importo lavori stimato, con fonte).
3. **Prestazioni**: codici e Q dalla tavola Z-2 con riga citata.
4. **Calcolo**: `python3 scripts/compenso_dm2016.py docs/compensi/<incarico>.json`
   (formato in `assets/compenso-esempio-valori-fittizi.json`).
5. **Altri metodi**: ore stimate per fase e figura × costo orario dello studio;
   percentuale sul costo di costruzione; riferimenti di mercato forniti.
6. **Confronto e ripartizione** per fase (percentuali concordate), acconti.
7. **Output**: tabella dei metodi, compenso proposto, ripartizione, ipotesi;
   contributo previdenziale e IVA indicati a parte.

## Regole

- Ogni G e Q cita la riga della tavola del DM.
- Le spese sono una misura massima, non automatica.

## Risorse

- `scripts/compenso_dm2016.py` — calcolo CP e spese (nessun G o Q incluso).
- `assets/compenso-esempio-valori-fittizi.json` — formato, **valori fittizi**.
