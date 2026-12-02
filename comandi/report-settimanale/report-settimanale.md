---
description: "Genera il report settimanale di progetto dal registro di progetto e dagli altri registri in docs/ (titoli, varianti, chiarimenti, compensi): fatto nella settimana, decisioni prese, decisioni attese da chi e entro quando, rischi aperti, scadenze delle prossime due settimane, stato economico se richiesto."
argument-hint: "<progetto> [periodo]"
titolo: "Report settimanale"
sintesi: "Lo stato del progetto in una pagina"
area: studio
tag: "Gestione progetto, Comunicazione"
sostituisce: "generate-weekly-report"
---

# Report settimanale

Un report utile fa vedere in trenta secondi cosa serve dal lettore.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- progetto
- periodo
- destinatario

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Leggi i registri.
2. Sintetizza.
3. Evidenzia le decisioni richieste al destinatario.

## Formato di output

```markdown
# Report <progetto> — settimana <n>

**Serve da te:** …
**Fatto:** …
**Decisioni prese:** …
**Rischi:** …
**Prossime scadenze:** …
```

## Vincoli

- Solo dati presenti nei registri o forniti.
- Le decisioni richieste vanno in cima.
