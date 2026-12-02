---
name: studio-percorsi
description: "Traccia ogni percorso attraverso la pianta (utenti, visitatori, personale, persone con disabilità, merci, rifiuti, emergenze, sporco/pulito) e trova dove si incrociano due percorsi che non dovrebbero incontrarsi, dove un percorso è troppo lungo, dove manca l'orientamento. Usare per \"studio dei percorsi\", \"flussi in pianta\", \"distribuzione\", \"incroci di flussi\", \"wayfinding\", \"percorsi separati\". Lavora sulle piante fornite e sulla matrice delle adiacenze; restituisce l'elenco dei conflitti e le lunghezze dei percorsi principali."
license: MIT
metadata:
  titolo: "Studio percorsi"
  sintesi: "Segui ogni percorso e trova dove due flussi si incontrano senza dover"
  area: "progettazione"
  tag: "Distribuzione, Revisione, Concept"
  sostituisce: "circulation-study"
---

# Studio percorsi

Una pianta funziona quando ogni persona e ogni cosa arriva dove deve senza
attraversare lo spazio di qualcun altro. Questa skill percorre la pianta per
categoria di flusso.

## Procedura

1. **Categorie di flusso** dal programma o dalla `matrice-adiacenze`, con le
   separazioni richieste (es. pubblico/riservato, sporco/pulito, detenuti/
   visitatori, alunni/esterni).
2. **Percorsi tipo**: origine, destinazione, frequenza. Per ognuno descrivi il
   tracciato (spazi attraversati, cambi di livello, porte controllate).
3. **Misure**: lunghezza approssimata (dalle quote fornite), dislivelli,
   ascensori necessari.
4. **Conflitti**: incroci non ammessi, attraversamenti di spazi con altra
   funzione, colli di bottiglia, percorsi accessibili più lunghi del percorso
   principale, punti senza orientamento visivo.
5. **Output.**

| Percorso | Da → A | Spazi attraversati | Lunghezza | Conflitti | Gravità | Proposta |
|---|---|---|---|---|---|---|

## Regole

- Il percorso accessibile si traccia sempre, non solo quello principale.
- I percorsi d'esodo si verificano con `progetto-esodo`, non qui.

## Errori da evitare

- Tracciare solo i percorsi degli utenti principali.
- Considerare "accettabile" un incrocio frequente perché breve.
