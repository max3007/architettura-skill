---
name: studio-illuminazione-naturale
description: "Valuta quanto in profondità arriva la luce naturale nei locali e quali restano bui: profondità del locale rispetto all'altezza del serramento, ostruzioni esterne, logge e aggetti, trasmissione luminosa del vetro, fattore di luce diurna medio stimato con il metodo indicato dall'utente (es. formula di normativa o metodo semplificato), con riferimento ai requisiti di regolamento edilizio o d'igiene, CAM edilizia e UNI EN 17037. Usare per \"luce naturale\", \"fattore di luce diurna\", \"FLDm\", \"locali bui\", \"profondità della pianta\", \"daylight\". Stime da progetto preliminare; per verifiche puntuali serve la simulazione."
license: MIT
metadata:
  titolo: "Studio illuminazione naturale"
  sintesi: "Fin dove arriva la luce naturale e quali locali restano bui"
  area: "progettazione"
  tag: "Comfort, Verifica, Concept"
  sostituisce: "daylight-study"
---

# Studio illuminazione naturale

La luce naturale si decide con la profondità della pianta e l'altezza delle
finestre, molto prima della simulazione. Questa skill fa la stima che serve
per decidere.

## Ambito e limiti — leggere prima

**Cosa fa.** Per ogni locale stima profondità illuminata, effetto di ostruzioni
e aggetti, e il fattore di luce diurna medio con il metodo e i parametri che
fornisci; confronta con i requisiti forniti.

**Cosa non fa.** Non simula (radiance, DIVA, ecc.); non fornisce coefficienti di
riflessione o di trasmissione a memoria; non verifica abbagliamento.

## Procedura

1. **Requisiti** applicabili (regolamento, CAM, protocolli): testo e soglie.
2. **Dati per locale**: dimensioni, altezza, serramenti (posizione, dimensioni
   luce netta, altezza architrave), vetro (trasmissione luminosa, da scheda),
   riflessioni delle superfici, ostruzioni esterne (angolo), aggetti.
3. **Regole empiriche** di profondità rispetto all'altezza dell'architrave, da
   usare come primo filtro, dichiarate come tali.
4. **Calcolo** del FLDm con la formula fornita (es. quella della circolare o
   del regolamento locale), passaggi visibili.
5. **Esito** per locale e suggerimenti: alzare architravi, ridurre profondità,
   cambiare vetro, schiarire finiture, rivedere logge.

| Locale | Profondità | H architrave | Ostruzione | FLDm stimato | Requisito (fonte) | Esito |
|---|---|---|---|---|---|---|

## Regole

- Ogni coefficiente con fonte (scheda tecnica, norma, ipotesi dichiarata).
- Le stime si etichettano come tali.

## Errori da evitare

- Usare la trasmissione del vetro singolo per un triplo vetro basso-emissivo.
- Ignorare il balcone del piano superiore.
