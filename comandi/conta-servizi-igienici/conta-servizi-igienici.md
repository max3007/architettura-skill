---
description: "Verifica puntuale di il numero minimo di servizi igienici e lavabi per un'attività (luoghi di lavoro, locali pubblici, scuole, impianti sportivi, ristorazione) contro il testo normativo che l'utente incolla o autorizza a recuperare da fonte ufficiale: esito conforme, non conforme o al limite, con margine e citazione testuale. Non contiene valori normativi."
argument-hint: "<grandezza o elemento> <valori di progetto> [Comune]"
titolo: "Conta servizi igienici"
sintesi: "Numero di servizi igienici richiesti dalla tabella che fornisci"
area: normativa
tag: "Verifica"
sostituisce: "count-plumbing-fixtures"
---

# Conta servizi igienici

Verifica rapida di il numero minimo di servizi igienici e lavabi per un'attività (luoghi di lavoro, locali pubblici, scuole, impianti sportivi, ristorazione). Il comando non contiene limiti: ogni numero di riferimento viene dal testo che fornisci, citato testualmente.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- attività e numero di utenti (lavoratori per sesso, pubblico, alunni)
- regola di calcolo dalla fonte
- Comune e Regione, per la norma locale
- testo della norma: incollato, oppure autorizzazione a recuperarlo da fonte ufficiale

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Riassumi in una riga i dati ricevuti.
2. Indica dove si trova la regola (senza numeri): D.Lgs. 81/2008 allegato IV, regolamento locale d'igiene, norme per l'edilizia scolastica, norme CONI, requisiti ASL.
3. Acquisisci il testo: incollato, o recuperato con autorizzazione (mostra URL e data) e fattelo confermare come pertinente.
4. Esegui il calcolo mostrando i passaggi e confronta con la soglia citata.
5. Riporta l'esito con margine e le avvertenze.

## Formato di output

```markdown
# Conta servizi igienici — <oggetto>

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
