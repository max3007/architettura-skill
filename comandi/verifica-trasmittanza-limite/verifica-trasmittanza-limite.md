---
description: "Confronta la trasmittanza di un elemento (parete, copertura, pavimento, divisorio, serramento) con il limite applicabile per zona climatica, tipo di intervento e anno, dalla tabella del DM 26/6/2015 o della norma regionale che l'utente fornisce. Esito con margine."
argument-hint: "<elemento> <U di progetto> <zona climatica> <tipo di intervento>"
titolo: "Verifica trasmittanza limite"
sintesi: "Un elemento contro il limite della tua zona climatica"
area: involucro-energia
tag: "Energia, Verifica"
sostituisce: "test-energy"
---

# Verifica trasmittanza limite

Per l'elenco completo delle verifiche usa `zona-climatica` e `relazione-legge-10`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- elemento e U di progetto (con calcolo o fonte)
- zona climatica
- tipo di intervento
- tabella dei limiti incollata

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Individua la riga della tabella (elemento, zona, intervento, anno) e citala.
2. Confronta e calcola il margine.
3. Avvertenze.

## Formato di output

```markdown
| Elemento | U progetto | Limite (riga citata) | Esito | Margine |
|---|---|---|---|---|
```

## Vincoli

- Nessun valore normativo da memoria: ogni limite è una citazione testuale del testo incollato o recuperato con autorizzazione, con atto, articolo e versione.
- Esito binario rispetto al testo citato: CONFORME, NON CONFORME, AL LIMITE (entro la tolleranza dichiarata) o NON VERIFICABILE. Niente "dovrebbe andare".
- Recupero online solo su autorizzazione esplicita, da fonti ufficiali (Normattiva, Gazzetta Ufficiale, BUR, sito del Comune, sito VVF), indicando URL e data.
- Se la norma locale (regolamento edilizio, d'igiene, NTA, legge regionale) può essere più restrittiva, chiedila: senza, il risultato è incompleto e lo dice.
- Blocco di avvertenze sempre presente, anche quando l'esito è positivo.
