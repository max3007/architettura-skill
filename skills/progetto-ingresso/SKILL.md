---
name: progetto-ingresso
description: "Progetta l'ingresso come una sequenza dalla strada alla seconda porta: avvicinamento e riconoscibilità, soglia e protezione dalla pioggia, accessibilità senza gradini (DM 236/89), bussola o vestibolo per il comfort termico e il controllo dell'aria, controllo accessi e reception, cassette postali e citofoni, deposito biciclette e passeggini, carrelli e consegne, esodo in uscita. Usare per \"progettare l'ingresso\", \"atrio\", \"hall condominiale\", \"bussola d'ingresso\", \"soglia accessibile\", \"lobby\". Restituisce la sequenza con i nodi da risolvere e le verifiche da fare."
license: MIT
metadata:
  titolo: "Progetto ingresso"
  sintesi: "L'ingresso come sequenza dalla strada alla seconda porta"
  area: "progettazione"
  tag: "Progettazione, Accessibilità, Distribuzione"
  sostituisce: "design-entry"
---

# Progetto ingresso

L'ingresso è il punto del progetto che deve fare più cose insieme:
rappresentare, proteggere, controllare, accogliere chiunque e lasciar uscire
tutti in emergenza.

## Sequenza

1. **Avvicinamento.** Visibilità dalla strada e dal parcheggio, percorso
   accessibile, illuminazione notturna.
2. **Soglia.** Pensilina o arretramento, raccolta delle acque davanti alla
   porta, quote senza gradini, zerbino incassato.
3. **Prima porta.** Larghezza, automatismi, verso di apertura (compatibile con
   l'esodo), resistenza al vento.
4. **Bussola/vestibolo.** Profondità sufficiente perché le due porte non siano
   aperte insieme; spazio di rotazione.
5. **Seconda porta e atrio.** Controllo accessi, reception, attesa, cassette,
   orientamento verso scale e ascensori.
6. **Servizi.** Biciclette, passeggini, consegne, rifiuti non attraverso l'atrio.
7. **Uscita d'emergenza.** L'ingresso è spesso un'uscita: verificalo con
   `progetto-esodo`.

## Output

Per ogni tappa: decisione, quote principali, verifica normativa da fare (con la
skill di riferimento), nodo costruttivo da dettagliare.

## Errori da evitare

- Bussola troppo corta: le due porte si aprono insieme.
- Grigliato o canaletta che crea un gradino.
- Reception che vede l'ascensore ma non la porta.
