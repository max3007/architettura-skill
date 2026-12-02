---
name: revisione-progetto-urbanizzazioni
description: "Confronta in entrambe le direzioni il progetto delle sistemazioni esterne e delle opere di urbanizzazione (quote, livellette, reti di smaltimento acque meteoriche e nere, invarianza idraulica, allacci, viabilità e accessi, sottoservizi, verde) con il progetto architettonico: quote di imposta e soglie, accessi pedonali e carrabili, rampe, punti di recapito, pozzetti e caditoie davanti alle porte, interferenze con fondazioni e interrati. Usare per \"coordinamento opere esterne\", \"revisione urbanizzazioni\", \"tavole civili\", \"invarianza idraulica e progetto\", \"quote esterne\". Restituisce un elenco di discordanze con tavola e posizione."
license: MIT
metadata:
  titolo: "Revisione progetto urbanizzazioni"
  sintesi: "Confronta opere esterne e urbanizzazioni con il progetto architettonico"
  area: "normativa"
  tag: "Coordinamento, Revisione, Esterni"
  sostituisce: "civil-drawing-review"
---

# Revisione progetto urbanizzazioni

Il punto in cui il progetto architettonico e quello delle opere esterne si
toccano è la soglia: una quota sbagliata di cinque centimetri porta acqua dentro
l'edificio o rende inaccessibile un ingresso. Questa revisione guarda i bordi.

## Ambito e limiti — leggere prima

**Cosa fa.** Confronta quote, accessi, reti, recapiti e interferenze tra le due
serie di tavole, in entrambe le direzioni, e produce un registro di discordanze.

**Cosa non fa.** Non verifica il dimensionamento idraulico o stradale; non
sostituisce il progettista delle opere di urbanizzazione; non tratta il collaudo
delle opere da cedere al Comune.

## Procedura

1. **Documenti.** Tavole architettoniche e delle opere esterne con revisione;
   rilievo plano-altimetrico di riferimento (stesso caposaldo?).
2. **Quote.** Quota ±0,00 dichiarata in entrambi i progetti, quote delle soglie,
   pendenze dei percorsi pedonali (accessibilità), raccordi con i marciapiedi.
3. **Acqua.** Pendenze verso l'edificio, caditoie davanti agli ingressi e alle
   rampe dei box, recapito dei pluviali, vasche di laminazione e invarianza
   idraulica (regolamento regionale se esistente), quote di fondo delle reti
   rispetto agli interrati.
4. **Accessi.** Passi carrai, visibilità, accesso dei mezzi di soccorso,
   raccolta rifiuti, posti riservati.
5. **Sottoservizi e interferenze.** Reti esistenti e nuove contro fondazioni,
   alberature, scavi; allacci (acqua, gas, elettricità, fognatura, fibra) e
   posizione dei contatori.
6. **Registro.**

| # | Tema | Tavola arch. | Tavola esterna | Discordanza | Effetto | Chi risolve |
|---|---|---|---|---|---|---|

## Regole

- Prima di tutto, stesso caposaldo e stesso ±0,00: se no, tutto il resto è falso.
- Ogni discordanza è registrata sui due documenti.

## Errori da evitare

- Rampe dei box senza caditoia a monte del cancello.
- Percorsi accessibili con pendenza trasversale non verificata.
