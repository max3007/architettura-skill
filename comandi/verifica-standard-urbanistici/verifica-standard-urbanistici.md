---
description: "Verifica puntuale di le dotazioni di standard urbanistici o di servizi richieste da un intervento (aree a verde, parcheggi pubblici, servizi) e la loro cessione o monetizzazione contro il testo normativo che l'utente incolla o autorizza a recuperare da fonte ufficiale: esito conforme, non conforme o al limite, con margine e citazione testuale. Non contiene valori normativi."
argument-hint: "<grandezza o elemento> <valori di progetto> [Comune]"
titolo: "Verifica standard urbanistici"
sintesi: "Dotazioni di standard e aree da cedere o monetizzare"
area: normativa
tag: "Verifica"
sostituisce: "test-open-space"
---

# Verifica standard urbanistici

Verifica rapida di le dotazioni di standard urbanistici o di servizi richieste da un intervento (aree a verde, parcheggi pubblici, servizi) e la loro cessione o monetizzazione. Il comando non contiene limiti: ogni numero di riferimento viene dal testo che fornisci, citato testualmente.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- tipo di intervento e destinazione
- carico urbanistico (abitanti teorici o superfici)
- aree previste in cessione
- Comune e Regione, per la norma locale
- testo della norma: incollato, oppure autorizzazione a recuperarlo da fonte ufficiale

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Riassumi in una riga i dati ricevuti.
2. Indica dove si trova la regola (senza numeri): DM 1444/1968, legge urbanistica regionale, piano dei servizi o NTA, delibere comunali sulla monetizzazione.
3. Acquisisci il testo: incollato, o recuperato con autorizzazione (mostra URL e data) e fattelo confermare come pertinente.
4. Esegui il calcolo mostrando i passaggi e confronta con la soglia citata.
5. Riporta l'esito con margine e le avvertenze.

## Formato di output

```markdown
# Verifica standard urbanistici — <oggetto>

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
