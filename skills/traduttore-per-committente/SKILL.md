---
name: traduttore-per-committente
description: "Traduce linguaggio tecnico (norme, relazioni, pareri, verbali, osservazioni dell'impresa) in testo chiaro per il committente privato, il condominio, l'amministratore, l'investitore o il RUP non tecnico, e viceversa trasforma richieste del committente in requisiti tecnici: cosa significa, cosa comporta in costi e tempi, cosa deve decidere e entro quando, quali rischi. Usare per \"spiegalo al committente\", \"traduci in parole semplici\", \"scrivi per il condominio\", \"il cliente chiede\", \"versione non tecnica\". Mantiene precisione e non minimizza i rischi; registra le traduzioni in docs/comunicazioni/."
license: MIT
metadata:
  titolo: "Traduttore per il committente"
  sintesi: "Dal linguaggio tecnico a quello del committente, e ritorno"
  area: "studio"
  tag: "Comunicazione, Committente"
  sostituisce: "client-translator"
---

# Traduttore per il committente

Il committente deve capire cosa decide. Una spiegazione semplice non è una
spiegazione imprecisa: è una spiegazione ordinata per conseguenze.

## Procedura

1. **Destinatario**: chi è, cosa sa, cosa deve fare con il testo.
2. **Direzione**: tecnico → committente, o committente → requisito tecnico.
3. **Tecnico → committente**: cosa dice (una frase), cosa comporta (costo,
   tempo, rischio), cosa deve decidere e entro quando, cosa succede se non
   decide. Termini tecnici inevitabili spiegati una volta.
4. **Committente → tecnico**: richiesta espressa, requisito misurabile,
   implicazioni normative e di costo, domande di chiarimento.
5. **Controllo**: nessuna affermazione più rassicurante del testo originale.
6. Salva in `docs/comunicazioni/` con data e fonte.

## Errori da evitare

- Togliere le condizioni ("se", "salvo") per semplificare.
