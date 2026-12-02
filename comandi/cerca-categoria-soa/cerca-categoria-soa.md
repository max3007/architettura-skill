---
description: "Individua la categoria di opere generali (OG) o specializzate (OS) del sistema di qualificazione delle imprese di lavori pubblici a cui appartiene una lavorazione, sulla base delle declaratorie dell'allegato al codice dei contratti vigente fornite dall'utente: utile per categoria prevalente e scorporabili, qualificazione obbligatoria, subappalto, struttura del computo."
argument-hint: "<lavorazione o elenco lavorazioni>"
titolo: "Cerca categoria SOA"
sintesi: "La categoria OG/OS di una lavorazione, per qualificazione e subappalti"
area: cantiere
tag: "Appalto, Gare"
sostituisce: "lookup-csi"
---

# Cerca categoria SOA

Sostituisce lo strumento americano di ricerca del codice MasterFormat (CSI), che in Italia non ha equivalente.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- lavorazioni
- declaratorie delle categorie (testo fornito)

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Confronta le lavorazioni con le declaratorie.
2. Proponi categoria e motivazione citando la declaratoria.
3. Segnala casi dubbi (es. OG1 vs OS specialistiche).

## Formato di output

```markdown
| Lavorazione | Categoria proposta | Declaratoria citata | Note |
|---|---|---|---|
```

## Vincoli

- Categorie solo dalle declaratorie fornite, con citazione.
- Classifiche e soglie dal testo vigente.
