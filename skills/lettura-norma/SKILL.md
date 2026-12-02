---
name: lettura-norma
description: "Trasforma un articolo di legge, decreto, regolamento o regola tecnica italiana (testo incollato o file) nell'elenco dei requisiti che contiene davvero: obblighi, divieti, condizioni, eccezioni, rinvii e definizioni, ognuno con comma e lettera. Usare per \"cosa dice questo articolo\", \"scomponi la norma\", \"quali obblighi contiene\", \"leggi il DPR 380 art. …\", \"leggi questa regola tecnica\". Segue i rinvii solo se il testo richiamato è fornito, segnala le modifiche successive da verificare su Normattiva e non integra a memoria."
license: MIT
metadata:
  titolo: "Lettura norma"
  sintesi: "Scomponi un articolo nei requisiti che contiene, comma per comma"
  area: "normativa"
  tag: "Lettura documenti, Verifica"
  sostituisce: "code-reader"
---

# Lettura norma

Un articolo lungo contiene di solito pochi requisiti veri, molte condizioni e
qualche eccezione nascosta in un rinvio. Questa skill li separa.

## Ambito e limiti — leggere prima

**Cosa fa.** Scompone il testo fornito in proposizioni normative atomiche, ne
indica il tipo e la posizione, ricostruisce le condizioni di applicazione.

**Cosa non fa.** Non integra il testo a memoria; non stabilisce la vigenza (vedi
`verifica-citazioni`); non fornisce interpretazioni giurisprudenziali se non
fornite; non dice se il tuo progetto è conforme (vedi `controllo-puntuale-norma`).

## Procedura

1. **Identificazione.** Atto, articolo, versione (testo originario o
   coordinato, data di aggiornamento della fonte). Se il testo è privo di data,
   chiedila.
2. **Scomposizione.** Tabella:

| Rif. | Tipo | Soggetto | Requisito | Condizione | Eccezione | Rinvio |
|---|---|---|---|---|---|---|

   Tipi: `obbligo`, `divieto`, `facoltà`, `definizione`, `procedura`,
   `sanzione`, `termine`, `rinvio`.
3. **Rinvii.** Elenca i testi richiamati; per quelli non forniti scrivi "non
   letto" e cosa potrebbe cambiare.
4. **Ambiguità.** Termini non definiti, congiunzioni dubbie ("e"/"o"), "di norma",
   "ove possibile": segnalale.
5. **Sintesi** in linguaggio semplice, in cinque righe al massimo, senza
   aggiungere nulla che non sia nel testo.

## Regole

- Ogni riga cita comma e lettera.
- Il testo si cita, non si parafrasa, quando il requisito contiene un numero.
- Mai colmare un rinvio non fornito.

## Errori da evitare

- Leggere il testo originario di una norma più volte modificata.
- Ignorare l'ultimo comma (spesso contiene le esclusioni).
