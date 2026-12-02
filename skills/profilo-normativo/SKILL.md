---
name: profilo-normativo
description: "Crea e mantiene un unico file di progetto (docs/profilo-normativo.md) che registra le fonti normative applicabili e i limiti già verificati, ciascuno con norma, edizione/versione, articolo e data: leggi statali, leggi regionali, piano urbanistico comunale e NTA, regolamento edilizio, regolamento d'igiene, prevenzione incendi, barriere architettoniche, sismica, energia. Usare per \"profilo normativo\", \"impostare le norme del progetto\", \"registrare i limiti\", \"riusare i valori\", \"da dove vengono i limiti\". Le altre skill lo leggono per non chiedere due volte lo stesso numero. Parte vuoto: nessun valore viene inserito senza fonte fornita dall'utente."
license: MIT
metadata:
  titolo: "Profilo normativo"
  sintesi: "Registra una volta i limiti delle tue norme, con la fonte, e riusali"
  area: "normativa"
  tag: "Verifica, Avvio progetto, Gestione progetto"
  sostituisce: "jurisdiction-profile"
---

# Profilo normativo

In Italia lo stesso progetto risponde a tre livelli di norme — statale, regionale,
comunale — più le regole tecniche di settore. Le skill di verifica chiedono ogni
volta gli stessi limiti. Questo file li scrive una volta, accanto alla fonte da
cui vengono, e le altre skill lo leggono.

## Ambito e limiti — leggere prima

**Cosa fa.** Crea `docs/profilo-normativo.md` dallo scheletro in
`assets/profilo-normativo-scheletro.md`, ti guida nel compilare le righe che
servono e registra ogni valore con fonte, articolo, chiave di applicabilità e
data di registrazione.

**Cosa non fa.**

- **Non fornisce nessun valore.** Ogni riga è digitata, letta da testo incollato
  o da un file indicato. Un profilo precompilato sembrerebbe verificato senza
  esserlo.
- Non decide quale norma governa: lo dichiari tu (Comune, Regione, regime
  transitorio, data di presentazione del titolo).
- Non controlla la vigenza: ogni riga ha una data, decidere se è superata spetta
  a te (vedi `verifica-citazioni`).
- Non verifica niente: conserva. Le verifiche sono delle altre skill.

## Procedura

### Passo 1. Quadro delle fonti

Chiedi in un messaggio: Comune e Regione; strumento urbanistico vigente e
adottato (salvaguardia); regolamento edilizio (recepimento del RET 2016?);
regolamento locale d'igiene; regola antincendio; zona sismica e regime di
autorizzazione/deposito; vincoli noti; data di riferimento (la norma da
applicare dipende dalla data di presentazione).

### Passo 2. Crea il file

Se `docs/profilo-normativo.md` non esiste, copialo dallo scheletro e compila la
sezione "Fonti". Se esiste, leggilo e mostra cosa contiene.

### Passo 3. Righe dei limiti

Ogni riga: `Voce | Chiave | Valore | Unità | Fonte | Articolo | Testo citato | Registrato il`.
La **chiave** è la condizione per cui il valore vale (es. "zona B2 residenziale",
"Rvita B1 con IRAI livello III", "locale abitabile, comune < 1000 m slm"). Senza
chiave il valore vale solo per il caso in cui è stato registrato.

Accetta tre tipi di risposta: valore digitato (chiedi fonte e articolo), testo
incollato (estrai il valore, citalo testualmente), file (leggi e cita file e
riga). Una riga senza fonte si scrive con `fonte non citata` ed è trattata come
non verificata dalle altre skill.

### Passo 4. Uso da parte delle altre skill

Le skill di verifica leggono il file, riusano solo righe con chiave
corrispondente e citano la riga. Quando ricevono un valore nuovo, propongono di
aggiungerlo qui.

## Regole

- Mai scrivere una riga che l'utente non ha fornito.
- Mai cancellare: una riga superata si marca `superata il AAAA-MM-GG da …`.
- Indicare sempre se la fonte è vigente o adottata (misure di salvaguardia).

## Errori da evitare

- Registrare un indice di zona senza la zona; un limite antincendio senza Rvita.
- Usare il regolamento edilizio vecchio dopo il recepimento del RET.
- Dimenticare le norme regionali che derogano a quelle statali (es. altezze,
  distanze, recupero sottotetti).

## Risorse

`assets/profilo-normativo-scheletro.md` — scheletro vuoto del file.
