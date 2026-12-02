---
name: varianti-tracker
description: "Tiene il registro di ogni modifica dal primo accenno all'approvazione o al rifiuto, comprese quelle che si arenano: richieste dell'impresa, del committente, della DL, riserve iscritte, ordini di servizio con riserva di quantificazione, nuovi prezzi, perizie, varianti ai titoli edilizi. Per ciascuna: origine, data, importo richiesto e riconosciuto, effetto sui tempi, stato, documento, scadenza. Usare per \"registro varianti\", \"change order log\", \"riserve dell'impresa\", \"modifiche in sospeso\", \"quanto abbiamo speso in varianti\". Mostra totali, tendenze e voci ferme oltre soglia."
license: MIT
metadata:
  titolo: "Varianti tracker"
  sintesi: "Ogni modifica dalla prima menzione all'approvazione, anche quelle ferme"
  area: "cantiere"
  tag: "Varianti, Direzione lavori, Gestione progetto"
  sostituisce: "change-order-tracker"
---

# Varianti tracker

Le varianti che preoccupano non sono quelle approvate: sono quelle in sospeso
che diventano riserve e poi contenzioso.

## Procedura

1. Registro `docs/varianti/registro.md` con colonne:
   `ID | Origine | Data apertura | Descrizione | Importo richiesto | Importo riconosciuto | Giorni richiesti | Giorni riconosciuti | Stato | Documento | Prossima azione | Scadenza`.
2. **Stati**: `segnalata`, `in istruttoria`, `quantificata`, `approvata`,
   `respinta`, `riserva iscritta`, `chiusa`.
3. **Riserve**: per i lavori pubblici, data di iscrizione nei documenti
   contabili e termini per l'esplicazione (testo fornito); per i privati,
   clausole contrattuali.
4. **Viste**: totale approvato vs importo contrattuale (percentuale), in
   sospeso, ferme da più di N giorni, per origine (progetto, committente,
   imprevisti).
5. **Riunione**: elenco delle decisioni attese, da chi.

## Errori da evitare

- Lasciare richieste verbali senza registrazione: diventano riserve tardive.
