---
name: progetto-esodo
description: "Verifica un piano o un'attività rispetto alle voci del sistema d'esodo regolate dalla prevenzione incendi italiana (Codice di prevenzione incendi, DM 3 agosto 2015 e s.m.i., capitolo S.4, oppure regola tecnica tradizionale applicabile): numero di vie d'esodo, larghezze unitarie e complessive, lunghezze d'esodo, corridoi ciechi, larghezza delle uscite e verso di apertura delle porte. Usare per \"verifica esodo\", \"vie di fuga\", \"lunghezza d'esodo\", \"corridoio cieco\", \"larghezza uscite\", \"S.4\", \"quante uscite servono\", oppure con una pianta con affollamento e posizione delle uscite. I limiti li fornisce l'utente (testo incollato, valore con articolo o file da leggere): la skill non ne fornisce a memoria e marca 'non verificato' ogni voce priva di limite. Non calcola l'affollamento e non sostituisce il professionista antincendio né i Vigili del Fuoco."
license: MIT
metadata:
  titolo: "Progetto esodo"
  sintesi: "Verifica numero di uscite, larghezze, lunghezze d'esodo e corridoi ciechi"
  area: "normativa"
  tag: "Antincendio, Verifica, Progetto preliminare"
  sostituisce: "design-egress"
---

# Progetto esodo

Porta un piano o un'attività attraverso le voci del sistema d'esodo e restituisce
quali sono conformi, quali no e quali non è stato possibile verificare. Le voci
sono le stesse ovunque; i limiti cambiano con il profilo di rischio, la
regola tecnica e la soluzione progettuale scelta, quindi li fornisci tu.

## Ambito e limiti — leggere prima

**Cosa fa.** Confronta i dati della pianta con il limite che fornisci per ogni
voce e restituisce una tabella con il tuo riferimento accanto al tuo numero. Una
voce senza limite resta `non verificata` e viene contata: una verifica parziale
non deve mai sembrare completa.

**Cosa non fa.**

- **Non sa cosa prevede la tua regola.** Non contiene soglie. Ogni limite arriva
  da te; senza limite la voce resta non verificata. È una scelta, non una lacuna.
- Non calcola l'affollamento: usa prima `affollamento` o fornisci il numero.
- Non misura il disegno: lunghezze d'esodo, percorsi e distanze le misuri tu.
- Non tratta soluzioni alternative con ingegneria antincendio (FSE, metodi del
  capitolo M), esodo per fasi, luoghi sicuri temporanei complessi, locali di
  pubblico spettacolo con posti a sedere fissi: li segnala e ferma la riga.
- Non verifica la resistenza al fuoco (`compartimentazione`) né le scale nel
  dettaglio (`progetto-scala`).
- Non sostituisce il professionista antincendio né anticipa il parere dei VVF.

**Cosa serve.** Regola applicata (Codice con RTO/RTV, oppure regola tecnica
tradizionale), profilo di rischio Rvita del compartimento, affollamento, misure
della pianta, testo delle prescrizioni che vuoi verificare.

## Procedura

### Passo 1. Quadro normativo e condizioni

Chiedi in un unico messaggio:

> 1. L'attività è soggetta al DPR 151/2011? Con quale numero e categoria (A, B, C)?
> 2. Si applica il Codice (DM 3/8/2015) con eventuale RTV, o una regola tecnica
>    tradizionale? Quale, in quale versione?
> 3. Profilo di rischio Rvita del compartimento (es. A2, B1, Cii2) e motivazione.
> 4. Sono presenti misure che modificano i requisiti (rivelazione e allarme,
>    controllo fumi, sprinkler)? Quali livelli di prestazione?
> 5. Come fornisci i limiti? Valore con articolo, testo incollato o file da leggere.

Se esiste `docs/profilo-normativo.md`, leggilo prima e dichiara quali voci copre,
confrontando la chiave (regola, Rvita, misure presenti): una riga con chiave
diversa non si riusa.

### Passo 2. Dati della pianta, per ogni compartimento o area

- Identificativo dell'area e affollamento servito, con la sua provenienza
- Numero di vie d'esodo e di uscite indipendenti
- Lunghezza d'esodo massima misurata e lunghezza di corridoio cieco
- Larghezza dei percorsi orizzontali, delle porte e delle scale (larghezza netta)
- Verso di apertura delle porte e tipo di dispositivo di apertura
- Quota del piano rispetto al luogo sicuro (per esodo verticale)

Non sostituire mai un valore tipico a un dato mancante.

### Passo 3. Un limite per voce

| # | Voce | Confronto |
|---|------|-----------|
| 1 | Numero minimo di vie d'esodo indipendenti | vie fornite |
| 2 | Lunghezza d'esodo massima | lunghezza misurata |
| 3 | Lunghezza massima di corridoio cieco | corridoio cieco misurato |
| 4 | Larghezza unitaria per l'esodo orizzontale | larghezza × affollamento |
| 5 | Larghezza unitaria per l'esodo verticale | larghezza scale × affollamento e piani |
| 6 | Larghezza minima delle vie d'esodo | larghezza netta |
| 7 | Larghezza minima delle uscite/porte | luce netta |
| 8 | Verso e dispositivi di apertura in funzione dell'affollamento | porte |
| 9 | Indipendenza delle vie d'esodo (criterio geometrico) | posizione uscite |
| 10 | Esodo da piani interrati/fuori terra (condizioni aggiuntive) | quote |

Per ogni voce accetta solo: valore digitato con articolo e riga; testo incollato
(rileggi la soglia e citala); file da leggere (cita file e riga). Altrimenti
`non verificata`.

### Passo 4. Confronto e report

| # | Voce | Limite | Fonte | Riga/condizione | Valore | Esito |
|---|------|--------|-------|-----------------|--------|-------|

Esito: `conforme`, `non conforme`, `non verificata` (manca il limite),
`dato mancante`, `fuori ambito`. Poi il riepilogo con i conteggi e cosa fornire
per chiudere le voci aperte. Chiudi sempre con:

> I limiti della tabella vengono da te, non da me. L'affollamento è stato preso
> come dato e non verificato qui. Le voci non verificate non sono state controllate.

### Passo 5. Salvataggio

Se richiesto, scrivi la tabella nel percorso indicato (default `docs/esodo/`).

## Regole

- Mai fornire una soglia: né a memoria, né da ricerca web, né da questo file.
- Registra sempre la riga/condizione da cui viene il limite (Rvita, misure
  presenti): il numero giusto della riga sbagliata sembra una risposta giusta.
- Non convertire unità senza dirlo; i moduli di larghezza vanno dichiarati.
- Una voce è verificata solo con limite **e** dato.

## Errori da evitare

- Usare il limite valido con rivelazione o controllo fumi quando non sono previsti.
- Confondere larghezza lorda e luce netta delle porte.
- Riportare solo le voci verificabili: quelle aperte dicono quanto si è guardato.
- Applicare il Codice a un'attività che segue una regola tecnica tradizionale, o
  viceversa, senza averlo stabilito al Passo 1.

## Dove cercare (senza valori)

Codice di prevenzione incendi (DM 3/8/2015 come modificato dal DM 18/10/2019),
capitolo S.4 e tabelle relative; RTV del capitolo V per l'attività; DPR 151/2011
per l'assoggettabilità; testi coordinati sul sito del Corpo Nazionale VVF.
