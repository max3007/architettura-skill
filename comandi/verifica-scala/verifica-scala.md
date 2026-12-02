---
description: "Verifica puntuale di la geometria di una rampa di scale: alzata, pedata, relazione tra le due, larghezza, gradini per rampa, pianerottoli, parapetti contro il testo normativo che l'utente incolla o autorizza a recuperare da fonte ufficiale: esito conforme, non conforme o al limite, con margine e citazione testuale. Non contiene valori normativi."
argument-hint: "<grandezza o elemento> <valori di progetto> [Comune]"
titolo: "Verifica scala"
sintesi: "Geometria di una scala quando hai già il testo della norma"
area: normativa
tag: "Verifica"
sostituisce: "test-stair"
---

# Verifica scala

Verifica rapida di la geometria di una rampa di scale: alzata, pedata, relazione tra le due, larghezza, gradini per rampa, pianerottoli, parapetti. Il comando non contiene limiti: ogni numero di riferimento viene dal testo che fornisci, citato testualmente.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- dislivello tra pavimenti finiti e numero di alzate
- pedata e larghezza netta
- uso della scala (parti comuni, esodo, interna, luogo di lavoro)
- Comune e Regione, per la norma locale
- testo della norma: incollato, oppure autorizzazione a recuperarlo da fonte ufficiale

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Riassumi in una riga i dati ricevuti.
2. Indica dove si trova la regola (senza numeri): DM 236/1989, regolamento edilizio, Codice di prevenzione incendi S.4, D.Lgs. 81/2008 allegato IV.
3. Acquisisci il testo: incollato, o recuperato con autorizzazione (mostra URL e data) e fattelo confermare come pertinente.
4. Esegui il calcolo mostrando i passaggi e confronta con la soglia citata.
5. Riporta l'esito con margine e le avvertenze.

## Formato di output

```markdown
# Verifica scala — <oggetto>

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
