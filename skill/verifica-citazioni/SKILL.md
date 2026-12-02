---
name: verifica-citazioni
description: "Controlla se una citazione normativa ricevuta (in una relazione, un parere, una mail, una risposta di un'AI) è reale, corretta e vigente: estremi dell'atto, numero di articolo e comma, testo citato rispetto alla fonte ufficiale, modifiche e abrogazioni successive, recepimenti regionali e comunali. Usare per \"questa norma esiste?\", \"è ancora in vigore?\", \"controlla le citazioni\", \"verifica il riferimento\", \"l'articolo dice davvero questo?\". Indica come verificare su Normattiva, Gazzetta Ufficiale, BUR regionali e siti istituzionali e confronta il testo che l'utente recupera; non conferma una citazione a memoria."
license: MIT
metadata:
  titolo: "Verifica citazioni"
  sintesi: "Controlla che una citazione normativa sia reale, esatta e vigente"
  area: "normativa"
  tag: "Verifica, Lettura documenti"
  sostituisce: "cite-check"
---

# Verifica citazioni

Le citazioni sbagliate sono comuni: articoli rinumerati, decreti abrogati, commi
che non esistono, testi parafrasati come se fossero originali, e oggi anche
riferimenti inventati da strumenti automatici. Questa skill verifica ogni
citazione contro la fonte ufficiale.

## Ambito e limiti — leggere prima

**Cosa fa.** Estrae le citazioni da un documento, per ognuna indica dove
verificarla, confronta il testo ufficiale fornito o recuperato con autorizzazione
dell'utente, e assegna un esito.

**Cosa non fa.** Non conferma a memoria; non valuta l'interpretazione della
norma; non verifica norme tecniche UNI/CEI a pagamento senza il testo.

## Procedura

1. **Estrazione.** Tabella delle citazioni: atto (tipo, numero, data), articolo,
   comma, testo attribuito, pagina del documento.
2. **Fonti.** Per norme statali: Normattiva (testo vigente e multivigente),
   Gazzetta Ufficiale. Regionali: BUR e banche dati regionali. Comunali: albo
   pretorio, sito del Comune. Prevenzione incendi: sito VVF. Indica la fonte per
   ogni citazione; recupera il testo solo con autorizzazione esplicita.
3. **Confronto.** Estremi corretti? Articolo esistente? Testo coincidente
   (letterale/parafrasi/difforme)? Vigente alla data rilevante? Modificato da?
4. **Esito.**

| # | Citazione | Esistente | Estremi corretti | Testo | Vigenza alla data | Esito |
|---|---|---|---|---|---|---|

   Esiti: `corretta`, `imprecisa`, `superata`, `inesistente`, `non verificata`.

## Regole

- La data rilevante si fissa all'inizio (data del documento o di presentazione).
- Una citazione senza testo ufficiale confrontato resta `non verificata`.

## Errori da evitare

- Verificare sul testo vigente oggi una relazione del 2019.
- Considerare corretta una citazione perché "suona giusta".
