---
name: revisione-rilievo
description: "Legge un rilievo (topografico, plano-altimetrico, architettonico, laser scanner, catastale, di confine) per ciò che non dice prima di progettarci sopra: sistema di riferimento e caposaldo, data e metodo, precisione dichiarata, limiti dell'area rilevata, elementi non rilevati (sottoservizi, alberi con chioma, quote dei vicini, falde), confini rilevati o desunti da mappa catastale, differenze con mappa e titoli. Usare per \"controlla il rilievo\", \"rilievo topografico\", \"confini\", \"posso progettare su questo rilievo?\", \"riconfinamento\". Restituisce un elenco di lacune e un elenco di verifiche da chiedere al topografo."
license: MIT
metadata:
  titolo: "Revisione rilievo"
  sintesi: "Leggi un rilievo per ciò che non dice, prima di progettarci sopra"
  area: "normativa"
  tag: "Esistente, Lettura documenti, Fattibilità"
  sostituisce: "survey-review"
---

# Revisione rilievo

Un rilievo sembra sempre completo. Le lacune emergono quando la fondazione
incontra una tubazione o il confine risulta spostato di un metro. Meglio
cercarle prima.

## Ambito e limiti — leggere prima

**Cosa fa.** Verifica la presenza delle informazioni che un progetto richiede e
segnala quelle mancanti, ambigue o derivate.

**Cosa non fa.** Non verifica le misure sul terreno; non stabilisce i confini
(competenza del tecnico abilitato, eventualmente con riconfinamento ex
procedura catastale); non sostituisce il topografo.

## Procedura

1. **Metadati.** Autore, data, strumento e metodo, sistema di coordinate e
   quote (locale, catastale, Gauss-Boaga, UTM-RDN2008), caposaldo e sua
   materializzazione, precisione.
2. **Estensione.** Area rilevata contro area necessaria (fino a strade, edifici
   vicini, alberi in confine).
3. **Contenuto.** Checklist: confini (rilevati o sovrapposti dalla mappa?),
   fabbricati vicini con aperture e altezze, alberi con specie e diametro,
   recinzioni, accessi, quote del terreno e delle strade, chiusini e
   sottoservizi (rilevati o da cartografia degli enti?), linee elettriche,
   servitù visibili.
4. **Confronti.** Mappa catastale, estratti dei titoli, CDU: differenze di forma
   e superficie.
5. **Esito.**

| Tema | Presente | Fonte del dato | Affidabilità | Effetto sul progetto | Azione |
|---|---|---|---|---|---|

## Regole

- Confine rilevato e confine desunto si distinguono sempre.
- Superficie catastale e rilevata si riportano entrambe.

## Errori da evitare

- Usare un rilievo con quote locali insieme a tavole delle urbanizzazioni in
  quote assolute.
- Fidarsi dei sottoservizi "da cartografia" per gli scavi.
