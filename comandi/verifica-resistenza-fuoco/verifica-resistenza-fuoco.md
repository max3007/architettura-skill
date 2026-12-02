---
description: "Verifica puntuale di la classe di resistenza al fuoco richiesta (R, REI, EI) per un elemento strutturale o di compartimentazione e il confronto con quella documentata contro il testo normativo che l'utente incolla o autorizza a recuperare da fonte ufficiale: esito conforme, non conforme o al limite, con margine e citazione testuale. Non contiene valori normativi."
argument-hint: "<grandezza o elemento> <valori di progetto> [Comune]"
titolo: "Verifica resistenza al fuoco"
sintesi: "La classe di resistenza al fuoco richiesta per un elemento"
area: normativa
tag: "Verifica"
sostituisce: "test-fire-rating"
---

# Verifica resistenza al fuoco

Verifica rapida di la classe di resistenza al fuoco richiesta (R, REI, EI) per un elemento strutturale o di compartimentazione e il confronto con quella documentata. Il comando non contiene limiti: ogni numero di riferimento viene dal testo che fornisci, citato testualmente.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- elemento e funzione (portante, separante)
- livello di prestazione e carico d'incendio specifico di progetto, o regola prescrittiva
- classe documentata e documento
- Comune e Regione, per la norma locale
- testo della norma: incollato, oppure autorizzazione a recuperarlo da fonte ufficiale

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Riassumi in una riga i dati ricevuti.
2. Indica dove si trova la regola (senza numeri): Codice di prevenzione incendi S.2 e S.3, RTV, DM 16/02/2007 per la classificazione.
3. Acquisisci il testo: incollato, o recuperato con autorizzazione (mostra URL e data) e fattelo confermare come pertinente.
4. Esegui il calcolo mostrando i passaggi e confronta con la soglia citata.
5. Riporta l'esito con margine e le avvertenze.

## Formato di output

```markdown
# Verifica resistenza al fuoco — <oggetto>

**Dati:** <valori con unità>
**Regola applicabile:** <atto, articolo, versione> — <fonte: incollato / URL e data>

> <testo citato>

| Grandezza | Progetto | Limite citato | Calcolo | Esito | Margine |
|---|---|---|---|---|---|

## Avvertenze
- Verifica singola, non una verifica completa del progetto.
- Limiti presi dal testo citato; nessun valore da memoria.
- Verificare la norma locale più restrittiva e la versione vigente alla data di presentazione.
```

## Vincoli

- Nessun valore normativo da memoria: ogni limite è una citazione testuale del testo incollato o recuperato con autorizzazione, con atto, articolo e versione.
- Esito binario rispetto al testo citato: CONFORME, NON CONFORME, AL LIMITE (entro la tolleranza dichiarata) o NON VERIFICABILE. Niente "dovrebbe andare".
- Recupero online solo su autorizzazione esplicita, da fonti ufficiali (Normattiva, Gazzetta Ufficiale, BUR, sito del Comune, sito VVF), indicando URL e data.
- Se la norma locale (regolamento edilizio, d'igiene, NTA, legge regionale) può essere più restrittiva, chiedila: senza, il risultato è incompleto e lo dice.
- Blocco di avvertenze sempre presente, anche quando l'esito è positivo.
