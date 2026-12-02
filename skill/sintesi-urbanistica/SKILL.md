---
name: sintesi-urbanistica
description: "Trasforma un certificato di destinazione urbanistica, un estratto del piano (PRG, PGT, PUC, PI, PO), le NTA della zona o una visura del geoportale in una scheda urbanistica di una pagina per il progetto preliminare: zona omogenea, destinazioni ammesse, indici (fondiario/territoriale, utilizzazione), rapporto di copertura, altezza massima, distanze, permeabilità, parcheggi, vincoli sovraordinati e modalità di intervento. Usare per \"sintesi urbanistica\", \"cosa si può costruire sul lotto\", \"CDU\", \"scheda di zona\", \"indici del lotto\". Scrive in docs/urbanistica/. I valori arrivano dal testo fornito; quelli mancanti restano <da reperire> con l'indicazione di dove si trovano."
license: MIT
metadata:
  titolo: "Sintesi urbanistica"
  sintesi: "Dal CDU e dalle NTA a una scheda urbanistica di una pagina"
  area: "normativa"
  tag: "Urbanistica, Progetto preliminare, Fattibilità"
  sostituisce: "zoning-summary"
---

# Sintesi urbanistica

Una scheda per il lotto, utile prima di tracciare un volume: ogni vincolo che
condiziona la massa, accanto a cosa fa al progetto.

## Ambito e limiti — leggere prima

**Cosa fa.** Struttura in `docs/urbanistica/<lotto>.md` ciò che incolli (CDU,
NTA, estratti cartografici, geoportale), cita il testo per ogni valore e lascia
`<da reperire>` per quanto manca, con la fonte dove cercarlo.

**Cosa non fa.**

- Non conosce gli indici della tua zona: nessuno viene da memoria.
- Non individua la zona sulla cartografia: la dichiari tu o la riporta il CDU.
- Non verifica lo stato legittimo dell'esistente (`stato-legittimo`) né il
  calcolo della capacità edificatoria (`verifica-capacita-lotto`).
- Non interpreta definizioni ambigue: le segnala (vedi `/spiega-nta`).

## Procedura

1. Inizializza se serve:
   `python3 scripts/registro.py init --dir docs/urbanistica --titolo "Schede urbanistiche" --colonne "Data,Lotto,Comune,Zona,Fonte,File"`
2. Dati del lotto: Comune, foglio e mappali, superficie (catastale e rilevata:
   indicale entrambe), destinazione prevista, tipo di intervento.
3. Testo: chiedi CDU e articoli delle NTA della zona, più le norme generali
   richiamate (definizioni, distanze, parcheggi). Ricorda che i parametri
   possono riferirsi alle definizioni uniformi del RET recepito dal Comune.
4. Compila la scheda:

| Voce | Valore | Testo citato | Fonte (articolo) | Effetto sul progetto |
|---|---|---|---|---|
| Zona / ambito | | | | |
| Destinazioni ammesse / escluse | | | | |
| Modalità di intervento (diretto, piano attuativo, convenzionato) | | | | |
| Indice fondiario / territoriale | | | | |
| Indice di utilizzazione / SL massima | | | | |
| Rapporto di copertura | | | | |
| Altezza massima e modo di misurarla | | | | |
| Distanze da confini, strade, fabbricati | | | | |
| Superficie permeabile | | | | |
| Parcheggi pertinenziali e pubblici | | | | |
| Cessioni / monetizzazioni / standard | | | | |
| Vincoli sovraordinati (paesaggio, idrogeologico, rispetti) | | | | |
| Norme di salvaguardia di piani adottati | | | | |

5. Chiudi con: i tre vincoli che probabilmente governano la massa e le voci
   ancora da reperire. Registra la scheda nell'indice.

## Regole

- Ogni valore ha il suo testo citato; nessuna parafrasi al posto della citazione.
- Superficie catastale e rilevata non si scambiano senza dirlo.
- Se c'è un piano adottato, la scheda riporta entrambi i regimi.

## Errori da evitare

- Calcolare il volume con l'indice ma con la definizione di altezza sbagliata.
- Dimenticare fasce di rispetto (stradale, cimiteriale, ferroviaria, elettrodotti,
  pozzi) che non compaiono nella tavola di zona.

## Risorse

`scripts/registro.py` — indice delle schede in `docs/urbanistica/`.
