---
name: lettura-relazione-asseverata
description: "Legge la relazione tecnica asseverata, il quadro normativo o la relazione antincendio scritta da altri (progettista precedente, consulente, venditore) per trovare cosa ha assunto senza dimostrarlo: superfici non calcolate, definizioni non dichiarate, stato legittimo dato per scontato, limiti senza fonte, numeri che non coincidono con le tavole, verifiche omesse. Usare per \"controlla questa relazione\", \"rileggi la relazione asseverata\", \"due diligence sul progetto\", \"subentro nell'incarico\", \"cosa non torna in questa relazione\". Restituisce un elenco di assunzioni non dimostrate e di incoerenze, con pagina e tavola."
license: MIT
metadata:
  titolo: "Lettura relazione asseverata"
  sintesi: "Trova cosa ha assunto, senza mostrarlo, la relazione di qualcun altro"
  area: "normativa"
  tag: "Lettura documenti, Revisione, Due diligence"
  sostituisce: "code-analysis-reader"
---

# Lettura relazione asseverata

Quando si subentra in un incarico o si acquista un immobile con un progetto
approvato, la relazione altrui diventa un rischio proprio. Questa skill non
rifà i calcoli: trova dove la relazione afferma senza dimostrare.

## Ambito e limiti — leggere prima

**Cosa fa.** Legge relazione e tavole fornite, estrae ogni affermazione
verificabile, ne cerca la dimostrazione nel documento e la coerenza con le
tavole, e classifica le lacune.

**Cosa non fa.** Non giudica la conformità del progetto; non rifà il progetto;
non attribuisce responsabilità.

## Procedura

1. **Inventario.** Documenti forniti con data e revisione; documenti citati ma
   non forniti.
2. **Affermazioni.** Estrai ogni affermazione del tipo "è conforme", "rientra",
   "non è soggetto", "il volume è", "le distanze sono rispettate".
3. **Dimostrazione.** Per ognuna: calcolo presente? fonte citata (norma e
   articolo, edizione)? definizione dichiarata? coerente con le tavole?
4. **Classificazione.**

| # | Affermazione | Pagina | Dimostrata? | Fonte citata? | Coerente con tavole? | Tipo di lacuna | Gravità |
|---|---|---|---|---|---|---|---|

   Tipi: `calcolo assente`, `fonte assente`, `definizione non dichiarata`,
   `numero discordante`, `stato legittimo presunto`, `norma superata`,
   `verifica omessa`.
5. **Sintesi.** Le cinque lacune che possono costare di più (sospensione,
   diniego, contestazione), e le domande da porre all'autore.

## Regole

- Si cita la pagina; si riporta la frase testualmente.
- "Non dimostrato" non significa "falso": scriverlo.
- Le norme superate si segnalano con la data del documento: forse erano vigenti.

## Errori da evitare

- Rifare tutto il progetto invece di leggere la relazione.
- Fidarsi delle tabelle riassuntive senza controllare una tavola a campione.
