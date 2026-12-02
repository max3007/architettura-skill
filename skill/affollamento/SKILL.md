---
name: affollamento
description: "Calcola l'affollamento di un'attività per locale e per compartimento, a partire dalle densità di affollamento o dai criteri che l'utente fornisce (Codice di prevenzione incendi, capitolo S.4, RTV, regole tecniche tradizionali, dichiarazione del titolare). Usare per \"calcolo affollamento\", \"quante persone\", \"densità di affollamento\", \"affollamento massimo\", \"occupant load\" o una tabella di superfici con destinazioni d'uso. Somma per compartimento e per piano e segnala dove l'affollamento dichiarato è inferiore a quello calcolato. Non contiene densità: ogni valore viene dall'utente. Non verifica l'esodo (vedi progetto-esodo)."
license: MIT
metadata:
  titolo: "Affollamento"
  sintesi: "Calcola l'affollamento per locale, compartimento e piano"
  area: "normativa"
  tag: "Antincendio, Calcolo"
  sostituisce: "design-occupancy-load"
---

# Affollamento

L'affollamento è il dato da cui dipende quasi tutto l'esodo, ed è quello che più
spesso si eredita senza controllarlo. Questa skill lo ricalcola locale per locale
con le densità che fornisci e lo confronta con quello dichiarato.

## Ambito e limiti — leggere prima

**Cosa fa.** Moltiplica superfici per densità (o applica il criterio fornito:
posti a sedere, posti letto, dichiarazione del responsabile dell'attività),
somma per compartimento e piano, e confronta con il valore dichiarato.

**Cosa non fa.**

- Non fornisce densità di affollamento: arrivano dalla tabella che incolli o dal
  valore che digiti con la fonte.
- Non decide quale superficie usare (lorda, utile, aperta al pubblico): la fonte
  lo stabilisce, e tu la indichi.
- Non verifica l'esodo: passa il risultato a `progetto-esodo`.
- Non stabilisce la classificazione dell'attività ai fini del DPR 151/2011.

**Cosa serve.** Elenco dei locali con superficie e destinazione, regola
applicabile, tabella delle densità o criteri, eventuale affollamento dichiarato.

## Procedura

1. **Regola e criterio.** Chiedi regola tecnica e versione, e per ciascuna
   destinazione il criterio: densità (persone/m²), numero di posti, dichiarazione
   firmata del titolare. Se la regola ammette la dichiarazione, chiedi se esiste
   e chi la firma.
2. **Tabella locali.** Per ogni locale: codice, nome, piano, compartimento,
   destinazione, superficie e tipo di superficie. Se la superficie viene da un
   abaco, chiedi la fonte.
3. **Calcolo.** Affollamento = superficie × densità, oppure il criterio fornito.
   Arrotonda come prescrive la fonte; se la fonte tace, mostra il valore esatto e
   l'intero superiore, e dillo.
4. **Somme.** Per compartimento, per piano, totale. Separa le aree che non si
   sommano (es. servizi usati dalle stesse persone) solo se la fonte lo consente:
   cita la frase.
5. **Confronto.** Affiancalo al valore dichiarato o di progetto. Segnala ogni
   compartimento dove il calcolato supera il dichiarato.

## Formato di output

| Locale | Piano | Compartimento | Destinazione | S (m²) | Tipo S | Criterio | Fonte | Persone |
|---|---|---|---|---|---|---|---|---|

Poi: totali per compartimento e piano; scostamenti dal dichiarato; righe senza
criterio (escluse dal totale ed elencate).

## Regole

- Nessuna densità da memoria. Una destinazione senza criterio non entra nel
  totale ed è elencata a parte.
- Mai mescolare destinazioni diverse nella stessa riga di calcolo.
- Ogni totale dichiara quante righe non sono state calcolate.

## Errori da evitare

- Usare la superficie lorda dove la fonte chiede quella accessibile al pubblico.
- Accettare un affollamento "di progetto" senza chiedere chi lo ha dichiarato e
  con quale atto.
- Dimenticare locali accessori che la fonte include nel calcolo.

## Dove cercare (senza valori)

Codice di prevenzione incendi, capitolo S.4 (tabella delle densità di
affollamento) e RTV dell'attività; regole tecniche tradizionali (es. scuole,
alberghi, locali di pubblico spettacolo) per le attività che le applicano.
