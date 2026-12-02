---
description: "Redige la disposizione con cui la direzione lavori ordina una modifica urgente prima che importo e tempi siano concordati, nei limiti previsti dal contratto e, per i lavori pubblici, dalla disciplina delle varianti (D.Lgs. 36/2023) e dei nuovi prezzi: descrizione, motivo dell'urgenza, criteri provvisori di contabilizzazione, riserva di quantificazione, termini per la proposta dell'impresa, autorizzazioni del committente o del RUP necessarie."
argument-hint: "<modifica> <motivo> <urgenza>"
titolo: "Ordine di variante"
sintesi: "Disporre una modifica prima che costo e tempo siano concordati"
area: cantiere
tag: "Direzione lavori, Varianti"
sostituisce: "draft-ccd"
---

# Ordine di variante

Verifica prima con `revisione-variante` che la modifica sia ammissibile e autorizzata.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- modifica e motivo
- autorizzazioni del committente/RUP
- criteri provvisori

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Controlla autorizzazioni e ammissibilità (segnala se mancano).
2. Redigi la disposizione.
3. Registra in `varianti-tracker`.

## Formato di output

```markdown
# Disposizione di variante n. <n>

Oggetto: …
Motivo e urgenza: …
Autorizzazione: <atto del committente/RUP>
Lavorazioni: …
Contabilizzazione provvisoria: …
L'impresa presenterà la propria quantificazione entro …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
