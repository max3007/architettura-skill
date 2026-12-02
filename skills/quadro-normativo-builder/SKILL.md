---
name: quadro-normativo-builder
description: "Compone il quadro normativo e dei dati di progetto da riportare nella tavola di inquadramento e nella relazione tecnica asseverata: dati catastali e urbanistici, zona e indici, verifiche di superficie, volume, altezza, distanze, parcheggi e permeabilità, classificazione antincendio, livello di accessibilità, zona sismica e classe d'uso, zona climatica e tipo di intervento energetico, vincoli. Usare per \"tabella dati di progetto\", \"quadro normativo\", \"tavola 0\", \"verifiche urbanistiche in tavola\", \"relazione asseverata\". Mostra sempre i calcoli, non solo i risultati, e cita la fonte di ogni limite."
license: MIT
metadata:
  titolo: "Quadro normativo builder"
  sintesi: "Componi la tabella dei dati e delle verifiche per tavola e relazione"
  area: "normativa"
  tag: "Titoli abilitativi, Elaborati, Verifica"
  sostituisce: "code-analysis-builder"
---

# Quadro normativo builder

L'istruttore comunale parte da qui. Se il quadro non mostra il calcolo, o un
numero non coincide con le piante, l'istruttoria si ferma con una richiesta di
integrazioni. Il quadro deve quindi mostrare l'aritmetica e coincidere con i
disegni.

## Ambito e limiti — leggere prima

**Cosa fa.** Compone blocchi standard in Markdown (pronti per la tavola o per
`genera-documenti`), ognuno con dato, limite, fonte, calcolo ed esito, leggendo
`docs/profilo-normativo.md`, `docs/urbanistica/` e le verifiche già fatte.

**Cosa non fa.** Non fornisce limiti; non calcola superfici dalle piante (le
riceve, vedi `misurazione-superfici`); non assevera.

## Blocchi

1. **Identificazione.** Comune, indirizzo, foglio e mappali, proprietà/committente,
   progettista, tipo di intervento (art. 3 DPR 380) e titolo richiesto.
2. **Urbanistica.** Zona, superficie fondiaria (catastale e rilevata), indice,
   capacità edificatoria, esistente legittimo, in progetto, residuo.
   Calcolo esteso: `S fondiaria × indice = …`.
3. **Parametri edilizi.** SL, SC, SA, volume, altezza dell'edificio, numero di
   piani, secondo le definizioni uniformi del RET recepite dal Comune.
4. **Distanze.** Tabella da `distanze-legali`.
5. **Parcheggi e permeabilità.** Dotazione richiesta, calcolo, fornita.
6. **Barriere architettoniche.** Livelli per parte e soluzioni adottate.
7. **Antincendio.** Attività soggette, categoria, regola applicata.
8. **Strutture e sismica.** Zona, classe d'uso, regime di autorizzazione/deposito.
9. **Energia.** Zona climatica, tipo di intervento, verifiche dovute.
10. **Vincoli.** Paesaggio, beni culturali, idrogeologico, fasce di rispetto.

Per ogni blocco: `Voce | Progetto | Limite | Fonte | Calcolo | Esito`.

## Procedura

1. Leggi i file di progetto esistenti; elenca i blocchi che puoi compilare e
   quelli per cui mancano dati.
2. Chiedi i dati mancanti in un unico messaggio, per blocco.
3. Componi i blocchi; ogni numero che compare in più blocchi deve essere lo
   stesso (controlla e segnala le discordanze).
4. Riporta le tavole da cui provengono superfici e altezze, con revisione.

## Regole

- Mai un risultato senza il calcolo.
- Mai un limite senza fonte; se manca, la riga resta aperta e visibile.
- Le definizioni usate (es. "SL secondo RET, definizione n. …") si scrivono.

## Errori da evitare

- Superfici del quadro diverse da quelle delle piante dopo una revisione.
- Volume calcolato con un'altezza diversa da quella della definizione locale.
- Omettere l'esistente legittimo nel calcolo del residuo.
