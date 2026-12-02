# Contribuire

## Regole dei contenuti

1. **Una skill, un compito.** Il titolo dice cosa fa; la `description` dice
   quando si usa (con le frasi tipiche dell'utente) e cosa non fa. Massimo 1024
   caratteri.
2. **Nessuna soglia normativa da memoria.** Le skill di verifica chiedono il
   testo e lo citano. Si possono indicare *dove* cercare (atto e articolo), non
   *quanto* vale il limite. Le eccezioni (formule definitorie di legge negli
   script) vanno dichiarate nell'intestazione dello script con il riferimento.
3. **Ogni affermazione verificabile ha una fonte**: norma con versione, pagina
   di un documento, tavola e revisione.
4. **Italiano professionale**, unità SI, date AAAA-MM-GG nei registri, ruoli
   italiani (committente, RUP, DL, CSE, SUE/SUAP, VVF, Soprintendenza).
5. **Registri append-only**: le skill che tengono registri in `docs/` non
   cancellano righe.

## Struttura dei file

- Skill: `skill/<nome>/SKILL.md` con frontmatter `name`, `description`,
  `license`, `metadata` (`titolo`, `sintesi`, `area`, `tag`, `sostituisce` se
  deriva dall'originale). Script in `scripts/`, modelli in `assets/`.
- Agenti: `agenti/<nome>.md` con `name`, `description`, `tools` e i campi
  `titolo`, `sintesi`, `area`, `tag`.
- Comandi: `comandi/<nome>/<nome>.md` (una cartella per comando: è l'unico
  modo in cui un plugin a sorgente unica può caricare un comando singolo) con
  `description`, `argument-hint` e gli stessi campi di catalogo.
- Aree valide: `progettazione`, `normativa`, `strutture-impianti`,
  `involucro-energia`, `cantiere`, `studio`.

**Non** rinominare `skill/`, `agenti/`, `comandi/` in `skills/`, `agents/`,
`commands/`: sono cartelle che Claude Code carica sempre, e ogni plugin del
marketplace installerebbe tutto il catalogo.

Lo script dei registri è unico: modificare `tools/registro.py` e poi
`python3 tools/build.py --sync` per copiarlo nelle skill.

## Prima di aprire una pull request

```bash
python3 tools/build.py          # rigenera i file derivati
python3 tools/test_script.py    # test degli script
```

La CI esegue `tools/build.py --check` e i test; la pubblicazione del sito parte
dal ramo di default del repository.
