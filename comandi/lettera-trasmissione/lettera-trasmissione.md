---
description: "Prepara la lettera di trasmissione di un pacchetto di elaborati: destinatario, scopo (per approvazione, per costruzione, per informazione, per deposito), elenco elaborati con codice, titolo, revisione e data, mezzo di invio, richiesta di riscontro."
argument-hint: "<destinatario> <elaborati e revisioni> <scopo>"
titolo: "Lettera di trasmissione"
sintesi: "Il foglio che accompagna un invio di elaborati"
area: cantiere
tag: "Elaborati, Corrispondenza"
sostituisce: "create-transmittal"
---

# Lettera di trasmissione

Collega l'invio al `registro-elaborati`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- destinatario
- elaborati con revisione
- scopo e mezzo

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Compila l'elenco dal registro.
2. Indica lo scopo.
3. Aggiorna il registro delle emissioni.

## Formato di output

```markdown
# Trasmissione n. <n> — <data>

A: …  Scopo: …  Mezzo: …

| Codice | Titolo | Rev. | Data |
|---|---|---|---|

Si prega di dare riscontro entro …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
