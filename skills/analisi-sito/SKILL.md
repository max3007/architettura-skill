---
name: analisi-sito
description: "Legge un sito per ciò che decide prima che si disegni: morfologia e pendenze, orientamento e soleggiamento, venti e microclima, rumore, viste, accessi e mobilità, servizi e sottoservizi, vegetazione, acqua e rischio idraulico (PAI/PGRA), geologia e sismica, vincoli e fasce di rispetto, contesto edilizio e storico, regole urbanistiche. Usare per \"analisi del sito\", \"analisi del lotto\", \"inquadramento\", \"site analysis\", \"cosa dice il luogo\". Per ogni tema dice cosa si sa, da quale fonte, cosa implica per il progetto e cosa manca."
license: MIT
metadata:
  titolo: "Analisi sito"
  sintesi: "Cosa decide il sito prima che si disegni"
  area: "progettazione"
  tag: "Contesto, Fattibilità, Progetto preliminare"
  sostituisce: "site-analysis"
---

# Analisi sito

L'analisi del sito è utile quando si trasforma in decisioni: dove entrare, dove
costruire, cosa lasciare libero, cosa evitare.

## Temi

| Tema | Fonti tipiche |
|---|---|
| Morfologia, quote, pendenze | rilievo, CTR, DTM regionale |
| Sole e ombre | `studio-ombre` |
| Vento, microclima | dati climatici (UNI 10349 o stazioni ARPA) |
| Rumore | classificazione acustica comunale, sopralluogo |
| Viste | `analisi-viste` |
| Accessi e mobilità | `accessibilita-lotto` |
| Sottoservizi | enti gestori |
| Vegetazione | rilievo, regolamento del verde |
| Acqua e rischio idraulico | PAI, PGRA, `/cerca-pericolosita-idraulica` |
| Geologia e sismica | `revisione-relazione-geologica`, `parametri-sismici` |
| Vincoli e rispetti | `vincoli-paesaggistici`, `sintesi-urbanistica` |
| Contesto edilizio e storico | cartografia storica, catasto storico, sopralluogo |

## Procedura

1. Per ogni tema: cosa si sa, fonte e data, implicazione per il progetto, cosa
   manca e chi lo può fornire.
2. **Sintesi**: le cinque condizioni che più condizionano il progetto, con una
   mappa descritta (zone favorevoli, sfavorevoli, da preservare).
3. **Indagini** da avviare subito (es. geologica, rilievo arboreo).

## Errori da evitare

- Un catalogo di mappe senza conclusioni.
