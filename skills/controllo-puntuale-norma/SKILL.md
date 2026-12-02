---
name: controllo-puntuale-norma
description: "Confronta un elaborato (tavola, relazione, abaco) con il testo normativo che l'utente incolla, voce per voce: estrae i requisiti dal testo, cerca nell'elaborato il dato che risponde a ciascuno e assegna conforme, non conforme, non verificabile. Usare per \"controlla questa tavola rispetto a questo articolo\", \"verifica punto per punto\", \"compliance check\", \"è conforme al regolamento\". Lavora solo sul testo fornito, cita il punto della norma e la posizione nell'elaborato; non aggiunge requisiti non presenti nel testo."
license: MIT
metadata:
  titolo: "Controllo puntuale norma"
  sintesi: "Confronta un elaborato con il testo che incolli, voce per voce"
  area: "normativa"
  tag: "Verifica, Revisione"
  sostituisce: "compliance-check"
---

# Controllo puntuale norma

La verifica più onesta: questo testo, questo elaborato, una riga per requisito.

## Ambito e limiti — leggere prima

**Cosa fa.** Usa `lettura-norma` per estrarre i requisiti dal testo incollato,
cerca nell'elaborato la risposta a ciascuno e compila la tabella.

**Cosa non fa.** Non aggiunge requisiti da altre fonti; non misura con
precisione sui PDF (chiede la quota se il dato non è scritto); non certifica.

## Procedura

1. Ricevi testo (con atto, articolo, versione) ed elaborato (con revisione).
2. Estrai i requisiti atomici.
3. Per ciascuno: cerca il dato nell'elaborato (quota, nota, abaco, legenda).
   Se il dato non è scritto ma si può dedurre, dillo e chiedi conferma.
4. Compila:

| Rif. norma | Requisito | Dove nell'elaborato | Dato trovato | Esito | Nota |
|---|---|---|---|---|---|

   Esiti: `conforme`, `non conforme`, `non verificabile` (dato assente),
   `non applicabile` (con motivo).
5. Riepilogo e lista delle informazioni da aggiungere all'elaborato perché sia
   verificabile da chi lo istruisce.

## Regole

- Nessun requisito fuori dal testo incollato.
- "Non verificabile" è un esito utile: dice cosa manca nel disegno.

## Errori da evitare

- Dare per conforme ciò che "si vede" ma non è quotato.
- Fondere due requisiti dello stesso comma in un'unica riga.
