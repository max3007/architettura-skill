---
name: confronto-tavole
description: "Mostra cosa è cambiato tra due revisioni di un set di tavole in PDF: abbina le tavole per codice letto nel cartiglio (non per ordine delle pagine), segnala tavole aggiunte, rimosse e rinumerate, e per ogni coppia confronta il testo (quote, note, codici, cartiglio) e una sovrapposizione raster allineata che trova le linee spostate senza testo cambiato; produce ritagli prima/dopo e un rapporto in docs/confronti/. Usare per \"confronta le revisioni\", \"cosa è cambiato nelle tavole\", \"differenze tra rev. A e rev. B\", \"le nuvolette sono complete?\", \"drawing diff\". Verifica anche che ogni modifica sia segnalata con nuvoletta e in tabella revisioni."
license: MIT
metadata:
  titolo: "Confronto tavole"
  sintesi: "Cosa è cambiato tra due revisioni di un set di tavole PDF"
  area: "cantiere"
  tag: "Elaborati, Revisione, Varianti"
  sostituisce: "drawing-diff"
---

# Confronto tavole

Le modifiche non segnalate sono quelle che costano: l'impresa costruisce la
revisione vecchia o contesta la nuova come variante. Il confronto meccanico
trova ciò che nessuno ha nuvolettato.

## Ambito e limiti — leggere prima

**Cosa fa.** Con PyMuPDF abbina le tavole (`abbina_tavole.py`), confronta ogni
coppia (`confronta_tavola.py`) e scrive un rapporto con i ritagli. **Non fa**:
interpretare la modifica (lo fa la lettura dei ritagli e l'utente); lavorare su
scansioni senza testo (solo raster, meno affidabile); confrontare file DWG o IFC.

## Procedura

1. Prerequisito: `pip install PyMuPDF`. Indice:
   `python3 scripts/registro.py init --dir docs/confronti --titolo "Confronti tra revisioni" --colonne "Data,Vecchio,Nuovo,Abbinate,Modificate,Non segnalate,File"`
2. **Abbinamento**:
   `python3 scripts/abbina_tavole.py --vecchio rev0.pdf --nuovo rev1.pdf --out docs/confronti/<data>/abbinamento.json`
   Controlla le coppie "da verificare" (separatori diversi) e le pagine
   illeggibili; rilancia con `--forza PAGINA=CODICE`.
3. **Confronto** per ogni coppia:
   `python3 scripts/confronta_tavola.py --old rev0.pdf --new rev1.pdf --old-page 4 --new-page 4 --sheet ARC-02 --out-dir docs/confronti/<data>`
4. **Lettura**: per ogni regione cambiata guarda i ritagli e descrivi la
   modifica in una frase; verifica se è nuvolettata e riportata nella tabella
   revisioni del cartiglio.
5. **Rapporto** `docs/confronti/<data>/rapporto.md`:

| Tavola | Modifica | Posizione | Nuvoletta | In tabella revisioni | Impatto (costo/tempo/altre tavole) |
|---|---|---|---|---|---|

   Più: tavole aggiunte, rimosse, rinumerate.
6. Aggiorna l'indice.

## Regole

- Si dichiara quale motore ha girato per ogni tavola (testo, raster, entrambi).
- Una modifica non nuvolettata si segnala sempre, anche se minore.

## Risorse

- `scripts/abbina_tavole.py` — abbinamento per codice (convenzioni italiane).
- `scripts/confronta_tavola.py` — confronto testo + raster (derivato da archaiflow-skills, MIT).
- `scripts/registro.py` — indice.
