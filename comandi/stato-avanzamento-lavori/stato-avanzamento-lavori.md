---
description: "Imposta uno stato di avanzamento lavori e il relativo certificato di pagamento: lavori eseguiti per voce (a misura dal libretto delle misure, a corpo per percentuali sulle categorie), importi progressivi, ribasso, oneri della sicurezza, ritenute di legge e contrattuali, recupero dell'anticipazione, importo del certificato, controlli di coerenza con giornale e contabilità."
argument-hint: "<contratto> <misure o percentuali> <SAL precedenti>"
titolo: "Stato di avanzamento lavori"
sintesi: "SAL e certificato di pagamento dalle misure"
area: cantiere
tag: "Direzione lavori, Contabilità"
sostituisce: "draft-payment-application"
---

# Stato di avanzamento lavori

Le regole (ritenute, anticipazioni, soglie di emissione) vengono dal contratto e dalla norma applicabile forniti dall'utente.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- contratto con importi e regole
- misure o percentuali
- SAL precedenti e pagamenti

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Calcola i lavori a misura e a corpo.
2. Applica ribasso, sicurezza, ritenute, recuperi (regole citate).
3. Verifica coerenza e scrivi il certificato.

## Formato di output

```markdown
| Categoria/voce | Importo contrattuale | % o quantità | Progressivo | Precedente | Questo SAL |
|---|---|---|---|---|---|

Ritenute: …  Recupero anticipazione: …  **Importo del certificato:** …
```

## Vincoli

- Ogni regola di calcolo cita contratto o norma.
- Nessun importo inventato: i dati mancanti restano tra <parentesi>.
