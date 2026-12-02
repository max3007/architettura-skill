---
name: revisione-brief
description: "Interroga un brief di progetto o un Documento di Indirizzo alla Progettazione (DIP, D.Lgs. 36/2023 allegato I.7) per trovare lacune, contraddizioni e assunzioni non dichiarate: obiettivi, requisiti funzionali e prestazionali, programma, vincoli, budget e quadro economico, tempi, livelli di progettazione richiesti, criteri ambientali minimi, BIM, indagini disponibili. Usare per \"leggi il brief\", \"revisione del DIP\", \"cosa manca nel documento di indirizzo\", \"domande al committente\", \"il brief è coerente col budget?\". Scrive un rapporto in docs/brief/ con domande per il committente ordinate per impatto."
license: MIT
metadata:
  titolo: "Revisione brief e DIP"
  sintesi: "Trova lacune, contraddizioni e assunzioni del brief o del DIP"
  area: "progettazione"
  tag: "Avvio progetto, Programma, Lavori pubblici"
  sostituisce: "brief-review"
---

# Revisione brief e DIP

Ogni brief contiene almeno una contraddizione tra programma, budget e tempi. È
meglio trovarla prima del preventivo d'incarico che dopo il progetto di
fattibilità.

## Ambito e limiti — leggere prima

**Cosa fa.** Legge il documento, lo confronta con una griglia di temi, registra
lacune, contraddizioni e assunzioni, e formula le domande. Salva in
`docs/brief/` con indice.

**Cosa non fa.** Non riscrive il brief; non valuta la congruità economica senza
parametri di costo forniti (vedi `riconciliazione-budget`); non interpreta il
bando di gara (vedi `offerta-tecnica-builder`).

## Griglia

1. Obiettivi e priorità (dichiarati? ordinati?)
2. Programma funzionale (spazi, superfici, utenti, orari)
3. Requisiti prestazionali (energia, acustica, comfort, sicurezza, durabilità)
4. Vincoli (urbanistici, paesaggistici, sito, esistente)
5. Budget (lavori, somme a disposizione, IVA) e fonte di finanziamento
6. Tempi (progetto, autorizzazioni, gara, lavori, scadenze di finanziamento)
7. Livelli di progettazione e prestazioni richieste (PFTE, esecutivo, DL, CSE)
8. CAM edilizia, BIM, protocolli di sostenibilità
9. Indagini disponibili (rilievi, geologia, diagnostica, bonifiche)
10. Governance (chi decide, chi approva, interlocutori)

## Procedura

1. Indice: `python3 scripts/registro.py init --dir docs/brief --titolo "Revisioni del brief" --colonne "Data,Documento,Versione,Lacune,Contraddizioni,File"`
2. Leggi il documento; per ogni tema: `presente`, `parziale`, `assente`, con
   citazione.
3. **Contraddizioni**: coppie di affermazioni incompatibili (es. superficie
   richiesta e budget al m² implicito; scadenza di finanziamento e iter
   autorizzativo).
4. **Assunzioni non dichiarate**: ciò che il brief dà per scontato.
5. **Domande** per il committente, ordinate per impatto sul progetto e sul compenso.
6. Salva `docs/brief/AAAA-MM-GG-<documento>.md` e aggiorna l'indice.

## Regole

- Citazioni testuali con pagina.
- Domande chiuse dove possibile (sì/no, valore, scelta).

## Errori da evitare

- Accettare "budget da definire" in un DIP: senza budget non c'è livello di
  progettazione coerente.
