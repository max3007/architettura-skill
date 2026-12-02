---
name: progetto-parcheggi
description: "Imposta un parcheggio o un'autorimessa a partire da stallo, corsia di manovra e rampa: moduli di parcheggio, raggi di sterzata, pendenze delle rampe, posti riservati alle persone con disabilità, rapporto con la dotazione richiesta (L. 122/1989, standard urbanistici, NTA del piano) e con la regola antincendio delle autorimesse (Codice di prevenzione incendi, RTV V.6). Usare per \"layout parcheggio\", \"autorimessa interrata\", \"quanti posti auto\", \"rampa garage\", \"corsia di manovra\", \"box auto\". Le dimensioni minime e le dotazioni le fornisce l'utente; la skill fa la geometria e i conteggi."
license: MIT
metadata:
  titolo: "Progetto parcheggi"
  sintesi: "Organizza stalli, corsie e rampe e conta i posti rispetto alla dotazione"
  area: "normativa"
  tag: "Progettazione, Urbanistica, Antincendio"
  sostituisce: "design-parking-layout"
---

# Progetto parcheggi

Un piano parcheggi si decide nel modulo: stallo + corsia + stallo. Se il modulo
non entra tra i pilastri, nessuna disposizione successiva lo salva. La skill parte
da lì, poi conta e verifica rampe e posti riservati.

## Ambito e limiti — leggere prima

**Cosa fa.** Prova disposizioni (a 90°, a spina di pesce, in linea) nel lotto o
nel piano interrato, calcola il numero di posti, verifica corsie, rampe e posti
riservati contro i limiti forniti, confronta il totale con la dotazione richiesta.

**Cosa non fa.** Non fornisce dimensioni minime, pendenze né dotazioni; non
calcola la dotazione dagli indici urbanistici senza il testo delle NTA (vedi
`/verifica-parcheggi`); non progetta la ventilazione dell'autorimessa.

## Procedura

1. **Fonti.** Dotazione richiesta (pertinenziale ex L. 122/89, standard pubblici,
   NTA, regolamento edilizio, norme commerciali regionali), regola antincendio se
   l'autorimessa è attività soggetta, dimensioni minime di stalli, corsie e rampe
   dal regolamento comunale o dalla RTV. Chiedi limiti e testo.
2. **Geometria disponibile.** Contorno, maglia strutturale, quote, accessi
   dalla strada, eventuali vincoli (alberi, sottoservizi, confini).
3. **Modulo.** Per ogni disposizione: larghezza modulo = 2 × profondità stallo +
   corsia. Confronta con l'interasse dei pilastri; indica stalli persi per
   pilastri, rampe, vani scala, locali tecnici.
4. **Rampe.** Dislivello, sviluppo, pendenza risultante, raccordi, larghezza, senso
   unico o doppio; confronto con i limiti forniti.
5. **Posti riservati.** Numero (dalla regola fornita), posizione vicino agli
   accessi pedonali e agli ascensori, dimensioni.
6. **Report.** Tabella delle opzioni con posti totali, posti riservati, verifica
   di modulo, corsie e rampe, scarto rispetto alla dotazione.

| Opzione | Disposizione | Posti | Riservati | Dotazione richiesta | Scarto | Note |
|---|---|---|---|---|---|---|

## Regole

- La dotazione richiesta si dichiara con fonte e metodo di calcolo (m²/m³, posti
  per unità, per superficie di vendita).
- Ogni stallo conteggiato deve essere raggiungibile con la manovra prevista.
- Superficie di parcheggio e numero di posti sono due verifiche diverse: se la
  fonte chiede la superficie, calcolala separatamente includendo solo ciò che la
  fonte ammette.

## Errori da evitare

- Contare stalli dietro un pilastro che impedisce l'apertura della portiera.
- Calcolare la pendenza della rampa senza i raccordi di inizio e fine.
- Ignorare che l'autorimessa interrata è attività soggetta a controllo VVF oltre
  una certa superficie (verifica nell'allegato I al DPR 151/2011).

## Dove cercare (senza valori)

L. 122/1989 (art. 41-sexies L. 1150/1942); DM 1444/1968 per gli standard; NTA del
piano comunale; regolamento edilizio; Codice di prevenzione incendi RTV V.6;
DM 236/1989 per i posti riservati.
