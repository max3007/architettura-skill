---
description: "Redige la nota che accompagna l'emissione di una revisione di elaborati (in gara: chiarimento o rettifica; in cantiere: revisione di progetto): elenco delle modifiche per elaborato con riferimento alle nuvolette, motivo, effetti attesi su costi, tempi e altre discipline, elaborati sostituiti."
argument-hint: "<revisione> <elaborati modificati> <motivo>"
titolo: "Nota di revisione elaborati"
sintesi: "La lettera che accompagna una revisione o un'integrazione al progetto"
area: cantiere
tag: "Elaborati, Varianti"
sostituisce: "draft-bulletin"
---

# Nota di revisione elaborati

Usa `confronto-tavole` per verificare che tutte le modifiche siano elencate.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- elaborati e revisione
- modifiche
- motivo

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Elenca le modifiche per elaborato.
2. Dichiara effetti attesi o assenza di effetti.
3. Indica elaborati sostituiti.

## Formato di output

```markdown
# Revisione <x> — <data>

| Elaborato | Rev. | Modifica | Nuvoletta | Effetti |
|---|---|---|---|---|

Elaborati sostituiti: …
```

## Vincoli

- Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.
- Riferimenti precisi a contratto, elaborati e revisioni.
- Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.
