---
name: revisione-pianta
description: "Legge una pianta per ciò che mostra, ciò che manca e ciò che implica: programma rispetto ai requisiti, dimensioni e proporzioni dei locali, arredi e spazi d'uso, porte e loro versi, percorsi e adiacenze, uscite, accessibilità, cavedi e impianti, struttura (pilastri, muri portanti, luci), coerenza con le altre piante e con le sezioni, completezza grafica (quote, nomi, superfici, richiami). Usare per \"rivedi la pianta\", \"controlla la distribuzione\", \"cosa non funziona in questa pianta\", \"plan review\". Restituisce osservazioni ordinate per gravità con posizione."
license: MIT
metadata:
  titolo: "Revisione pianta"
  sintesi: "Cosa c'è, cosa manca e cosa implica una pianta"
  area: "progettazione"
  tag: "Revisione, Distribuzione, Elaborati"
  sostituisce: "plan-review"
---

# Revisione pianta

Una revisione di pianta efficace è ordinata: prima ciò che ne compromette il
funzionamento, poi ciò che ne compromette la costruzione, infine la grafica.

## Procedura

1. **Contesto**: fase, programma di riferimento, revisione, scala.
2. **Funzionamento**: programma rispettato (superfici per locale da
   `programma-spazi`), adiacenze, percorsi, locali senza luce o aria, porte che
   collidono, arredi che non entrano, spazi d'uso.
3. **Sicurezza e norme** (segnalazione, non verifica): uscite e distanze
   apparenti, accessibilità, requisiti igienici (rimandi alle skill di verifica).
4. **Costruzione**: struttura coerente tra piani, cavedi allineati, scarichi
   (bagni sopra la cucina del vicino?), spessori dei muri realistici.
5. **Coerenza**: con piante degli altri piani, sezioni, prospetti.
6. **Grafica**: quote, nomi e codici dei locali, superfici, richiami a sezioni e
   dettagli, nord, scala.
7. **Output**: tabella osservazioni con gravità (`bloccante`, `importante`,
   `minore`), posizione (locale o griglia), proposta.

## Errori da evitare

- Iniziare dalla grafica e arrivare tardi ai problemi distributivi.
