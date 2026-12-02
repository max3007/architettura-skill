---
description: "Verifica un serramento rispetto ai limiti di trasmittanza Uw e di trasmittanza di energia solare totale (vetro più schermatura) applicabili per zona climatica e tipo di intervento, da tabelle fornite (DM 26/6/2015, norme regionali, requisiti per incentivi), e segnala i requisiti di posa e di sicurezza dei vetri da verificare a parte."
argument-hint: "<serramento: Uw, ggl+sh, dimensioni> <zona> <tipo di intervento>"
titolo: "Verifica serramento"
sintesi: "Uw e fattore solare di un serramento contro i limiti forniti"
area: involucro-energia
tag: "Energia, Verifica"
sostituisce: "test-glazing"
---

# Verifica serramento

Il valore Uw dipende dalle dimensioni del serramento: usa quello calcolato per la dimensione reale o di riferimento dichiarata.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- Uw e sua base (dimensione, scheda o calcolo UNI EN ISO 10077)
- ggl+sh o fattore solare con schermatura
- orientamento
- tabelle dei limiti incollate

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Cita le righe dei limiti.
2. Confronta Uw e fattore solare.
3. Segnala verifiche collegate: posa (UNI 11673), sicurezza vetri, acustica.

## Formato di output

```markdown
| Grandezza | Progetto | Limite citato | Esito | Margine |
|---|---|---|---|---|
```

## Vincoli

- Nessun valore normativo da memoria: ogni limite è una citazione testuale del testo incollato o recuperato con autorizzazione, con atto, articolo e versione.
- Esito binario rispetto al testo citato: CONFORME, NON CONFORME, AL LIMITE (entro la tolleranza dichiarata) o NON VERIFICABILE. Niente "dovrebbe andare".
- Recupero online solo su autorizzazione esplicita, da fonti ufficiali (Normattiva, Gazzetta Ufficiale, BUR, sito del Comune, sito VVF), indicando URL e data.
- Se la norma locale (regolamento edilizio, d'igiene, NTA, legge regionale) può essere più restrittiva, chiedila: senza, il risultato è incompleto e lo dice.
- Blocco di avvertenze sempre presente, anche quando l'esito è positivo.
