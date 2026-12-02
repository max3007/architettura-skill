"""Sorgente dei comandi (slash command). Eseguito una tantum per generare comandi/<nome>/<nome>.md."""
from pathlib import Path

VERIFICA_VINCOLI = [
    "Nessun valore normativo da memoria: ogni limite è una citazione testuale del testo incollato o recuperato con autorizzazione, con atto, articolo e versione.",
    "Esito binario rispetto al testo citato: CONFORME, NON CONFORME, AL LIMITE (entro la tolleranza dichiarata) o NON VERIFICABILE. Niente \"dovrebbe andare\".",
    "Recupero online solo su autorizzazione esplicita, da fonti ufficiali (Normattiva, Gazzetta Ufficiale, BUR, sito del Comune, sito VVF), indicando URL e data.",
    "Se la norma locale (regolamento edilizio, d'igiene, NTA, legge regionale) può essere più restrittiva, chiedila: senza, il risultato è incompleto e lo dice.",
    "Blocco di avvertenze sempre presente, anche quando l'esito è positivo.",
]
SPIEGA_VINCOLI = [
    "Spiega solo il testo fornito; ciò che non c'è non si aggiunge, si segnala come domanda.",
    "Linguaggio semplice ma preciso: condizioni ed eccezioni non si tolgono per semplificare.",
    "Cita sempre il punto del testo da cui viene ogni affermazione.",
]
REDAZIONE_VINCOLI = [
    "Testo pronto da inviare, in italiano formale ma leggibile; nessun dato inventato (date, protocolli, importi, nomi): i mancanti restano tra <parentesi angolari>.",
    "Riferimenti precisi a contratto, elaborati e revisioni.",
    "Mai ammettere responsabilità o rinunciare a diritti senza segnalarlo all'utente.",
]

C = []
def cmd(**k): C.append(k)

# ---------------- normativa: verifiche puntuali
for name, sost, tit, sint, oggetto, dati, fonti in [
 ("verifica-esodo", "test-egress", "Verifica esodo", "Una domanda sull'esodo: conforme, non conforme o al limite",
  "una singola grandezza del sistema d'esodo (numero di vie d'esodo, lunghezza d'esodo, corridoio cieco, larghezza di vie e uscite)",
  ["grandezza da verificare", "valore di progetto con unità", "profilo di rischio Rvita e misure antincendio presenti", "affollamento del compartimento"],
  "Codice di prevenzione incendi capitolo S.4 e RTV applicabile, oppure regola tecnica tradizionale"),
 ("verifica-affollamento", "test-occupant-load", "Verifica affollamento", "Calcola l'affollamento quando hai già la riga della tabella",
  "l'affollamento di un locale o di un'area a partire dalla densità o dal criterio di una tabella fornita",
  ["destinazione e superficie (con tipo di superficie)", "densità o criterio con la riga della tabella", "eventuale affollamento dichiarato"],
  "Codice di prevenzione incendi S.4 (densità di affollamento), RTV, regole tecniche tradizionali"),
 ("verifica-resistenza-fuoco", "test-fire-rating", "Verifica resistenza al fuoco", "La classe di resistenza al fuoco richiesta per un elemento",
  "la classe di resistenza al fuoco richiesta (R, REI, EI) per un elemento strutturale o di compartimentazione e il confronto con quella documentata",
  ["elemento e funzione (portante, separante)", "livello di prestazione e carico d'incendio specifico di progetto, o regola prescrittiva", "classe documentata e documento"],
  "Codice di prevenzione incendi S.2 e S.3, RTV, DM 16/02/2007 per la classificazione"),
 ("verifica-compartimento", "test-allowable-area", "Verifica compartimento", "La superficie massima di un compartimento antincendio",
  "la superficie massima ammessa per un compartimento antincendio in funzione di quota dei piani, profilo di rischio e misure presenti",
  ["superficie del compartimento", "quota del piano (fuori terra o interrato)", "profilo di rischio e misure (es. rivelazione, controllo fumi, sprinkler)"],
  "Codice di prevenzione incendi S.3 e tabelle relative, RTV"),
 ("verifica-accessibilita", "test-ada", "Verifica accessibilità", "Controllo puntuale di una misura per l'accessibilità",
  "una singola misura per il superamento delle barriere architettoniche (luce netta di porte, spazi di manovra, altezze di comandi, corrimano, accostamenti)",
  ["elemento e misura di progetto", "livello richiesto (accessibilità, visitabilità, adattabilità) e tipo di edificio"],
  "DM 236/1989 (criteri e specifiche), DPR 503/1996, leggi regionali e regolamenti"),
 ("verifica-rampa", "test-ramp", "Verifica rampa", "Pendenza, ripiani e corrimano di una rampa",
  "una rampa pedonale: pendenza longitudinale e trasversale, larghezza, ripiani di sosta, cordoli, corrimano",
  ["dislivello e sviluppo orizzontale (pendenza calcolata)", "larghezza netta", "lunghezza dei tratti e dei ripiani", "corrimano e protezioni"],
  "DM 236/1989 (rampe), DPR 503/1996, regolamento edilizio"),
 ("verifica-scala", "test-stair", "Verifica scala", "Geometria di una scala quando hai già il testo della norma",
  "la geometria di una rampa di scale: alzata, pedata, relazione tra le due, larghezza, gradini per rampa, pianerottoli, parapetti",
  ["dislivello tra pavimenti finiti e numero di alzate", "pedata e larghezza netta", "uso della scala (parti comuni, esodo, interna, luogo di lavoro)"],
  "DM 236/1989, regolamento edilizio, Codice di prevenzione incendi S.4, D.Lgs. 81/2008 allegato IV"),
 ("verifica-indici", "test-far", "Verifica indici urbanistici", "Indice, copertura, altezza e distanze di un progetto",
  "gli indici urbanistico-edilizi di un progetto: indice fondiario o di utilizzazione, rapporto di copertura, altezza, distanze, permeabilità",
  ["superficie fondiaria (catastale e rilevata)", "SL/volume, superficie coperta, altezza di progetto con le definizioni usate", "esistente legittimo"],
  "NTA del piano comunale, regolamento edilizio con le definizioni uniformi del RET, DM 1444/1968"),
 ("verifica-standard-urbanistici", "test-open-space", "Verifica standard urbanistici", "Dotazioni di standard e aree da cedere o monetizzare",
  "le dotazioni di standard urbanistici o di servizi richieste da un intervento (aree a verde, parcheggi pubblici, servizi) e la loro cessione o monetizzazione",
  ["tipo di intervento e destinazione", "carico urbanistico (abitanti teorici o superfici)", "aree previste in cessione"],
  "DM 1444/1968, legge urbanistica regionale, piano dei servizi o NTA, delibere comunali sulla monetizzazione"),
 ("verifica-parcheggi", "test-parking", "Verifica parcheggi", "Dotazione di parcheggi e posti riservati",
  "la dotazione di parcheggi pertinenziali e pubblici e il numero di posti riservati alle persone con disabilità",
  ["metodo di calcolo richiesto (per volume, superficie, unità, superficie di vendita)", "dati di progetto", "posti e superfici previsti"],
  "L. 122/1989, NTA, regolamento edilizio, norme regionali sul commercio, DM 236/1989 per i posti riservati"),
 ("verifica-rapporto-aeroilluminante", "count-loading-berths", "Verifica rapporto aeroilluminante", "Superficie finestrata apribile rispetto al pavimento, locale per locale",
  "il rapporto tra superficie finestrata apribile e superficie del pavimento (e l'altezza dei locali) per locali abitabili e di lavoro",
  ["superficie utile del locale", "serramenti: dimensioni e parte apribile", "altezza netta o media"],
  "regolamento locale d'igiene, regolamento edilizio, DM 5/7/1975, D.Lgs. 81/2008 allegato IV per i luoghi di lavoro"),
 ("conta-servizi-igienici", "count-plumbing-fixtures", "Conta servizi igienici", "Numero di servizi igienici richiesti dalla tabella che fornisci",
  "il numero minimo di servizi igienici e lavabi per un'attività (luoghi di lavoro, locali pubblici, scuole, impianti sportivi, ristorazione)",
  ["attività e numero di utenti (lavoratori per sesso, pubblico, alunni)", "regola di calcolo dalla fonte"],
  "D.Lgs. 81/2008 allegato IV, regolamento locale d'igiene, norme per l'edilizia scolastica, norme CONI, requisiti ASL"),
]:
    cmd(name=name, area="normativa", sost=sost, titolo=tit, sintesi=sint, tag="Verifica",
        arg="<grandezza o elemento> <valori di progetto> [Comune]",
        desc=f"Verifica puntuale di {oggetto} contro il testo normativo che l'utente incolla o autorizza a recuperare da fonte ufficiale: esito conforme, non conforme o al limite, con margine e citazione testuale. Non contiene valori normativi.",
        intro=f"Verifica rapida di {oggetto}. Il comando non contiene limiti: ogni numero di riferimento viene dal testo che fornisci, citato testualmente.",
        ingressi=dati + ["Comune e Regione, per la norma locale", "testo della norma: incollato, oppure autorizzazione a recuperarlo da fonte ufficiale"],
        passi=["Riassumi in una riga i dati ricevuti.",
               f"Indica dove si trova la regola (senza numeri): {fonti}.",
               "Acquisisci il testo: incollato, o recuperato con autorizzazione (mostra URL e data) e fattelo confermare come pertinente.",
               "Esegui il calcolo mostrando i passaggi e confronta con la soglia citata.",
               "Riporta l'esito con margine e le avvertenze."],
        output=f"""# {tit} — <oggetto>

**Dati:** <valori con unità>
**Regola applicabile:** <atto, articolo, versione> — <fonte: incollato / URL e data>

> <testo citato>

| Grandezza | Progetto | Limite citato | Calcolo | Esito | Margine |
|---|---|---|---|---|---|

## Avvertenze
- Verifica singola, non una verifica completa del progetto.
- Limiti presi dal testo citato; nessun valore da memoria.
- Verificare la norma locale più restrittiva e la versione vigente alla data di presentazione.""",
        vincoli=VERIFICA_VINCOLI)

# ---------------- normativa: spiegazioni e lettere
cmd(name="spiega-norma", area="normativa", sost="explain-code", titolo="Spiega norma", sintesi="Un articolo di legge o di regolamento in parole semplici",
    tag="Spiegazione, Normativa", arg="<testo dell'articolo o riferimento> [contesto del progetto]",
    desc="Spiega in italiano semplice un articolo di legge, decreto, regolamento o regola tecnica incollato dall'utente: cosa chiede, a chi, a quali condizioni, con quali eccezioni, e cosa significa per il progetto indicato. Non integra il testo a memoria.",
    intro="Rende leggibile un articolo senza perderne le condizioni. Per scomporlo in requisiti verificabili usa la skill `lettura-norma`.",
    ingressi=["testo dell'articolo con atto, numero e versione", "contesto: tipo di intervento e progetto (facoltativo)"],
    passi=["Identifica atto e versione; se manca la data della versione, chiedila.", "Spiega in 5–10 righe: obbligo, destinatari, condizioni, eccezioni, conseguenze.", "Applica al contesto, se fornito: cosa cambia per il progetto.", "Elenca i rinvii ad altri testi non forniti e le ambiguità."],
    output="# <atto, articolo>\n\n**In breve:** <una frase>\n\n**Cosa chiede:** …\n**A chi e quando:** …\n**Eccezioni:** …\n**Per il tuo progetto:** …\n\n**Rinvii non letti:** …\n**Punti ambigui:** …",
    vincoli=SPIEGA_VINCOLI)
cmd(name="spiega-nta", area="normativa", sost="explain-zoning", titolo="Spiega NTA", sintesi="Un articolo delle norme tecniche del piano, applicato al tuo lotto",
    tag="Spiegazione, Urbanistica", arg="<testo dell'articolo delle NTA> <lotto e intervento>",
    desc="Spiega in parole semplici un articolo delle Norme Tecniche di Attuazione del piano urbanistico comunale (PRG, PGT, PUC, PI, PO) applicato al lotto e all'intervento indicati: cosa si può fare, con quali parametri e procedure, quali rinvii a definizioni del regolamento edilizio contano.",
    intro="Per domande più ampie sul piano usa la skill `lettura-prg-comunale`; per la scheda completa del lotto `sintesi-urbanistica`.",
    ingressi=["testo dell'articolo (e definizioni richiamate)", "lotto, zona, intervento"],
    passi=["Identifica piano, articolo, versione e stato (vigente/adottato).", "Spiega destinazioni, parametri, modalità di intervento.", "Applica al lotto e all'intervento.", "Segnala rinvii a definizioni e norme generali non forniti."],
    output="# NTA art. <n> — <titolo>\n\n**In breve:** …\n**Destinazioni:** …\n**Parametri (citati):** …\n**Modalità di intervento:** …\n**Per il tuo lotto:** …\n**Da verificare:** …",
    vincoli=SPIEGA_VINCOLI)
cmd(name="spiega-servitu", area="normativa", sost="explain-easement", titolo="Spiega servitù", sintesi="Cosa fa una servitù al progetto",
    tag="Spiegazione, Due diligence", arg="<testo dell'atto o descrizione> [progetto]",
    desc="Spiega cosa una servitù o un vincolo di natura privata (servitù di passaggio, di veduta, di elettrodotto, di acquedotto, di non edificare, convenzioni tra confinanti) trascritta in un atto o indicata nel rilievo comporta per ciò che si può costruire: area interessata, obblighi e divieti, durata, possibilità di modifica o estinzione (codice civile artt. 1027 ss.), documenti da verificare.",
    intro="Le servitù non compaiono nelle NTA ma possono bloccare un progetto quanto un vincolo pubblico.",
    ingressi=["testo dell'atto o della nota di trascrizione, o descrizione dal rilievo", "progetto o intenzione"],
    passi=["Identifica tipo di servitù, fondo dominante e servente, titolo.", "Area e contenuto: cosa è vietato, cosa è obbligatorio.", "Effetto sul progetto.", "Cosa verificare (visure ipotecarie, atti di provenienza) e con chi (notaio, legale)."],
    output="# Servitù — <tipo>\n\n**Titolo:** …\n**Contenuto:** …\n**Effetto sul progetto:** …\n**Da verificare:** …",
    vincoli=SPIEGA_VINCOLI + ["Non è un parere legale: per modifiche o estinzioni serve un legale o un notaio."])
cmd(name="spiega-geotecnica", area="normativa", sost="explain-soils", titolo="Spiega geotecnica", sintesi="Una raccomandazione della relazione geologica in parole semplici",
    tag="Spiegazione, Fondazioni", arg="<passaggio della relazione> [domanda]",
    desc="Spiega in parole semplici un passaggio della relazione geologica o geotecnica (falda, categoria di sottosuolo, liquefazione, fondazioni raccomandate, cedimenti, scavi e sostegni, prescrizioni per il cantiere) e cosa comporta per il progetto architettonico e per il committente, in costi e tempi.",
    intro="Per una lettura completa della relazione usa la skill `revisione-relazione-geologica`.",
    ingressi=["passaggio della relazione con pagina", "domanda dell'utente o del committente"],
    passi=["Spiega il passaggio senza tecnicismi inutili.", "Conseguenze per il progetto (quote, interrati, fondazioni).", "Conseguenze per costi e tempi, se deducibili.", "Domande da porre al geologo."],
    output="# Cosa dice la relazione — <tema>\n\n**In breve:** …\n**Per il progetto:** …\n**Per costi e tempi:** …\n**Domande al geologo:** …",
    vincoli=SPIEGA_VINCOLI)
cmd(name="cerca-pericolosita-idraulica", area="normativa", sost="lookup-flood-zone", titolo="Cerca pericolosità idraulica", sintesi="Pericolosità idraulica e geomorfologica del lotto, con la fonte",
    tag="Rischi, Urbanistica", arg="<Comune, indirizzo o foglio e mappale>",
    desc="Individua dove verificare la pericolosità idraulica e geomorfologica di un lotto (Piano di Gestione del Rischio Alluvioni, Piano di Assetto Idrogeologico dell'Autorità di bacino distrettuale, piattaforma IdroGEO dell'ISPRA, geoportali regionali, studi comunali) e registra la classe, la fonte e le norme d'uso che ne derivano per il progetto. Recupera dati online solo con autorizzazione.",
    intro="La classe di pericolosità determina limiti a interrati, quote d'imposta e destinazioni. Il comando non deduce la classe: la legge dalla fonte.",
    ingressi=["localizzazione del lotto (coordinate o riferimento catastale)", "autorizzazione a consultare fonti online o estratti forniti"],
    passi=["Elenca le fonti competenti per il territorio.", "Registra per ciascuna: classe, scenario, data della cartografia, link.", "Individua le norme d'attuazione del piano applicabili alla classe (testo da fornire).", "Effetti sul progetto e prossimi passi (studio di compatibilità idraulica?)."],
    output="# Pericolosità idraulica e geomorfologica — <lotto>\n\n| Fonte | Classe / scenario | Data | Link o estratto |\n|---|---|---|---|\n\n**Norme d'attuazione applicabili:** <citazione>\n**Effetti sul progetto:** …\n**Da fare:** …",
    vincoli=["Nessuna classe dichiarata senza fonte consultata.", "Recupero online solo su autorizzazione, con URL e data.", "Le norme del piano di bacino prevalgono sugli strumenti comunali: segnalarlo."])
cmd(name="scrivi-lettera-ente", area="normativa", sost="draft-letter", titolo="Scrivi lettera all'ente", sintesi="Una lettera o PEC a Comune, SUE/SUAP, VVF o Soprintendenza",
    tag="Corrispondenza, Titoli abilitativi", arg="<ente> <oggetto> <scopo>",
    desc="Redige una comunicazione formale a un ente (SUE/SUAP del Comune, ufficio urbanistica, Comando VVF, Soprintendenza, ASL, Genio Civile, ente gestore): richiesta di parere preventivo, sollecito, istanza di accesso agli atti (L. 241/1990), comunicazione di avvio o fine lavori, trasmissione di integrazioni, richiesta di proroga, osservazioni. Riferimenti alla pratica, oggetto chiaro, richiesta precisa, allegati.",
    intro="Le comunicazioni agli enti vanno via PEC o portale: devono essere brevi, riferite alla pratica e con una richiesta precisa.",
    ingressi=["ente e ufficio", "pratica (numero, protocollo, data)", "scopo e richiesta", "allegati"],
    passi=["Scegli il tipo di comunicazione e verifica se esiste un modulo obbligatorio (in tal caso, segnalalo).", "Redigi oggetto, premessa minima, richiesta, termini richiamati (con norma citata dall'utente), allegati.", "Controlla tono e completezza."],
    output="**Oggetto:** <pratica n. …, prot. … — richiesta di …>\n\nAll'<ente, ufficio>\n\n<testo>\n\nAllegati: …\n\n<luogo, data> — <firma del tecnico, con qualifica e ordine>",
    vincoli=REDAZIONE_VINCOLI)

# ---------------- progettazione
cmd(name="confronta-volumetrie", area="progettazione", sost="test-massing", titolo="Confronta volumetrie", sintesi="Opzioni di massa confrontate per SL, altezza e superficie netta",
    tag="Fattibilità, Calcolo", arg="<opzioni con dimensioni> [limiti del lotto]",
    desc="Confronta più opzioni di massa per lo stesso lotto calcolando superficie lorda (secondo la definizione indicata), volume, altezza, numero di piani, superficie coperta, superficie netta stimata con coefficiente dichiarato, e rispetto dei limiti forniti (indice, copertura, altezza, distanze). Restituisce una tabella comparativa.",
    intro="Per la capacità massima del lotto usa la skill `verifica-capacita-lotto`; questo comando confronta opzioni già disegnate.",
    ingressi=["per ogni opzione: impronte per piano e altezze di interpiano", "definizioni di superficie e volume usate", "limiti del lotto con fonte", "coefficiente netto/lordo"],
    passi=["Calcola per opzione: SL, volume, superficie coperta, altezza, piani, netta.", "Confronta con i limiti forniti.", "Tabella e osservazioni."],
    output="| Opzione | SL | Volume | Sup. coperta | Altezza | Piani | Netta stimata | Limiti rispettati? |\n|---|---|---|---|---|---|---|---|",
    vincoli=["Definizioni e limiti dichiarati con fonte.", "Coefficienti dichiarati come ipotesi."])

# ---------------- strutture-impianti
for name, sost, tit, sint, desc, intro, ing, passi, out in [
 ("confronta-sistemi-strutturali", "compare-structural-system", "Confronta sistemi strutturali", "Sistemi strutturali affiancati per ciò che fanno all'architettura",
  "Affianca sistemi strutturali alternativi (c.a. gettato in opera, prefabbricato, acciaio, legno lamellare o X-lam, misto, muratura armata) sui criteri che contano per l'architettura: luci e altezze strutturali, ingombri dei pilastri e dei setti, flessibilità della pianta, comportamento sismico e regolarità, resistenza al fuoco e protezioni, acustica, tempi di cantiere, carbonio incorporato, costi relativi (da dati forniti).",
  "Il confronto serve a decidere con lo strutturista, non al suo posto.",
  ["programma e maglia prevista", "luci e carichi principali", "criteri e pesi del committente"],
  ["Per ogni sistema, valori o giudizi per criterio con fonte o ipotesi.", "Tabella e sensibilità ai pesi.", "Domande per lo strutturista."],
  "| Criterio | Peso | Sistema A | Sistema B | Sistema C | Note |\n|---|---|---|---|---|---|"),
 ("spiega-percorso-carichi", "explain-load-path", "Spiega percorso dei carichi", "Come scendono i carichi dalla copertura alle fondazioni",
  "Descrive in parole semplici il percorso dei carichi verticali e orizzontali in un edificio o in una parte (copertura, solai, travi, pilastri, setti, fondazioni), individua trasferimenti e discontinuità e cosa succede se si apre un varco, si toglie un muro o si aggiunge un piano.",
  "Utile per spiegare al committente o al team perché un muro non si può togliere senza intervento.",
  ["piante e sezioni o descrizione della struttura", "modifica prevista (facoltativa)"],
  ["Descrivi il percorso verticale, poi quello orizzontale (sisma, vento).", "Individua discontinuità e trasferimenti.", "Effetto della modifica e cosa chiedere allo strutturista."],
  "# Percorso dei carichi — <edificio>\n\n**Verticali:** …\n**Orizzontali:** …\n**Punti critici:** …\n**Effetto della modifica:** …"),
 ("spiega-schema-quadro", "explain-panel-schedule", "Spiega schema del quadro", "Cosa significa uno schema elettrico per l'architettura",
  "Legge uno schema di quadro elettrico o una tabella dei circuiti e spiega cosa significa per l'architettura: dimensioni e posizione del quadro e spazi di manovra, circuiti per locale e punti di utilizzo, potenze rilevanti, linee dedicate (pompe di calore, induzione, ricarica), protezioni differenziali, linee di sicurezza e loro percorsi.",
  "Non verifica il progetto elettrico (CEI 64-8): ne estrae ciò che serve alla progettazione architettonica.",
  ["schema o tabella del quadro", "piante con la posizione del quadro"],
  ["Spiega struttura e circuiti.", "Estrai requisiti di spazio e posizione.", "Segnala incoerenze con le piante."],
  "# Quadro <sigla>\n\n**Cosa alimenta:** …\n**Spazio richiesto:** …\n**Incoerenze con le piante:** …"),
 ("spiega-schema-montanti", "explain-riser-diagram", "Spiega schema dei montanti", "Uno schema verticale degli impianti e dove non coincide con le piante",
  "Legge uno schema verticale degli impianti (montanti idrici, scarichi, gas, canne fumarie, colonne elettriche e dati, canali) e lo confronta con le piante: cavedi attraversati, spostamenti tra piani, diametri e ingombri, ispezioni, compartimentazioni attraversate.",
  "Gli schemi verticali sono il punto in cui gli impianti si allineano o si spostano: trova dove non coincidono con le piante.",
  ["schema dei montanti", "piante dei piani coinvolti"],
  ["Elenca i montanti e i piani serviti.", "Verifica la posizione in ogni pianta.", "Segnala spostamenti, cavedi mancanti, attraversamenti non trattati."],
  "| Montante | Piani | Cavedio | Coerente con le piante? | Nota |\n|---|---|---|---|---|"),
 ("dimensiona-cavedio", "size-shaft", "Dimensiona cavedio", "Somma ciò che deve stare in un cavedio, più lo spazio per posarlo e ispezionarlo",
  "Somma gli ingombri di tutto ciò che passa in un cavedio impiantistico (tubazioni con isolamento, canali, colonne di scarico, canne fumarie, cavi e passerelle, distanze tra reti diverse) con i dati forniti, aggiunge gli spazi per montaggio, staffaggi e ispezione, e verifica la compartimentazione (cavedio compartimentato o sigillature a ogni solaio).",
  "Il cavedio sottodimensionato è un problema irreversibile: si decide al preliminare.",
  ["elenco delle reti con dimensioni (diametri, isolamenti, sezioni)", "distanze minime tra reti indicate dagli impiantisti", "accesso per ispezione"],
  ["Somma per lato della sezione con le distanze.", "Aggiungi montaggio e ispezione.", "Indica la soluzione antincendio del cavedio."],
  "| Rete | Dimensione | Isolamento | Ingombro | Distanze | Totale |\n|---|---|---|---|---|---|\n\n**Sezione netta minima:** … × …  **Ispezioni:** …  **Compartimentazione:** …"),
]:
    cmd(name=name, area="strutture-impianti", sost=sost, titolo=tit, sintesi=sint, tag="Coordinamento, Spiegazione" if name.startswith("spiega") else "Coordinamento, Calcolo",
        arg="<documenti o dati> [domanda]", desc=desc, intro=intro, ingressi=ing, passi=passi, output=out,
        vincoli=["Nessun valore tecnico da memoria: dimensioni e dati vengono da schede, tavole o consulenti.", "Il risultato supporta il coordinamento e non sostituisce il progettista dell'impianto o della struttura."])

# ---------------- involucro
cmd(name="calcola-trasmittanza", area="involucro-energia", sost="lookup-r-value", titolo="Calcola trasmittanza", sintesi="Trasmittanza U di una stratigrafia dai λ che fornisci",
    tag="Energia, Calcolo", arg="<stratigrafia: spessori e conduttività> [tipo di elemento e flusso]",
    desc="Calcola la trasmittanza termica U di una stratigrafia opaca (UNI EN ISO 6946): somma delle resistenze dei singoli strati s/λ, resistenze superficiali interna ed esterna per la direzione del flusso, intercapedini d'aria con resistenza fornita, correzioni dichiarate; con conduttività e resistenze prese da schede tecniche o norme indicate dall'utente. Mostra tutti i passaggi.",
    intro="Calcolo semplice e trasparente, utile per confronti e predimensionamenti. Ponti termici e strati disomogenei richiedono metodi specifici.",
    ingressi=["strati dall'interno all'esterno: materiale, spessore (m), λ (W/mK) con fonte", "resistenze superficiali Rsi e Rse con fonte (dipendono dalla direzione del flusso)", "eventuali intercapedini o strati con resistenza R dichiarata"],
    passi=["Calcola R = s/λ per ogni strato.", "Somma Rtot = Rsi + ΣR + Rse.", "U = 1/Rtot.", "Mostra il contributo percentuale di ogni strato."],
    output="| Strato | s (m) | λ (W/mK) | R (m²K/W) | Fonte |\n|---|---|---|---|---|\n| Rsi | | | | |\n| … | | | | |\n| Rse | | | | |\n\n**Rtot =** … m²K/W  **U =** … W/m²K",
    vincoli=["Nessun λ o resistenza da memoria.", "Arrotondamenti dichiarati; nessuna correzione non richiesta.", "Per strati disomogenei (telai, travetti, fissaggi) segnalare che serve il metodo appropriato."])
cmd(name="verifica-trasmittanza-limite", area="involucro-energia", sost="test-energy", titolo="Verifica trasmittanza limite", sintesi="Un elemento contro il limite della tua zona climatica",
    tag="Energia, Verifica", arg="<elemento> <U di progetto> <zona climatica> <tipo di intervento>",
    desc="Confronta la trasmittanza di un elemento (parete, copertura, pavimento, divisorio, serramento) con il limite applicabile per zona climatica, tipo di intervento e anno, dalla tabella del DM 26/6/2015 o della norma regionale che l'utente fornisce. Esito con margine.",
    intro="Per l'elenco completo delle verifiche usa `zona-climatica` e `relazione-legge-10`.",
    ingressi=["elemento e U di progetto (con calcolo o fonte)", "zona climatica", "tipo di intervento", "tabella dei limiti incollata"],
    passi=["Individua la riga della tabella (elemento, zona, intervento, anno) e citala.", "Confronta e calcola il margine.", "Avvertenze."],
    output="| Elemento | U progetto | Limite (riga citata) | Esito | Margine |\n|---|---|---|---|---|",
    vincoli=VERIFICA_VINCOLI)
cmd(name="verifica-serramento", area="involucro-energia", sost="test-glazing", titolo="Verifica serramento", sintesi="Uw e fattore solare di un serramento contro i limiti forniti",
    tag="Energia, Verifica", arg="<serramento: Uw, ggl+sh, dimensioni> <zona> <tipo di intervento>",
    desc="Verifica un serramento rispetto ai limiti di trasmittanza Uw e di trasmittanza di energia solare totale (vetro più schermatura) applicabili per zona climatica e tipo di intervento, da tabelle fornite (DM 26/6/2015, norme regionali, requisiti per incentivi), e segnala i requisiti di posa e di sicurezza dei vetri da verificare a parte.",
    intro="Il valore Uw dipende dalle dimensioni del serramento: usa quello calcolato per la dimensione reale o di riferimento dichiarata.",
    ingressi=["Uw e sua base (dimensione, scheda o calcolo UNI EN ISO 10077)", "ggl+sh o fattore solare con schermatura", "orientamento", "tabelle dei limiti incollate"],
    passi=["Cita le righe dei limiti.", "Confronta Uw e fattore solare.", "Segnala verifiche collegate: posa (UNI 11673), sicurezza vetri, acustica."],
    output="| Grandezza | Progetto | Limite citato | Esito | Margine |\n|---|---|---|---|---|",
    vincoli=VERIFICA_VINCOLI)
cmd(name="spiega-trasmittanza", area="involucro-energia", sost="explain-u-value", titolo="Spiega trasmittanza", sintesi="Cosa significa la U di un elemento e cosa la muove",
    tag="Energia, Spiegazione", arg="<stratigrafia o valore U> [domanda]",
    desc="Spiega in parole semplici cosa significa la trasmittanza U di un elemento, quali strati la determinano, quanto conta rispetto ai limiti e ai consumi, e cosa la cambia (spessori, materiali, ponti termici), anche per spiegarlo al committente.",
    intro="Per il calcolo usa `/calcola-trasmittanza`.",
    ingressi=["stratigrafia o valore", "domanda"],
    passi=["Spiega la grandezza e l'unità.", "Indica gli strati che contano di più.", "Effetti di possibili modifiche."],
    output="**Cosa significa:** …\n**Cosa la determina qui:** …\n**Cosa la migliorerebbe:** …",
    vincoli=SPIEGA_VINCOLI)
cmd(name="spiega-freno-vapore", area="involucro-energia", sost="explain-vapor-retarder", titolo="Spiega freno al vapore", sintesi="A cosa serve uno strato di controllo del vapore, qui",
    tag="Involucro, Spiegazione", arg="<stratigrafia> [clima e uso]",
    desc="Spiega cosa fa uno strato di controllo del vapore (barriera, freno, freno igrovariabile) nella stratigrafia indicata, se è al posto giusto rispetto al clima e all'umidità interna, cosa succede se manca o è interrotto, e quando serve una verifica (Glaser o dinamica).",
    intro="Per la verifica numerica usa `verifica-condensa`.",
    ingressi=["stratigrafia con sd o μ degli strati", "clima e uso dei locali"],
    passi=["Spiega la funzione nello specifico pacchetto.", "Valuta la posizione.", "Rischi e verifiche consigliate."],
    output="**Funzione:** …\n**Posizione:** corretta / da verificare / errata — perché\n**Rischi:** …\n**Verifica consigliata:** …",
    vincoli=SPIEGA_VINCOLI)
cmd(name="confronta-stratigrafie", area="involucro-energia", sost="compare-assembly", titolo="Confronta stratigrafie", sintesi="Più stratigrafie affiancate sui criteri che scegli",
    tag="Involucro, Decisioni", arg="<stratigrafie> <criteri>",
    desc="Affianca due o più stratigrafie d'involucro sui criteri indicati dall'utente (trasmittanza, sfasamento o trasmittanza periodica, spessore, peso, reazione al fuoco, isolamento acustico, rischio condensa, costo, carbonio incorporato, CAM, durabilità), con valori da schede e calcoli dichiarati.",
    intro="Per una variante su un progetto già definito usa `confronto-involucro`.",
    ingressi=["stratigrafie complete dall'interno all'esterno, con spessori", "criteri e pesi scelti dal decisore", "schede dei materiali (λ, μ, densità, classe di reazione al fuoco, EPD se disponibile)"],
    passi=["Fissa criteri e pesi prima di compilare la tabella.", "Per ogni stratigrafia ricava i valori con fonte: calcolo (`/calcola-trasmittanza`, `verifica-condensa`), scheda o rapporto di prova.", "Compila la tabella e segnala i criteri dove una stratigrafia non raggiunge un requisito cogente (eliminatorio).", "Osservazioni su posa, nodi e manutenzione che la tabella non mostra."],
    output="| Criterio | A | B | C | Fonte |\n|---|---|---|---|---|",
    vincoli=["Valori da schede o calcoli dichiarati, mai da memoria."])
cmd(name="dimensiona-griglia", area="involucro-energia", sost="size-louver", titolo="Dimensiona griglia", sintesi="Superficie di una griglia o presa d'aria dalla portata e dai dati del produttore",
    tag="Involucro, Impianti, Calcolo", arg="<portata> <velocità o perdita ammessa> <dati della griglia>",
    desc="Calcola la superficie lorda di una griglia di presa o espulsione d'aria in facciata o di un'apertura di ventilazione di un locale tecnico: portata, velocità di attraversamento ammessa o perdita di carico (dati dell'impiantista o del produttore), area libera percentuale della griglia, protezione dalla pioggia; e ne valuta l'impatto in facciata.",
    intro="Le griglie diventano grandi quando l'area libera è bassa: decidere il modello prima del prospetto.",
    ingressi=["portata in m³/h o m³/s", "velocità frontale o sull'area libera ammessa", "area libera % del modello scelto"],
    passi=["Area libera richiesta = Q / v.", "Area lorda = area libera / percentuale libera.", "Dimensioni proposte e impatto in prospetto."],
    output="**Area libera:** … m²  **Area lorda:** … m²  **Dimensioni:** … × …  **Nota sul prospetto:** …",
    vincoli=["Velocità e area libera da impiantista o scheda, non da memoria."])

# ---------------- cantiere
for name, sost, tit, sint, tag, arg, desc, intro, ing, passi, out, vinc in [
 ("verbale-sopralluogo", "create-site-visit-report", "Verbale di sopralluogo", "Un verbale di visita in cantiere con foto e osservazioni",
  "Direzione lavori, Cantiere", "<data> <presenti> <osservazioni e foto>",
  "Redige il verbale di una visita in cantiere della direzione lavori o del progettista: data e ora, presenti, condizioni, lavorazioni in corso, osservazioni numerate con foto e posizione, non conformità rilevate, disposizioni impartite, documenti richiesti, prossima visita.",
  "Un verbale scritto il giorno stesso vale più di dieci ricordi.",
  ["data, ora, presenti, condizioni meteo", "osservazioni e foto", "disposizioni"],
  ["Ordina le osservazioni per area.", "Distingui osservazioni, non conformità e disposizioni.", "Collega le foto."],
  "# Verbale di sopralluogo n. <n> — <data>\n\nPresenti: …\n\n| # | Area | Osservazione | Foto | Tipo | Azione | Entro |\n|---|---|---|---|---|---|---|\n\nDisposizioni: …\nProssima visita: …", REDAZIONE_VINCOLI),
 ("lettera-trasmissione", "create-transmittal", "Lettera di trasmissione", "Il foglio che accompagna un invio di elaborati",
  "Elaborati, Corrispondenza", "<destinatario> <elaborati e revisioni> <scopo>",
  "Prepara la lettera di trasmissione di un pacchetto di elaborati: destinatario, scopo (per approvazione, per costruzione, per informazione, per deposito), elenco elaborati con codice, titolo, revisione e data, mezzo di invio, richiesta di riscontro.",
  "Collega l'invio al `registro-elaborati`.",
  ["destinatario", "elaborati con revisione", "scopo e mezzo"],
  ["Compila l'elenco dal registro.", "Indica lo scopo.", "Aggiorna il registro delle emissioni."],
  "# Trasmissione n. <n> — <data>\n\nA: …  Scopo: …  Mezzo: …\n\n| Codice | Titolo | Rev. | Data |\n|---|---|---|---|\n\nSi prega di dare riscontro entro …", REDAZIONE_VINCOLI),
 ("ordine-di-servizio", "draft-asi", "Ordine di servizio", "Un'istruzione della DL all'impresa senza variazioni di costo o tempo",
  "Direzione lavori, Corrispondenza", "<oggetto> <istruzione> <riferimenti>",
  "Redige un ordine di servizio del direttore dei lavori all'impresa per chiarimenti esecutivi o istruzioni che non modificano costo e tempi contrattuali: riferimenti a elaborati e capitolato, istruzione precisa, termine, dichiarazione che l'ordine non comporta variazioni, richiesta di sottoscrizione per ricevuta (nei lavori pubblici secondo DM 49/2018).",
  "Se l'istruzione modifica costi o tempi, usa `/ordine-variante`.",
  ["oggetto", "istruzione", "elaborati e articoli di riferimento"],
  ["Verifica che non ci siano effetti su costo e tempo; se ci sono, fermati e segnala.", "Redigi l'ordine con riferimenti.", "Spazio per firma dell'impresa per ricevuta."],
  "# Ordine di servizio n. <n>\n\nCantiere: …  Data: …\nOggetto: …\nRiferimenti: …\n\nSi dispone: …\n\nIl presente ordine non comporta variazioni di importo né di tempo contrattuale.\n\nIl DL ________  L'impresa (per ricevuta) ________", REDAZIONE_VINCOLI),
 ("ordine-variante", "draft-ccd", "Ordine di variante", "Disporre una modifica prima che costo e tempo siano concordati",
  "Direzione lavori, Varianti", "<modifica> <motivo> <urgenza>",
  "Redige la disposizione con cui la direzione lavori ordina una modifica urgente prima che importo e tempi siano concordati, nei limiti previsti dal contratto e, per i lavori pubblici, dalla disciplina delle varianti (D.Lgs. 36/2023) e dei nuovi prezzi: descrizione, motivo dell'urgenza, criteri provvisori di contabilizzazione, riserva di quantificazione, termini per la proposta dell'impresa, autorizzazioni del committente o del RUP necessarie.",
  "Verifica prima con `revisione-variante` che la modifica sia ammissibile e autorizzata.",
  ["modifica e motivo", "autorizzazioni del committente/RUP", "criteri provvisori"],
  ["Controlla autorizzazioni e ammissibilità (segnala se mancano).", "Redigi la disposizione.", "Registra in `varianti-tracker`."],
  "# Disposizione di variante n. <n>\n\nOggetto: …\nMotivo e urgenza: …\nAutorizzazione: <atto del committente/RUP>\nLavorazioni: …\nContabilizzazione provvisoria: …\nL'impresa presenterà la propria quantificazione entro …", REDAZIONE_VINCOLI),
 ("nota-revisione-elaborati", "draft-bulletin", "Nota di revisione elaborati", "La lettera che accompagna una revisione o un'integrazione al progetto",
  "Elaborati, Varianti", "<revisione> <elaborati modificati> <motivo>",
  "Redige la nota che accompagna l'emissione di una revisione di elaborati (in gara: chiarimento o rettifica; in cantiere: revisione di progetto): elenco delle modifiche per elaborato con riferimento alle nuvolette, motivo, effetti attesi su costi, tempi e altre discipline, elaborati sostituiti.",
  "Usa `confronto-tavole` per verificare che tutte le modifiche siano elencate.",
  ["elaborati e revisione", "modifiche", "motivo"],
  ["Elenca le modifiche per elaborato.", "Dichiara effetti attesi o assenza di effetti.", "Indica elaborati sostituiti."],
  "# Revisione <x> — <data>\n\n| Elaborato | Rev. | Modifica | Nuvoletta | Effetti |\n|---|---|---|---|---|\n\nElaborati sostituiti: …", REDAZIONE_VINCOLI),
 ("scrivi-richiamo-tavola", "draft-callout", "Scrivi richiamo in tavola", "Il testo dentro un richiamo o un'etichetta di tavola",
  "Elaborati", "<elemento> <cosa deve dire>",
  "Scrive il testo di un richiamo, un'etichetta o una nota locale in tavola: materiale o prodotto con prestazione, riferimento al capitolato e al dettaglio, misura o quota se serve, in forma breve e univoca, coerente con il vocabolario del progetto.",
  "Un richiamo deve dire una cosa sola e rimandare al resto.",
  ["elemento", "informazione da dare", "riferimenti a capitolato e dettagli"],
  ["Scegli il termine coerente con capitolato e abachi.", "Scrivi il testo breve.", "Aggiungi i rimandi."],
  "<TESTO DEL RICHIAMO> — vd. cap. art. <n>, det. <codice>", ["Termini coerenti con capitolato e abachi.", "Niente prescrizioni nel richiamo che contraddicano il capitolato."]),
 ("nota-generale-tavola", "draft-general-note", "Nota generale di tavola", "Una nota generale che dica qualcosa, sulla tavola giusta",
  "Elaborati, Capitolati", "<tema> <set di tavole>",
  "Scrive una nota generale per un set di tavole (quote, tolleranze, prevalenze tra documenti, coordinamento con impianti e strutture, verifiche in opera) che dica qualcosa di verificabile e stia sulla tavola giusta, evitando le note di rito che non si applicano o contraddicono il capitolato.",
  "Le note generali copiate da altri progetti sono una fonte classica di riserve.",
  ["tema", "set e tavola di destinazione", "capitolato"],
  ["Verifica che il tema non sia già nel capitolato (evita doppioni contraddittori) e quale documento prevale.", "Scrivi la nota in forma verificabile: chi fa cosa, con quale tolleranza, con quale verifica.", "Indica la tavola di destinazione (prima tavola della disciplina o tavola delle note generali) e le tavole che la richiamano.", "Elimina dal set le note superate o duplicate segnalandole."],
  "NOTA <n> — <testo>", ["Niente note generiche di rito.", "Coerenza con il capitolato."]),
 ("stato-avanzamento-lavori", "draft-payment-application", "Stato di avanzamento lavori", "SAL e certificato di pagamento dalle misure",
  "Direzione lavori, Contabilità", "<contratto> <misure o percentuali> <SAL precedenti>",
  "Imposta uno stato di avanzamento lavori e il relativo certificato di pagamento: lavori eseguiti per voce (a misura dal libretto delle misure, a corpo per percentuali sulle categorie), importi progressivi, ribasso, oneri della sicurezza, ritenute di legge e contrattuali, recupero dell'anticipazione, importo del certificato, controlli di coerenza con giornale e contabilità.",
  "Le regole (ritenute, anticipazioni, soglie di emissione) vengono dal contratto e dalla norma applicabile forniti dall'utente.",
  ["contratto con importi e regole", "misure o percentuali", "SAL precedenti e pagamenti"],
  ["Calcola i lavori a misura e a corpo.", "Applica ribasso, sicurezza, ritenute, recuperi (regole citate).", "Verifica coerenza e scrivi il certificato."],
  "| Categoria/voce | Importo contrattuale | % o quantità | Progressivo | Precedente | Questo SAL |\n|---|---|---|---|---|---|\n\nRitenute: …  Recupero anticipazione: …  **Importo del certificato:** …",
  ["Ogni regola di calcolo cita contratto o norma.", "Nessun importo inventato: i dati mancanti restano tra <parentesi>."]),
 ("risposta-chiarimento", "draft-rfi-response", "Risposta a richiesta di chiarimento", "Rispondere senza regalare perimetro, costi o tempi",
  "Direzione lavori, Corrispondenza", "<richiesta> <risposta tecnica>",
  "Redige la risposta della direzione lavori o del progettista a una richiesta di chiarimento dell'impresa: risposta tecnica precisa con riferimenti, dichiarazione esplicita sugli effetti (nessuna variazione di importo e tempo, oppure rimando alla procedura di variante), elaborati integrativi, termini.",
  "Una risposta che modifica il progetto senza dirlo è una variante non governata.",
  ["richiesta di chiarimento", "risposta tecnica", "riferimenti"],
  ["Rispondi alla domanda e solo a quella.", "Dichiara gli effetti.", "Registra in `richieste-chiarimento-tracker`."],
  "# Risposta alla richiesta n. <n>\n\nRisposta: …\nRiferimenti: …\nEffetti: la presente risposta costituisce chiarimento e non comporta variazioni di importo né di tempo. / La modifica sarà gestita con …", REDAZIONE_VINCOLI),
 ("voce-capitolato", "draft-spec-snippet", "Voce di capitolato", "Un articolo di capitolato per un prodotto o una lavorazione",
  "Capitolati", "<prodotto o lavorazione> <prestazioni richieste>",
  "Scrive un articolo di capitolato speciale per un prodotto o una lavorazione: descrizione, prestazioni misurabili con norma di prova e classe, requisiti CAM se applicabili, documenti da presentare (scheda, DoP, certificati), campionature, modalità di posa e norme di posa, prove e controlli, criteri di accettazione, misurazione e contabilizzazione.",
  "Negli appalti pubblici le specifiche non possono indicare marchi senza 'o equivalente'.",
  ["prodotto o lavorazione", "prestazioni con norma e classe", "uso"],
  ["Scrivi le prestazioni come requisiti verificabili.", "Elenca documenti e prove.", "Aggiungi posa, accettazione, misurazione."],
  "## Art. <n> — <titolo>\n\n1. Descrizione …\n2. Prestazioni …\n3. Documentazione …\n4. Campionatura …\n5. Posa …\n6. Controlli e accettazione …\n7. Misurazione …",
  ["Prestazioni misurabili con norma ed edizione.", "Nessuna norma citata a memoria senza verifica dell'edizione: segnalare da verificare."]),
 ("certificato-ultimazione-lavori", "draft-substantial-completion", "Certificato di ultimazione lavori", "Il certificato, e la verifica che la data dichiarata sia reale",
  "Direzione lavori, Chiusura lavori", "<data proposta> <stato dei lavori>",
  "Redige il certificato di ultimazione dei lavori della direzione lavori dopo la constatazione in contraddittorio, verificando che la data sia reale: lavorazioni effettivamente ultimate, lavorazioni di piccola entità non incidenti sull'uso ammesse con termine per completarle (se il contratto o la norma lo prevedono), confronto con il termine contrattuale per penali o premi.",
  "La data del certificato ha effetti su penali, collaudo e garanzie.",
  ["data proposta dall'impresa", "esito della visita", "lavorazioni residue", "termine contrattuale"],
  ["Verifica lo stato e le residue (`lista-lavorazioni-residue`).", "Calcola ritardo o anticipo rispetto al termine.", "Redigi il certificato."],
  "# Certificato di ultimazione lavori\n\nIn data <…>, in contraddittorio con …, si è constatato che i lavori sono stati ultimati in data <…>, salvo le lavorazioni di piccola entità elencate in allegato da completare entro <…>.\nTermine contrattuale: …  Ritardo/anticipo: …", REDAZIONE_VINCOLI),
 ("spiega-offerta", "explain-bid", "Spiega offerta", "Separa costi reali e trasferimenti di rischio nel testo di un'offerta",
  "Costi, Spiegazione", "<testo dell'offerta>",
  "Legge le condizioni e le note di un'offerta d'impresa o di fornitore e separa i costi reali dalle clausole che spostano rischi sul committente (esclusioni, 'salvo diversa indicazione', prezzi validi fino a, revisione prezzi, oneri a carico del committente, tempi condizionati), traducendole in linguaggio chiaro.",
  "Per il confronto tra più offerte usa `analisi-offerte`.",
  ["testo dell'offerta"], ["Estrai condizioni e note.", "Classifica: costo, esclusione, rischio trasferito.", "Domande da porre."],
  "| Clausola | Significato | Tipo | Effetto | Domanda |\n|---|---|---|---|---|", SPIEGA_VINCOLI),
 ("spiega-tavola", "explain-drawing", "Spiega tavola", "Un dettaglio, una sezione o un richiamo in parole semplici",
  "Elaborati, Spiegazione", "<tavola o dettaglio> [domanda]",
  "Spiega in parole semplici un dettaglio costruttivo, una sezione o un richiamo di una tavola: cosa rappresenta, strati e materiali, sequenza di costruzione, funzione di ogni elemento, per il committente, un collaboratore junior o l'impresa.",
  "Per una lettura completa della tavola usa `lettura-tavola`.",
  ["tavola o dettaglio", "domanda e destinatario"], ["Descrivi cosa rappresenta.", "Spiega strati e funzioni nell'ordine di costruzione.", "Segnala ciò che non è leggibile."],
  "**Cosa rappresenta:** …\n**Strati (dall'interno):** …\n**Come si costruisce:** …\n**Da chiarire:** …", SPIEGA_VINCOLI),
 ("spiega-capitolato", "explain-spec", "Spiega capitolato", "Un articolo di capitolato in parole semplici",
  "Capitolati, Spiegazione", "<articolo del capitolato> [domanda]",
  "Spiega in parole semplici un articolo del capitolato speciale d'appalto: cosa richiede all'impresa, quali prestazioni e prove, quali documenti, chi approva e quando, cosa succede se non è rispettato, e le ambiguità che potrebbero generare contestazioni.",
  "Per la revisione completa usa `revisione-capitolato`.",
  ["articolo", "domanda"], ["Spiega obblighi e prestazioni.", "Indica controlli e documenti.", "Segnala ambiguità."],
  "**In breve:** …\n**Obblighi:** …\n**Controlli:** …\n**Ambiguità:** …", SPIEGA_VINCOLI),
 ("spiega-timbro-approvazione", "explain-stamp", "Spiega timbro di approvazione", "Cosa ti impegna il timbro su una campionatura o un costruttivo",
  "Campionature, Responsabilità", "<testo del timbro> [contesto]",
  "Spiega cosa comporta il timbro o la formula con cui la direzione lavori o il progettista esamina una campionatura o un costruttivo d'officina ('visto', 'approvato', 'approvato con osservazioni', 'nessuna osservazione'), cosa trasferisce e cosa no in termini di responsabilità, e propone una formula prudente coerente con il contratto.",
  "Il timbro non deve trasformare l'esame in assunzione di responsabilità sul progetto costruttivo dell'impresa.",
  ["testo del timbro", "contratto o capitolato sul tema"], ["Spiega il significato.", "Confronta con il contratto.", "Proponi la formula."],
  "**Significato:** …\n**Rischi:** …\n**Formula proposta:** «…»", SPIEGA_VINCOLI + ["Non è un parere legale."]),
 ("cerca-prezzo", "lookup-cost", "Cerca prezzo", "Un prezzo unitario o parametrico, citato con la fonte",
  "Costi, Prezzari", "<lavorazione o tipologia> <regione> [anno]",
  "Trova un prezzo unitario (voce di prezzario regionale) o un costo parametrico (euro/m² per tipologia) da una fonte che l'utente fornisce o autorizza a consultare (prezzario regionale vigente, prezzari DEI, banche dati dello studio, consuntivi), riportando codice, descrizione, unità, prezzo, anno e note di applicazione.",
  "Un prezzo senza fonte e anno non è un prezzo.",
  ["lavorazione o tipologia", "regione e anno", "fonte o autorizzazione a consultarla"],
  ["Individua la voce più pertinente e alternative.", "Riporta descrizione completa e note di capitolo.", "Segnala differenze tra voce e lavorazione reale."],
  "| Fonte | Anno | Codice | Descrizione | U.M. | Prezzo | Note |\n|---|---|---|---|---|---|---|",
  ["Mai prezzi da memoria.", "Fonte, anno e codice sempre presenti; consultazione online solo su autorizzazione."]),
 ("cerca-categoria-soa", "lookup-csi", "Cerca categoria SOA", "La categoria OG/OS di una lavorazione, per qualificazione e subappalti",
  "Appalto, Gare", "<lavorazione o elenco lavorazioni>",
  "Individua la categoria di opere generali (OG) o specializzate (OS) del sistema di qualificazione delle imprese di lavori pubblici a cui appartiene una lavorazione, sulla base delle declaratorie dell'allegato al codice dei contratti vigente fornite dall'utente: utile per categoria prevalente e scorporabili, qualificazione obbligatoria, subappalto, struttura del computo.",
  "Sostituisce lo strumento americano di ricerca del codice MasterFormat (CSI), che in Italia non ha equivalente.",
  ["lavorazioni", "declaratorie delle categorie (testo fornito)"], ["Confronta le lavorazioni con le declaratorie.", "Proponi categoria e motivazione citando la declaratoria.", "Segnala casi dubbi (es. OG1 vs OS specialistiche)."],
  "| Lavorazione | Categoria proposta | Declaratoria citata | Note |\n|---|---|---|---|",
  ["Categorie solo dalle declaratorie fornite, con citazione.", "Classifiche e soglie dal testo vigente."]),
]:
    cmd(name=name, area="cantiere", sost=sost, titolo=tit, sintesi=sint, tag=tag, arg=arg, desc=desc, intro=intro, ingressi=ing, passi=passi, output=out, vincoli=vinc)

# ---------------- studio
for name, sost, tit, sint, tag, arg, desc, intro, ing, passi, out, vinc in [
 ("richiesta-prestazioni-aggiuntive", "draft-additional-services", "Richiesta prestazioni aggiuntive", "Chiedere le prestazioni aggiuntive prima di farle, non dopo",
  "Compensi, Committente", "<prestazione> <motivo> <compenso>",
  "Redige la richiesta al committente di autorizzare prestazioni non comprese nell'incarico (varianti richieste, revisioni oltre quelle previste, nuove pratiche, consulenze, assistenze) prima di eseguirle: descrizione, perché non è inclusa (citando il disciplinare), compenso e tempi, conseguenze della mancata autorizzazione sui tempi del progetto, richiesta di accettazione scritta.",
  "Le prestazioni fatte prima dell'accordo sono quelle che non vengono pagate.",
  ["prestazione", "articolo del disciplinare", "compenso e metodo"], ["Verifica che non sia inclusa.", "Redigi la richiesta.", "Registra in `compensi-tracker`."],
  "Oggetto: <progetto> — richiesta di autorizzazione a prestazioni aggiuntive\n\n<testo>\n\nCompenso: …  Tempi: …\nPer accettazione: ________", REDAZIONE_VINCOLI),
 ("scrivi-email", "draft-email", "Scrivi email", "L'email di progetto, e se dovrebbe essere un'email",
  "Comunicazione", "<destinatario> <scopo> [contesto]",
  "Scrive un'email o una PEC di progetto chiara (oggetto con codice progetto, una richiesta per email, scadenze, allegati) e prima verifica se il canale è giusto: decisioni con effetti su costi, tempi o responsabilità richiedono PEC o comunicazione formale; questioni delicate richiedono una telefonata prima.",
  "Una buona email si capisce dall'oggetto e dalle prime due righe.",
  ["destinatario", "scopo", "contesto"], ["Valuta il canale.", "Scrivi oggetto e testo.", "Proponi follow-up."],
  "**Canale consigliato:** email / PEC / telefonata prima\n**Oggetto:** [<codice>] …\n\n<testo>", REDAZIONE_VINCOLI),
 ("bozza-preventivo", "draft-proposal", "Bozza preventivo", "Un preventivo d'onorario che dice cosa non è incluso",
  "Compensi, Contratti", "<incarico> <prestazioni> <compenso>",
  "Redige il preventivo scritto per un incarico professionale (obbligatorio ai sensi della L. 124/2017 e dell'ordinamento professionale): prestazioni per fase, esclusioni esplicite, compenso con spese, contributo previdenziale e IVA, tempi e dipendenze, estremi della polizza RC, validità. Coerente con l'equo compenso quando applicabile.",
  "Per il disciplinare completo usa `disciplinare-incarico-builder`; per il calcolo `calcolo-compenso`.",
  ["incarico", "prestazioni", "compenso"], ["Struttura per fasi.", "Esclusioni esplicite.", "Condizioni essenziali."],
  "# Preventivo — <incarico>\n\n| Fase | Prestazioni | Compenso |\n|---|---|---|\n\nEscluso: …\nSpese, contributo, IVA: …\nPolizza RC: …\nValidità: …", REDAZIONE_VINCOLI),
 ("spiega-clausola-contratto", "explain-aia", "Spiega clausola di contratto", "Una clausola letta dalle tre parti: committente, progettista, impresa",
  "Contratti, Spiegazione", "<testo della clausola> [contratto]",
  "Spiega una clausola di un contratto d'appalto o d'incarico leggendola dal punto di vista del committente, del progettista/DL e dell'impresa: cosa prevede, chi la usa e a cosa serve, rischi per ciascuna parte, rapporto con il codice civile o il codice dei contratti (testo fornito), modifiche ragionevoli.",
  "Sostituisce lo strumento americano sui contratti AIA: in Italia i contratti tipo sono diversi (appalto privato, contratti pubblici, disciplinari d'incarico).",
  ["clausola", "tipo di contratto"], ["Spiega la clausola.", "Leggila per le tre parti.", "Proponi modifiche."],
  "| Parte | Lettura | Rischio | Modifica proposta |\n|---|---|---|---|", SPIEGA_VINCOLI + ["Non è un parere legale."]),
 ("spiega-polizza", "explain-coi", "Spiega polizza", "Cosa dimostra un certificato di polizza, e cosa no",
  "Rischi, Contratti", "<certificato o polizza> [requisito del contratto]",
  "Spiega un certificato o una polizza ricevuta (RC professionale, CAR, RCT/O, cauzione, fideiussione, decennale postuma): soggetti, oggetto, massimali, franchigie, durata e retroattività, esclusioni rilevanti, se soddisfa il requisito del contratto, e cosa il certificato non dimostra (pagamento del premio, condizioni complete).",
  "Un certificato riassume, non sostituisce la polizza.",
  ["certificato o polizza", "requisito contrattuale"], ["Estrai i dati.", "Confronta con il requisito.", "Elenca cosa chiedere."],
  "| Voce | Richiesto | Certificato | Esito |\n|---|---|---|---|\n\nNon dimostrato: …  Da chiedere: …", SPIEGA_VINCOLI + ["Non è consulenza assicurativa."]),
 ("report-settimanale", "generate-weekly-report", "Report settimanale", "Lo stato del progetto in una pagina",
  "Gestione progetto, Comunicazione", "<progetto> [periodo]",
  "Genera il report settimanale di progetto dal registro di progetto e dagli altri registri in docs/ (titoli, varianti, chiarimenti, compensi): fatto nella settimana, decisioni prese, decisioni attese da chi e entro quando, rischi aperti, scadenze delle prossime due settimane, stato economico se richiesto.",
  "Un report utile fa vedere in trenta secondi cosa serve dal lettore.",
  ["progetto", "periodo", "destinatario"], ["Leggi i registri.", "Sintetizza.", "Evidenzia le decisioni richieste al destinatario."],
  "# Report <progetto> — settimana <n>\n\n**Serve da te:** …\n**Fatto:** …\n**Decisioni prese:** …\n**Rischi:** …\n**Prossime scadenze:** …",
  ["Solo dati presenti nei registri o forniti.", "Le decisioni richieste vanno in cima."]),
]:
    cmd(name=name, area="studio", sost=sost, titolo=tit, sintesi=sint, tag=tag, arg=arg, desc=desc, intro=intro, ingressi=ing, passi=passi, output=out, vincoli=vinc)


def q(s):
    return s.replace('"', '\\"')


def render(c):
    ing = "\n".join(f"- {x}" for x in c["ingressi"])
    passi = "\n".join(f"{i}. {x}" for i, x in enumerate(c["passi"], 1))
    vinc = "\n".join(f"- {x}" for x in c["vincoli"])
    return f"""---
description: "{q(c['desc'])}"
argument-hint: "{q(c['arg'])}"
titolo: "{q(c['titolo'])}"
sintesi: "{q(c['sintesi'])}"
area: {c['area']}
tag: "{c['tag']}"
sostituisce: "{c['sost']}"
---

# {c['titolo']}

{c['intro']}

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

{ing}

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

{passi}

## Formato di output

```markdown
{c['output']}
```

## Vincoli

{vinc}
"""


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[2] / "comandi"
    out.mkdir(exist_ok=True)
    for c in C:
        (out / c["name"]).mkdir(exist_ok=True)
        (out / c["name"] / f"{c['name']}.md").write_text(render(c), encoding="utf-8")
    print(len(C), "comandi scritti")
