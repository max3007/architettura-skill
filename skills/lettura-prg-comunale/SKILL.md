---
name: lettura-prg-comunale
description: "Risponde a domande sul piano urbanistico di un Comune (PRG, PGT con Piano delle Regole e Documento di Piano, PUC, PI/PAT, PO/PS, RU) leggendo le NTA, le tavole e le schede d'ambito che l'utente fornisce, citando articolo, comma e pagina. Usare per \"cosa dicono le NTA\", \"posso cambiare destinazione d'uso\", \"il PGT di Milano consente\", \"zona B di completamento\", \"ambito di trasformazione\", \"lettura del piano regolatore\". Distingue piano vigente e adottato, rinvii ad altri articoli e definizioni del regolamento edilizio. Non risponde senza il testo: indica dove trovarlo sul sito del Comune."
license: MIT
metadata:
  titolo: "Lettura PRG comunale"
  sintesi: "Risponde sulle NTA del piano comunale citando articolo e pagina"
  area: "normativa"
  tag: "Urbanistica, Lettura documenti"
  sostituisce: "nyc-zoning-lookup"
---

# Lettura PRG comunale

L'originale americano conteneva uno strumento dedicato al solo Zoning Resolution
di New York. In Italia ogni Comune ha il suo piano con nomi e strutture diverse
secondo la legge regionale; questa skill legge quello che fornisci, qualunque sia.

## Ambito e limiti — leggere prima

**Cosa fa.** Riceve NTA, tavole, schede e varianti, ricostruisce l'articolo che
governa la domanda, segue i rinvii e risponde citando testualmente.

**Cosa non fa.** Non risponde a memoria su nessun piano; non individua il lotto
sulla tavola; non dà interpretazioni autentiche (che spettano al Comune); non
sostituisce il CDU.

## Procedura

1. **Quale piano.** Comune, nome dello strumento e struttura (es. PGT: Documento
   di Piano, Piano dei Servizi, Piano delle Regole), data di approvazione,
   varianti successive, eventuale piano adottato in salvaguardia.
2. **Testo.** Chiedi gli articoli della zona e le norme generali (definizioni,
   destinazioni d'uso, distanze, parcheggi, deroghe). Se manca qualcosa, indica
   dove si trova di solito (sito del Comune, sezione "Pianificazione" o "Atti di
   governo del territorio", geoportale regionale).
3. **Catena dei rinvii.** Per la domanda, elenca: articolo di zona → norme
   generali richiamate → definizioni (RET/regolamento edilizio) → norme
   sovraordinate. Segnala i rinvii a testi non forniti.
4. **Risposta.** Una frase di risposta, poi le citazioni testuali con articolo,
   comma e pagina, poi le condizioni ("ammesso se …"), poi i dubbi interpretativi.
5. **Cosa chiedere al Comune.** Se il testo è ambiguo, formula la domanda per
   un parere preventivo o per l'ufficio urbanistica.

## Formato di output

**Risposta breve.** — **Testo citato** (blocchi di citazione con riferimento). —
**Condizioni**. — **Rinvii non verificati**. — **Domanda da porre al Comune**.

## Regole

- Mai rispondere senza citazione testuale.
- Piano vigente e adottato vanno sempre distinti; in salvaguardia si applica la
  norma più restrittiva.
- Le definizioni del regolamento edilizio prevalgono sulle parole comuni:
  "altezza", "superficie", "volume" hanno un significato tecnico preciso.

## Errori da evitare

- Leggere solo l'articolo di zona e ignorare le norme generali del piano.
- Confondere destinazione d'uso urbanisticamente rilevante con categoria catastale.
- Usare un testo coordinato non aggiornato alle ultime varianti.
