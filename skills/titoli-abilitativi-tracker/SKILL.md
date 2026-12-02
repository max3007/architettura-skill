---
name: titoli-abilitativi-tracker
description: "Tiene un registro unico e datato di tutti i titoli, pareri, autorizzazioni, depositi e comunicazioni che un intervento richiede e del loro stato: CILA/CILAS, SCIA, SCIA alternativa, permesso di costruire, autorizzazione paesaggistica, parere Soprintendenza, valutazione progetto e SCIA antincendio VVF, autorizzazione o deposito sismico, pareri ASL/ATS, nulla osta enti gestori, comunicazione inizio e fine lavori, notifica preliminare, SCA agibilità, variazioni catastali. Usare per \"tracker pratiche\", \"che titoli servono\", \"scadenze del permesso\", \"stato delle pratiche\", \"conferenza dei servizi\". Calcola le scadenze solo dai termini che l'utente indica con la fonte."
license: MIT
metadata:
  titolo: "Titoli abilitativi tracker"
  sintesi: "Registro unico di titoli, pareri, depositi e scadenze dell'intervento"
  area: "normativa"
  tag: "Titoli abilitativi, Gestione progetto, Scadenze"
  sostituisce: "permit-tracker"
---

# Titoli abilitativi tracker

Un intervento medio in Italia tocca il SUE o il SUAP, spesso la Soprintendenza o
la commissione paesaggio, i Vigili del Fuoco, l'ufficio sismico regionale, l'ASL
e qualche ente gestore. Ognuno ha termini propri, e quando i termini si
intrecciano le scadenze si perdono. Questo registro le tiene tutte insieme.

## Ambito e limiti — leggere prima

**Cosa fa.** Crea `docs/titoli/registro.md` dal modello in `assets/`, con una
riga per atto: ente, tipo, numero di protocollo, data di presentazione, termine
del procedimento (con fonte), sospensioni per integrazioni, esito, scadenze a
valle (inizio lavori, fine lavori, validità, proroghe).

**Cosa non fa.** Non stabilisce quale titolo serve (lo prepara come domanda:
vedi `verifica-applicabilita`); non calcola termini a memoria; non presenta le
pratiche; non tiene conto di sospensioni feriali o proroghe straordinarie se non
indicate.

## Procedura

1. **Intervento.** Descrizione, categoria di intervento (art. 3 DPR 380),
   vincoli, attività soggette a VVF, zona sismica, enti coinvolti. Proponi la
   lista dei possibili atti come **domande** da confermare.
2. **Registro.** Per ogni atto confermato compila la riga. Il termine del
   procedimento va inserito con la fonte (articolo o modulo unificato
   regionale); senza fonte la scadenza resta `da verificare`.
3. **Eventi.** Ogni evento (richiesta integrazioni, preavviso di diniego,
   conferenza dei servizi, silenzio-assenso maturato, rilascio) si aggiunge in
   coda con data e documento; il termine si ricalcola e si scrive perché.
4. **Scadenze.** Vista ordinata delle prossime scadenze: inizio lavori entro,
   fine lavori entro, validità autorizzazione paesaggistica, rinnovo CPI,
   deposito della fine lavori strutturale, termine per la SCA.
5. **Riepilogo** per la riunione: cosa è bloccato, da chi, da quanto.

## Regole

- Le date si scrivono AAAA-MM-GG; ogni scadenza dice da quale evento e da quale
  norma deriva.
- Nulla si cancella: gli atti annullati o archiviati restano con lo stato.
- Il silenzio-assenso si registra come tale solo se la norma lo prevede per
  quell'atto; in caso di dubbio, `da verificare`.

## Errori da evitare

- Iniziare i lavori con il titolo edilizio ma senza l'autorizzazione sismica o
  paesaggistica che ne è presupposto.
- Dimenticare che le integrazioni sospendono o interrompono i termini in modo
  diverso secondo il procedimento.
- Perdere la scadenza della fine lavori e della SCA.

## Risorse

`assets/registro-titoli-modello.md` — modello del registro.
