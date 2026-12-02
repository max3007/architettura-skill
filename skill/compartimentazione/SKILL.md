---
name: compartimentazione
description: "Segue una compartimentazione antincendio (pareti e solai EI/REI, porte, serrande, attraversamenti, giunti, facciate) dal pavimento all'intradosso del solaio e lungo tutto il perimetro, per trovare dove la resistenza al fuoco si interrompe. Usare per \"verifica compartimentazione\", \"parete REI\", \"continuità EI\", \"filtro a prova di fumo\", \"chiusura del compartimento\", \"S.3\", o con piante con i compartimenti campiti. Confronta classe richiesta (fornita dall'utente) con classe certificata di ogni elemento (rapporto di classificazione, fascicolo tecnico, certificazione) e segnala ogni punto senza documento."
license: MIT
metadata:
  titolo: "Compartimentazione"
  sintesi: "Trova dove una compartimentazione REI/EI smette di esserlo"
  area: "normativa"
  tag: "Antincendio, Revisione, Dettagli"
  sostituisce: "design-fire-barrier"
---

# Compartimentazione

Un compartimento resiste al fuoco quanto il suo punto più debole: una porta senza
classe, un attraversamento non sigillato, un controsoffitto che non arriva al
solaio, un giunto di facciata. Questa skill percorre il perimetro e chiede, per
ogni elemento, quale documento ne prova la classe.

## Ambito e limiti — leggere prima

**Cosa fa.** Elenca ogni elemento del perimetro del compartimento (pareti, solai,
porte, serrande, attraversamenti, giunti lineari, facciate, cavedi), confronta la
classe richiesta con quella documentata e produce una lista di discontinuità.

**Cosa non fa.**

- Non stabilisce la classe richiesta: viene dalla regola tecnica e dal carico
  d'incendio, che fornisci tu (vedi `/verifica-resistenza-fuoco`).
- Non calcola la resistenza al fuoco di un elemento (metodo tabellare, analitico
  o sperimentale del DM 16/2/2007): legge il documento che la attesta.
- Non sostituisce il professionista antincendio né la certificazione degli
  elementi (modelli CERT.REI, DICH.PROD previsti dalla modulistica VVF).

## Procedura

1. **Compartimenti.** Chiedi piante con i compartimenti, classe richiesta per
   ciascuno e fonte, regola tecnica applicata.
2. **Perimetro.** Percorri ogni compartimento e numera gli elementi: tratti di
   parete, solaio superiore e inferiore, porte (con chiudiporta e
   elettromagneti), serrande tagliafuoco, attraversamenti impiantistici
   (tubazioni, canali, cavi), giunti lineari parete-solaio e parete-parete,
   facciate e fasce di separazione, cavedi e vani scala/ascensore.
3. **Continuità verticale.** Per ogni parete: arriva all'intradosso del solaio
   strutturale o si ferma al controsoffitto? Se si ferma, il controsoffitto è
   classificato come membrana protettiva (con quale rapporto)?
4. **Documento per elemento.** Rapporto di classificazione (UNI EN 13501-2),
   campo di applicazione diretta/estesa, certificazione di posa. Un elemento
   posato fuori dal campo di applicazione del proprio rapporto non ha classe.
5. **Report.**

| # | Compartimento | Elemento | Posizione | Classe richiesta | Classe documentata | Documento | Esito |
|---|---|---|---|---|---|---|---|

Esiti: `continuo`, `discontinuo`, `senza documento`, `fuori campo di applicazione`.
Poi l'elenco delle discontinuità in ordine di gravità e cosa serve per chiuderle.

## Regole

- Nessun elemento è "REI" senza un documento che lo dica, per quella
  configurazione e quel supporto.
- Gli attraversamenti si contano uno per uno, non "a corpo".
- Le porte si verificano con il loro accessorio (maniglione, chiudiporta,
  elettromagnete), non solo con l'anta.

## Errori da evitare

- Trattare il controsoffitto come chiusura del compartimento senza rapporto di
  classificazione come membrana.
- Dimenticare il giunto tra parete e solaio deformabile.
- Confondere classe E, EI, EI-S, REI.

## Dove cercare (senza valori)

Codice di prevenzione incendi, capitoli S.2 e S.3; DM 16/02/2007
(classificazione di resistenza al fuoco); UNI EN 13501-2; DM 7/8/2012 e
modulistica VVF per la documentazione allegata a SCIA.
