---
name: progetto-nucleo-distributivo
description: "Somma il nucleo distributivo e dei servizi di un edificio pluripiano (scale, ascensori, montacarichi, filtri, cavedi impiantistici, servizi igienici, locali tecnici di piano, corridoi di sbarco) a partire dalle dimensioni che l'utente fornisce, e ne verifica l'incidenza sulla superficie di piano e l'efficienza (superficie netta / lorda). Usare per \"dimensionare il core\", \"nucleo scale ascensori\", \"efficienza di piano\", \"rapporto netto/lordo\", \"quanti ascensori\", \"core uffici\". Non contiene dimensioni normative: le chiede (scale d'esodo, filtri, ascensori, cavedi)."
license: MIT
metadata:
  titolo: "Progetto nucleo distributivo"
  sintesi: "Somma il nucleo con le tue dimensioni e verifica la quota di piano che occupa"
  area: "progettazione"
  tag: "Distribuzione, Calcolo, Concept"
  sostituisce: "design-core"
---

# Progetto nucleo distributivo

Il nucleo si mangia la superficie vendibile o affittabile. Sommarne bene i
componenti all'inizio evita di scoprire al definitivo che il piano rende il 70%
invece dell'85% promesso.

## Procedura

1. **Componenti** e dimensioni con fonte: scale (numero da `progetto-esodo`,
   dimensioni da `progetto-scala`), filtri a prova di fumo se richiesti,
   ascensori (numero da studio del traffico o consulente, dimensioni da scheda
   produttore e DM 236/89), montacarichi, cavedi (da `/dimensiona-cavedio`),
   servizi igienici (numero da `/conta-servizi-igienici`), locali tecnici.
2. **Somma** per piano tipo, con i corridoi di sbarco e i muri.
3. **Incidenza**: superficie del nucleo / superficie lorda di piano; efficienza
   netta/lorda con la definizione di netta dichiarata.
4. **Varianti**: nucleo centrale, laterale, doppio; effetto su profondità della
   pianta, luce naturale, esodo (indipendenza delle vie).
5. **Output.** Tabella dei componenti, totale, incidenza, confronto tra varianti.

## Errori da evitare

- Dimenticare i muri e le pareti dei cavedi nella somma.
- Calcolare l'efficienza con definizioni di superficie diverse tra opzioni.
