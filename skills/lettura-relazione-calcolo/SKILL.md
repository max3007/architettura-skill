---
name: lettura-relazione-calcolo
description: "Legge una relazione di calcolo strutturale o impiantistica per i suoi dati di ingresso, non per l'aritmetica: normativa e versione, vita nominale e classe d'uso, carichi permanenti e variabili per destinazione, pacchetti di finitura assunti, carichi di impianti e partizioni, parametri sismici e geotecnici, materiali, schema statico, ipotesi su aperture e forometrie, portate impiantistiche e condizioni di progetto. Confronta ogni ingresso con il progetto architettonico attuale. Usare per \"leggi la relazione di calcolo\", \"i carichi corrispondono?\", \"la struttura sa del giardino pensile?\", \"ipotesi di calcolo\". Restituisce le discordanze tra ipotesi e progetto."
license: MIT
metadata:
  titolo: "Lettura relazione di calcolo"
  sintesi: "Leggi un calcolo per i dati di ingresso, non per l'aritmetica"
  area: "strutture-impianti"
  tag: "Strutture, Coordinamento, Lettura documenti"
  sostituisce: "calculation-reader"
---

# Lettura relazione di calcolo

L'architetto non deve rifare i calcoli. Deve sapere se il calcolo conosce il
progetto: i giardini pensili, i massetti alleggeriti, il vano per la nuova
scala, le unità esterne in copertura.

## Ambito e limiti — leggere prima

**Cosa fa.** Estrae le ipotesi di ingresso con pagina e le confronta con gli
elaborati architettonici della revisione indicata. **Non fa** verifiche di
calcolo né giudica l'adeguatezza dei metodi; non sostituisce strutturista,
collaudatore o impiantista.

## Procedura

1. **Identificazione**: autore, data, revisione, elaborati architettonici di
   riferimento dichiarati (stessa revisione di quelli attuali?).
2. **Ingressi strutturali**: norma (NTC 2018), VN, classe d'uso, categorie di
   sovraccarico per destinazione (residenza, uffici, archivi, coperture
   praticabili), permanenti non strutturali (pacchetti), carichi concentrati
   (macchine, vasche, arredi pesanti), neve, vento, sisma (parametri e fattore
   di comportamento), terreno.
3. **Ingressi impiantistici** (se relazione impianti): condizioni di progetto
   interne/esterne, affollamenti, portate, potenze.
4. **Confronto**:

| Ipotesi | Valore nella relazione | Pagina | Progetto attuale | Coerente? | Effetto |
|---|---|---|---|---|---|

5. **Forometrie e modifiche**: aperture nei solai, nuove destinazioni, cavedi,
   rimozioni di muri non presenti nel modello di calcolo.
6. **Domande** per lo strutturista o l'impiantista.

## Errori da evitare

- Cambiare la destinazione di un locale (es. ufficio → archivio) senza dirlo
  allo strutturista.
- Aggiungere un pacchetto di copertura verde dopo il calcolo.
