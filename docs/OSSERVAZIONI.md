# Osservazioni critiche e punti da migliorare

Documento redatto al termine dell'adattamento italiano del catalogo
[archaiflow-skills](https://github.com/DavidCho1999/archaiflow-skills).
Contiene tre parti: cosa è stato fatto e con quali scelte; i punti critici del
repository originale; i punti critici della versione italiana, cioè ciò che va
ancora migliorato prima di considerarla affidabile per l'uso professionale.
Chiude una tabella di priorità.

Data: 2 dicembre 2026. Versione del catalogo: 1.0.0.

---

## 1. Sintesi

| | Originale (USA) | Versione italiana |
|---|---|---|
| Skill | 163 | 177 (163 adattate, 14 nuove) |
| Agenti | 47 | 51 (47 adattati, 4 nuovi) |
| Comandi | 54 | 54 (tutti adattati) |
| File nel repository | 1.798 | 340 |
| Dimensione (senza `.git`) | 21 MB | 3,6 MB (di cui 0,6 MB di dati generati per il sito) |
| Plugin nel marketplace | 6 bundle + 264 singoli | 7 bundle + 282 singoli |
| Lunghezza media della `description` delle skill | 854 caratteri (massimo 1.024, il limite) | 638 caratteri (massimo 858) |
| Test automatici | nessuno | validazione del catalogo + 12 test sugli script, in CI |
| Sito di consultazione | archaiflow.com (non nel repository) | `sito/`, statico, pubblicato con GitHub Pages |

Ogni strumento dell'originale ha un corrispondente italiano
([MAPPATURA.md](MAPPATURA.md)). Gli strumenti legati al sistema statunitense
sono stati sostituiti dall'equivalente funzionale italiano (es. *NYC Zoning
Lookup* → `lettura-prg-comunale`; *SF330 Builder* → `requisiti-gara-builder`;
*Seismic Lookup* sul servizio USGS → `parametri-sismici` sul reticolo NTC 2018;
*Lookup CSI* → `/cerca-categoria-soa`). Sono stati aggiunti 18 strumenti che in
Italia servono e nell'originale non hanno equivalente: stato legittimo, vincoli
paesaggistici e culturali, pratica antincendio (DPR 151/2011), requisiti
igienico-sanitari, distanze legali, pratiche catastali, CAM edilizia, relazione
Legge 10, lettura APE, bonus edilizi, computo metrico, sicurezza in cantiere
(PSC), giornale dei lavori, disciplinare d'incarico, e quattro agenti
(funzionario della Soprintendenza, tecnico catastale, direttore dei lavori,
coordinatore per la sicurezza).

---

## 2. Scelte di impostazione

1. **Sorgente unica invece della triplicazione.** L'originale contiene ogni
   skill tre volte (`skills/`, `bundles/<area>/skills/`, `plugins/<nome>/skills/`).
   Qui ogni file esiste una volta e `tools/build.py` genera il marketplace con
   plugin `strict: false` che elencano i componenti.
2. **Cartelle `skill/`, `agenti/`, `comandi/<nome>/`.** Verificato con
   `claude plugin install` e `claude plugin details`: un plugin con sorgente
   `./` carica *sempre* le cartelle predefinite `skills/`, `agents/`,
   `commands/` oltre a quelle elencate, e i comandi elencati come singoli file
   non vengono caricati (vengono caricati se elencati come cartelle). Con i nomi
   predefiniti ogni plugin avrebbe installato l'intero catalogo; con questa
   struttura ogni bundle installa solo la propria area e ogni plugin singolo
   solo sé stesso (verificato su bundle, skill, agente e comando).
3. **Il principio dell'originale è mantenuto, con eccezioni dichiarate.** Le
   verifiche non applicano soglie a memoria. Sono però inclusi nel codice, con
   riferimento e avvertenza, le formule e le costanti definitorie di testi di
   legge liberamente riproducibili (NTC 2018 per l'interpolazione sismica e i
   coefficienti di sottosuolo; DM 17/06/2016 per il parametro P e le spese).
4. **Skill nuove dove l'Italia ha un problema che gli USA non hanno**: la
   legittimità dell'esistente, la sovrapposizione di tre livelli normativi, il
   peso degli enti di tutela, la contabilità dei lavori pubblici.
5. **Script condivisi.** I circa 30 script quasi identici dell'originale
   (`init_workspace.py`, `append_to_index.py`) sono stati sostituiti da un unico
   `registro.py`, copiato nelle skill che lo usano e controllato dalla CI.

---

## 3. Punti critici del repository originale

### 3.1 Struttura e manutenzione

- **Triplicazione dei contenuti.** 1.798 file e 21 MB per circa 4 MB di
  contenuto reale. Ogni correzione va fatta in tre posti, o si delega a un
  esportatore esterno.
- **Open source solo in uscita.** Il README dichiara che il repository è
  generato da una libreria privata e che le pull request vengono sovrascritte:
  non è possibile contribuire, né verificare come sono stati prodotti i testi.
- **Riferimenti a componenti inesistenti.** La licenza copre «la CLI e il sito
  sotto `web/`», che non sono nel repository; 15 file di provenienza citano un
  database Notion rimosso e un comando `npx archtmpl` non documentato.
- **Versioni tutte pre-release.** Le versioni `1.0.0-<hash>` sono, per il
  versionamento semantico, pre-release di 1.0.0: ordinamento e aggiornamenti
  automatici non si comportano come ci si aspetta, e ogni esportazione cambia
  tutte le versioni anche senza modifiche.
- **Nessun test e nessuna CI**, né sugli script né sulla validità del
  marketplace.

### 3.2 Coerenza dei contenuti

- **Due filosofie convivono.** Le skill più recenti dichiarano «nessuna soglia
  in questo file», mentre altre (es. `leed-tracker`) includono tabelle di
  punteggi e soglie; i comandi `test-*` vietano i valori a memoria ma impongono
  «solo inglese», «unità imperiali» e il rifiuto delle norme EN (34 comandi),
  in contraddizione con l'affermazione «funziona in qualsiasi giurisdizione».
- **Formati non omogenei.** I comandi usano campi di frontmatter non standard
  (`title`, `summary`, `tags`); 47 agenti fissano `model: sonnet`, scelta che
  invecchia con i modelli e che dovrebbe essere lasciata all'utente.
- **Sovrapposizioni che confondono l'attivazione.** Molte coppie e terne fanno
  cose vicine (`design-egress`, `test-egress`, `code-compliance-review`;
  `schedule-builder`, `schedule-extractor`, `schedule-reader`; `doc-reader` e
  `document-diff`). Con descrizioni lunghe e simili il modello può scegliere lo
  strumento sbagliato; non ci sono prove (eval) che misurino l'attivazione.

### 3.3 Costo e usabilità

- **Costo di contesto elevato.** Le descrizioni sono in media di 854 caratteri,
  molte al limite di 1.024. Installare un solo bundle aggiunge 12.000–14.000
  token a ogni sessione (misurato con `claude plugin details`); il catalogo
  completo, molto di più.
- **Il principio «zero valori» ha un costo per l'utente.** È la scelta giusta
  per la sicurezza, ma riduce la verifica a un confronto tra numeri che
  l'utente deve comunque cercare e incollare ogni volta. Negli USA è in parte
  giustificato (i codici ICC sono a pagamento); in Italia le leggi sono
  pubbliche e consultabili, e il bilanciamento può essere diverso (vedi 4.3).

---

## 4. Punti critici della versione italiana (da migliorare)

Questa sezione è la più importante: elenca i limiti del lavoro svolto.

### 4.1 Revisione professionale dei contenuti

I testi sono stati scritti in un'unica passata e **non sono ancora stati
rivisti da professionisti italiani**. Prima di un uso diffuso serve una
revisione per area da parte di: un architetto con esperienza di pratiche
edilizie e stato legittimo; un professionista antincendio; uno strutturista;
un termotecnico; un tecnico acustico; un direttore dei lavori di opere
pubbliche; un avvocato amministrativista. I riferimenti con il **rischio più
alto di imprecisione o di superamento**, da verificare per primi, sono:

| Tema | Riferimenti da verificare |
|---|---|
| Stato legittimo e sanatorie | DPR 380/2001 artt. 9-bis, 34-bis, 36, 36-bis come modificati dal DL 69/2024 (L. 105/2024) e successive modifiche; deroghe dell'art. 24 c. 5-bis |
| Contratti pubblici | D.Lgs. 36/2023 e correttivo (D.Lgs. 209/2024): numerazione e contenuti degli allegati I.7, I.9, II.12, II.14; artt. 57, 110, 120, 210, 215 |
| Prevenzione incendi | Codice (DM 3/8/2015 e modifiche), RTV vigenti, DM 8/11/2019 (impianti a gas), guida tecnica sulle facciate |
| Accessibilità | punti del DM 236/1989 citati (4.1.6, 4.1.10, 7.5, 8.0.2, 8.1.6, 8.1.10) |
| Energia | DM 26/6/2015 e schemi di relazione; recepimento della direttiva EPBD 2024/1275 (atteso nel 2026) |
| Norme tecniche | edizioni di UNI 10339, UNI EN 16798-1, UNI 11673-1, UNI 11367, UNI 11532, UNI 11292, UNI 7697, UNI 11235 |
| Professione | L. 49/2023 (equo compenso), DPR 137/2012 (polizza), L. 124/2017 (preventivo) |
| CAM | DM 23/6/2022 e aggiornamenti successivi |

Ogni skill dovrebbe riportare la **data di ultima verifica** dei riferimenti
(oggi assente) e un responsabile.

### 4.2 Script e formule

- Gli script con formule di legge (`parametri_sismici.py`, `compenso_dm2016.py`)
  sono verificati per **coerenza interna** (es. TR = 475 anni per lo SLV con VN
  50 e classe II; P = 0,03 + 10/V^0,4), **non contro casi ufficiali**. Vanno
  aggiunti test che confrontano i risultati con strumenti di riferimento
  (es. il foglio Spettri-NTC del Consiglio Superiore dei Lavori Pubblici, i
  calcolatori dei compensi degli Ordini) su almeno cinque casi reali.
- `parametri_sismici.py` richiede che l'utente fornisca i quattro nodi del
  reticolo: la tabella dei nodi (pubblica) potrebbe essere inclusa con la sua
  provenienza, eliminando il passaggio più soggetto a errore (scelta dei nodi e
  datum ED50/WGS84).
- Le spese del DM 17/06/2016 sono una misura massima: lo script la applica per
  intero salvo diversa indicazione; servirebbe un parametro esplicito.
- Lo script di confronto tra revisioni di tavole è derivato dall'originale e
  non è stato provato su set italiani reali (cartigli in basso a destra non
  sono una regola universale; le codifiche ISO 19650 lunghe vanno testate).

### 4.3 Il principio «la norma la porti tu»: troppo rigido per l'Italia?

In Italia leggi e decreti sono pubblici e consultabili gratuitamente
(Normattiva, Gazzetta Ufficiale, BUR, siti VVF). Si può quindi passare da «zero
valori» a **pacchetti di riferimento verificati**: estratti dei testi di legge
più usati (DPR 380, DM 1444/68, DM 5/7/75, DM 236/89, parti del Codice di
prevenzione incendi, DM 26/6/2015) con fonte, data di estrazione e un controllo
periodico automatico di vigenza. Le norme UNI/CEI restano escluse (protette da
diritto d'autore). Questo renderebbe le verifiche molto più utili senza perdere
la tracciabilità.

### 4.4 Differenze regionali

Il catalogo è nazionale. In edilizia, urbanistica, sismica, energia,
paesaggio, strutture sanitarie e commercio le **regole regionali** cambiano
procedimenti e limiti (20 Regioni e 2 Province autonome). Servono pacchetti
regionali, a partire dalle Regioni con più professionisti (Lombardia, Lazio,
Campania, Veneto, Emilia-Romagna, Piemonte, Toscana, Sicilia), con modulistica
unificata, varianti essenziali, recupero dei sottotetti, invarianza idraulica,
autorizzazione sismica.

### 4.5 Uniformità e profondità dei testi

- Le skill italiane sono molto più brevi dell'originale (in media 2,4 KB contro
  7,9 KB per `SKILL.md`). È in parte una scelta di costo di contesto, ma alcune skill di progettazione
  (es. `progetto-bagno`, `progetto-ingresso`, `studio-concept`) sono più
  procedure che metodi: andrebbero arricchite con esempi e casi tipo.
- Gli agenti per tipologia e gli specialisti sono stati scritti con una
  struttura comune (persona, sei lenti, cosa non fai, formato). La struttura
  garantisce coerenza ma rende le voci simili tra loro; andrebbero
  differenziate con casi tipici, errori frequenti del settore ed esempi di
  risposta.
- I 12 comandi di verifica (`/verifica-*`) hanno lo stesso schema. Valutare se
  unirli in un unico `/verifica` con l'oggetto come argomento: meno strumenti,
  meno collisioni di attivazione, meno contesto.

### 4.6 Costo di contesto e attivazione

- Il bundle completo aggiunge circa 69.000 token a ogni sessione, un bundle di
  area 8.000–16.000 (misurato). Le descrizioni sono già più corte
  dell'originale, ma possono scendere a 300–400 caratteri spostando i dettagli
  nel corpo della skill.
- **Mancano le eval di attivazione**: un insieme di richieste reali in italiano
  («serve la CILA per spostare un tramezzo?», «il terrazzo del vicino mi
  allaga», «quanto chiedo per un PFTE?») con lo strumento atteso, da eseguire
  con `claude plugin eval` a ogni modifica.
- Alcuni nomi mescolano italiano e inglese (`builder`, `tracker`, `mock-up`,
  `security`). È voluto (termini d'uso comune negli studi) ma va deciso una
  volta per tutte.

### 4.7 Integrazioni assenti

Le verifiche diventerebbero molto più affidabili con connettori (server MCP)
verso fonti pubbliche: testi normativi (Normattiva, formato Akoma Ntoso),
geoportali regionali e nazionali (vincoli, PAI/PGRA, SITAP, Vincoli in Rete),
reticolo sismico, prezzari regionali in formato aperto, dati climatici
UNI 10349. Mancano anche strumenti di lettura dei modelli IFC (es.
IfcOpenShell) per le skill BIM.

### 4.8 Responsabilità, deontologia e dati

- La legge italiana sull'intelligenza artificiale (L. 132/2025) prevede, per
  le professioni intellettuali, l'uso dell'IA solo come supporto e
  l'informazione al cliente: va verificato il testo e aggiunta una skill o una
  sezione che aiuti a rispettarlo (es. clausola nel disciplinare d'incarico).
- I documenti dei committenti contengono dati personali: servono indicazioni
  su GDPR e segreto professionale quando si caricano atti, planimetrie e
  verbali.
- Le avvertenze sono presenti, ma le skill che preparano asseverazioni o
  dichiarazioni (stato legittimo, barriere architettoniche, Legge 10) dovrebbero
  chiedere esplicitamente conferma che le verifiche siano state eseguite dal
  firmatario.

### 4.9 Sito e pubblicazione

- Il sito usa la navigazione con `#`: le singole schede non sono indicizzabili
  dai motori di ricerca. Generare in `build.py` una pagina HTML statica per
  ogni strumento risolverebbe e migliorerebbe la condivisione dei link.
- I dati del sito sono un unico JSON da circa 640 KB: va bene oggi, ma con più
  contenuti conviene un indice leggero e il testo caricato su richiesta.
- GitHub Pages va attivato nelle impostazioni del repository (sorgente: GitHub
  Actions) perché il workflow `sito.yml` pubblichi il sito.

### 4.10 Processo

- Manca un **registro delle modifiche** (CHANGELOG) e una politica di versione
  per plugin.
- Serve un **processo di aggiornamento normativo**: un controllo periodico
  delle fonti citate (es. trimestrale) e un'etichetta «riferimenti verificati
  il …» per skill.
- I generatori in `tools/sorgenti/` hanno prodotto agenti e comandi; da ora i
  file in `agenti/` e `comandi/` sono la fonte. Se si rigenera, le modifiche
  manuali vanno perse: decidere se mantenere i generatori o eliminarli.

---

## 5. Priorità consigliate

| # | Intervento | Impatto | Sforzo |
|---|---|---|---|
| 1 | Revisione professionale dei riferimenti a rischio (tabella 4.1) e data di verifica per skill | Alto | Medio |
| 2 | Test degli script contro casi ufficiali (sismica, compensi) | Alto | Basso |
| 3 | Eval di attivazione in italiano e riduzione delle descrizioni | Alto | Medio |
| 4 | Pacchetti di riferimento con testi di legge pubblici e controllo di vigenza | Alto | Medio |
| 5 | Pacchetti regionali (prime 4 Regioni) | Alto | Alto |
| 6 | Attivazione di GitHub Pages e pagine statiche per strumento | Medio | Basso |
| 7 | Unificazione dei comandi `/verifica-*` | Medio | Basso |
| 8 | Arricchimento di agenti e skill di progettazione con casi ed esempi | Medio | Alto |
| 9 | Connettori MCP verso fonti pubbliche (Normattiva, geoportali) | Alto | Alto |
| 10 | Sezione su IA e deontologia (L. 132/2025, GDPR) e CHANGELOG | Medio | Basso |
