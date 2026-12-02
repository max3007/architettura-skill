---
name: verifica-plinto
description: "Verifica indicativa di un plinto o di una fondazione diretta con i parametri della relazione geotecnica fornita: carico verticale in combinazione indicata, dimensioni in pianta, pressione di contatto e confronto con la resistenza di progetto del terreno fornita dal geotecnico (approccio e coefficienti NTC indicati nella relazione), eccentricità, profondità di posa e interferenze con impianti, confini e fondazioni esistenti. Usare per \"dimensione del plinto\", \"fondazione diretta\", \"plinto a confine\", \"quanto grande la fondazione\". Serve per gli ingombri e le interferenze; il progetto delle fondazioni spetta allo strutturista e al geotecnico."
license: MIT
metadata:
  titolo: "Verifica plinto"
  sintesi: "Ingombro indicativo di un plinto con la resistenza della tua relazione"
  area: "strutture-impianti"
  tag: "Strutture, Fondazioni, Calcolo"
  sostituisce: "design-footing"
---

# Verifica plinto

La resistenza del terreno non è un numero unico: dipende da dimensioni,
profondità, approccio di verifica. La skill la prende dalla relazione
geotecnica e calcola l'ingombro che ne deriva, segnalando le interferenze.

## Procedura

1. **Carico** in fondazione e combinazione (dallo strutturista o da
   `verifica-pilastro`), eccentricità.
2. **Terreno**: resistenza di progetto o parametri dalla relazione geotecnica,
   con pagina e condizioni di validità (dimensioni, profondità, falda).
3. **Dimensioni**: B × L ≥ N / q; con eccentricità, dimensioni efficaci secondo
   il metodo indicato.
4. **Interferenze**: confine di proprietà (plinto eccentrico), fondazioni
   esistenti, impianti interrati, fossa ascensore, quota di falda.
5. **Output**: dimensioni indicative, profondità, interferenze, domande al
   geotecnico (le dimensioni ottenute sono nell'intervallo per cui vale il
   valore di resistenza?).

## Errori da evitare

- Usare una resistenza "del terreno" letta in una relazione di un altro lotto.
