---
description: "Redige un ordine di servizio del direttore dei lavori all'impresa per chiarimenti esecutivi o istruzioni che non modificano costo e tempi contrattuali: riferimenti a elaborati e capitolato, istruzione precisa, termine, dichiarazione che l'ordine non comporta variazioni, richiesta di sottoscrizione per ricevuta (nei lavori pubblici secondo DM 49/2018)."
argument-hint: "<oggetto> <istruzione> <riferimenti>"
titolo: "Ordine di servizio"
sintesi: "Un'istruzione della DL all'impresa senza variazioni di costo o tempo"
area: cantiere
tag: "Direzione lavori, Corrispondenza"
sostituisce: "draft-asi"
---

# Ordine di servizio

Se l'istruzione modifica costi o tempi, usa `/ordine-variante`.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- oggetto
- istruzione
- elaborati e articoli di riferimento

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Verifica che non ci siano effetti su costo e tempo; se ci sono, fermati e segnala.
2. Redigi l'ordine con riferimenti.
3. Spazio per firma dell'impresa per ricevuta.

## Formato di output

```markdown
# Ordine di servizio n. <n>

Cantiere: …  Data: …
Oggetto: …
Riferimenti: …

Si dispone: …

Il presente ordine non comporta variazioni di importo né di tempo contrattuale.

Il DL ________  L'impresa (per ricevuta) ________
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
