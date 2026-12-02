---
name: studio-fasi-esecutive
description: "Pianifica le fasi di costruzione attorno a un edificio che resta in uso (scuola, ospedale, ufficio, condominio abitato, negozio): sequenza delle aree di cantiere, percorsi separati per utenti e lavori, uscite d'emergenza e compartimenti provvisori, impianti da mantenere in funzione, rumore e polveri, accessi dei mezzi, durata di ogni fase e trasferimenti temporanei. Coordina con il PSC (D.Lgs. 81/2008, interferenze), la regola antincendio e i requisiti di accessibilità durante i lavori. Usare per \"fasi di cantiere\", \"edificio in esercizio\", \"lavori per stralci\", \"phasing\", \"scuola aperta durante i lavori\". Restituisce uno schema delle fasi con verifiche per ciascuna."
license: MIT
metadata:
  titolo: "Studio fasi esecutive"
  sintesi: "Fasi di cantiere attorno a un edificio che resta aperto"
  area: "progettazione"
  tag: "Cantiere, Sicurezza, Esistente"
  sostituisce: "phasing-study"
---

# Studio fasi esecutive

In un edificio in uso ogni fase è un piccolo progetto: chi resta, chi si sposta,
da dove si esce, cosa resta acceso. Le fasi si decidono in progettazione, non in
cantiere.

## Procedura

1. **Vincoli dell'esercizio**: attività che non si fermano, periodi possibili
   (estate per le scuole), utenti fragili, aree che si possono liberare.
2. **Fasi**: per ciascuna, area di cantiere, area in uso, percorsi separati,
   recinzioni, accessi dei mezzi e dei lavoratori, depositi.
3. **Sicurezza degli utenti**: vie d'esodo e uscite disponibili in ogni fase,
   compartimentazioni provvisorie, rivelazione e allarme attivi, accessibilità.
   Da verificare con il professionista antincendio e con il CSP.
4. **Impianti**: alimentazioni provvisorie, by-pass, spegnimenti programmati.
5. **Disturbi**: rumore, vibrazioni, polveri, orari.
6. **Durata** e dipendenze tra fasi; trasferimenti e loro costi.
7. **Output**: tabella per fase con verifiche, elenco elaborati di fase da
   produrre, input per il PSC e per il cronoprogramma.

## Errori da evitare

- Una fase che chiude l'unica uscita accessibile.
- Dimenticare che la regola antincendio vale anche durante i lavori.
