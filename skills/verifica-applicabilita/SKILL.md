---
name: verifica-applicabilita
description: "Stabilisce se una norma, un procedimento o un requisito si applica al caso prima di leggerne il contenuto: ambito soggettivo e oggettivo, tipo di intervento (art. 3 DPR 380), destinazione d'uso, soglie dimensionali, data di presentazione e regime transitorio, territorio (Regione, Comune, zona), esclusioni. Usare per \"si applica al mio caso?\", \"serve la CILA o la SCIA\", \"è soggetto a VVF\", \"devo rispettare il DM 26/6/2015\", \"vale anche per l'esistente?\", \"regime transitorio\". Restituisce un albero di decisione con le condizioni verificate e quelle aperte; non decide senza il testo della norma."
license: MIT
metadata:
  titolo: "Verifica applicabilità"
  sintesi: "Capisci se un requisito ti riguarda prima di leggerlo tutto"
  area: "normativa"
  tag: "Verifica, Titoli abilitativi, Avvio progetto"
  sostituisce: "applicability-check"
---

# Verifica applicabilità

Metà del tempo speso sulle norme si perde su norme che non si applicano. L'altra
metà, a scoprire tardi che una norma si applicava. Questa skill risponde prima
alla domanda "mi riguarda?".

## Ambito e limiti — leggere prima

**Cosa fa.** Estrae dal testo fornito le condizioni di applicazione (chi, cosa,
dove, quando, sopra quale soglia, con quali esclusioni) e le confronta con i dati
del caso, costruendo un albero decisionale.

**Cosa non fa.** Non decide senza testo; non sceglie tra interpretazioni
contrastanti (le presenta); non sostituisce un parere dell'ente.

## Procedura

1. **Caso.** Tipo di intervento, destinazione, dimensioni, territorio, data di
   presentazione prevista, stato dei titoli precedenti.
2. **Testo.** Articolo che definisce l'ambito, definizioni, disposizioni
   transitorie, esclusioni.
3. **Condizioni.** Elenca ogni condizione con il riferimento.
4. **Albero.**

```
Condizione 1 (art. x c. y): … → soddisfatta / non soddisfatta / da verificare
  └─ Condizione 2 …
Esito: si applica / non si applica / dipende da …
```

5. **Conseguenze.** Se si applica: cosa comporta (procedimento, verifiche).
   Se dipende: quali dati mancano e chi li fornisce.

## Regole

- Ogni condizione cita il testo.
- Il regime transitorio si verifica sempre con la data di presentazione.
- Se più norme si sovrappongono (statale e regionale), si esaminano entrambe.

## Errori da evitare

- Confondere "intervento edilizio" e "attività" (es. edilizia e antincendio).
- Fermarsi all'ambito generale e ignorare l'esclusione dell'ultimo comma.
