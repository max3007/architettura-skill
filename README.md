# Architettura Skill

Skill, agenti e comandi di Claude per la professione di architetto **in Italia**:
177 skill, 51 agenti e 54 comandi organizzati in sei aree, dalla lettura delle
NTA del piano comunale allo stato legittimo, dal Codice di prevenzione incendi
alla Legge 10, dal computo metrico al certificato di ultimazione lavori.

**Consulta il catalogo online:** https://max3007.github.io/architettura-skill/

È l'adattamento al contesto normativo e professionale italiano del catalogo
americano [archaiflow-skills](https://github.com/DavidCho1999/archaiflow-skills)
(MIT). Non è una traduzione: gli strumenti legati al sistema statunitense (IBC,
ADA, zoning di New York, SF330, contratti AIA, MasterFormat) sono sostituiti dai
loro equivalenti italiani, e 18 strumenti sono nuovi (stato legittimo, vincoli
paesaggistici, pratica antincendio, CAM edilizia, Legge 10, bonus edilizi,
computo metrico, PSC, giornale dei lavori, catasto, disciplinare d'incarico…).
La corrispondenza completa è in [docs/MAPPATURA.md](docs/MAPPATURA.md).

## Installazione

**App Claude (Chat, Cowork, scheda Code).** Personalizza › Plugin › Aggiungi
marketplace, incolla:

```
max3007/architettura-skill
```

poi installa un bundle di area o un singolo strumento.

**Claude Code nel terminale.**

```
/plugin marketplace add max3007/architettura-skill
/plugin install normativa-urbanistica@architettura-skill
```

| Plugin | Area | Skill | Agenti | Comandi |
|---|---|---|---|---|
| `progettazione-tipologie` | Progettazione e tipologie | 36 | 19 | 1 |
| `normativa-urbanistica` | Normativa, urbanistica e sicurezza | 37 | 11 | 18 |
| `strutture-impianti` | Strutture e impianti | 18 | 7 | 5 |
| `involucro-energia` | Involucro, energia e sostenibilità | 28 | 3 | 7 |
| `appalto-cantiere` | Elaborati, appalto e direzione lavori | 34 | 9 | 17 |
| `studio-professionale` | Studio professionale e contratti | 24 | 2 | 6 |
| `architettura-completo` | Tutto il catalogo | 177 | 51 | 54 |

Ogni strumento è installabile anche da solo con il suo nome, ad esempio
`/plugin install stato-legittimo@architettura-skill`.

> Il bundle completo aggiunge a ogni sessione le descrizioni di tutti gli
> strumenti (circa 70.000 token). Conviene installare solo le aree che usi.

| | Chat | Cowork | Claude Code |
|---|---|---|---|
| Skill | Sì | Sì | Sì |
| Comandi | Come skill | Sì | Sì |
| Agenti | No | Sì | Sì |

Le skill in Chat richiedono l'esecuzione del codice attiva (Impostazioni ›
Funzionalità). Gli script per i PDF richiedono `pip install PyMuPDF`; gli altri
usano solo la libreria standard di Python.

## Il principio: la norma la porti tu

Gli strumenti di verifica non applicano soglie normative a memoria. Le norme
italiane cambiano spesso e convivono su tre livelli (Stato, Regione, Comune):
ogni limite arriva da un testo che l'utente fornisce ed è citato accanto al
risultato; le voci senza limite restano «non verificate». La skill
`profilo-normativo` registra una volta per progetto fonti e limiti, con articolo
e data, in `docs/profilo-normativo.md`, e le altre skill li rileggono.

Le eccezioni sono dichiarate: formule e costanti definitorie di testi di legge
(NTC 2018 per i parametri sismici, DM 17/06/2016 per il compenso) sono nello
script con il riferimento e l'invito a verificarle sul testo vigente.

## Struttura

```
skill/<nome>/SKILL.md        177 skill (formato Agent Skills), con scripts/ assets/ references/
agenti/<nome>.md             51 agenti (subagent di Claude Code)
comandi/<nome>/<nome>.md     54 comandi
.claude-plugin/marketplace.json   generato: 7 bundle + 282 plugin singoli
sito/                        sito di consultazione (statico, senza dipendenze)
docs/                        MAPPATURA.md (generato), OSSERVAZIONI.md
tools/build.py               validazione e generazione di marketplace, catalogo e sito
tools/test_script.py         test degli script
tools/registro.py            script condiviso dei registri (copiato nelle skill che lo usano)
tools/sorgenti/              generatori usati per scrivere agenti e comandi
```

Le cartelle si chiamano `skill/`, `agenti/`, `comandi/` e non `skills/`,
`agents/`, `commands/` di proposito: Claude Code carica sempre le cartelle
predefinite di un plugin, e con un marketplace a sorgente unica ogni plugin
installerebbe l'intero catalogo. Vedi [CONTRIBUIRE.md](CONTRIBUIRE.md).

## Sviluppo

```bash
python3 tools/build.py            # valida e rigenera marketplace, CATALOGO.md, MAPPATURA.md, sito/dati
python3 tools/build.py --check    # verifica che i file generati siano aggiornati (CI)
python3 tools/test_script.py      # test degli script
python3 -m http.server -d sito    # anteprima del sito su http://localhost:8000
```

## Avvertenze

Strumenti di supporto per professionisti abilitati. Non firmano, non
asseverano e non sostituiscono il progettista, il direttore dei lavori, il
professionista antincendio, il coordinatore per la sicurezza, il tecnico
competente in acustica né l'istruttoria degli enti. Ogni risultato va
verificato sulle norme vigenti applicabili al progetto.

## Licenza

MIT. Vedi [LICENSE](LICENSE) e [NOTICE](NOTICE) per l'attribuzione del progetto originale.
