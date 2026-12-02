---
name: requisiti-igienico-sanitari
description: "Verifica i requisiti igienico-sanitari dei locali (altezze minime, superfici minime di alloggi e stanze, rapporto aeroilluminante e fattore di luce diurna, aerazione dei servizi igienici, locali seminterrati e sottotetti abitabili) contro i limiti che l'utente fornisce: DM 5/7/1975, regolamento locale d'igiene, regolamento edilizio, leggi regionali sul recupero dei sottotetti, deroghe dell'art. 24 c. 5-bis DPR 380 introdotte dal DL 69/2024. Usare per \"altezza minima\", \"rapporto aeroilluminante\", \"RAI 1/8\", \"superficie minima alloggio\", \"monolocale\", \"sottotetto abitabile\", \"agibilità dei locali\". Calcola le superfici finestrate e le altezze medie; i limiti vengono dall'utente."
license: MIT
metadata:
  titolo: "Requisiti igienico-sanitari"
  sintesi: "Altezze, superfici minime e rapporti aeroilluminanti locale per locale"
  area: "normativa"
  tag: "Verifica, Residenziale, Agibilità"
---

# Requisiti igienico-sanitari

È la verifica che decide se un locale è "abitabile" o solo "accessorio", e quindi
cosa si può scrivere in pianta e cosa si potrà dichiarare con la SCA.

## Ambito e limiti — leggere prima

**Cosa fa.** Per ogni locale calcola superficie utile, altezza (media per i
soffitti inclinati, con il metodo indicato dalla fonte), superficie finestrata
apribile e rapporto con il pavimento, e confronta con i limiti forniti.

**Cosa non fa.** Non fornisce limiti (statali, regionali e comunali differiscono
e prevalgono in modo diverso); non calcola il fattore di luce diurna medio con
precisione illuminotecnica (vedi `studio-illuminazione-naturale`); non decide
l'applicabilità delle deroghe introdotte dal DL 69/2024.

## Procedura

1. **Fonti e gerarchia.** Regolamento locale d'igiene e regolamento edilizio del
   Comune, legge regionale (sottotetti, seminterrati), DM 5/7/1975. Chiedi testi
   e limiti. Chiedi se si invoca una deroga e con quali condizioni.
2. **Locali.** Codice, nome, destinazione (abitabile / accessorio / servizio),
   superficie utile, altezze (minima, massima, media), serramenti con
   dimensioni di luce netta e parte apribile.
3. **Calcoli.**
   - Altezza media ponderata = volume interno / superficie (o metodo della fonte).
   - Superficie finestrata apribile: solo la parte apribile, al netto del telaio
     se la fonte lo richiede; segnala aperture su cavedi, logge profonde,
     lucernari (spesso trattati in modo diverso).
   - Rapporto = superficie apribile / superficie del pavimento.
4. **Verifica.**

| Locale | Destinazione | S utile | H media | Sup. apribile | Rapporto | Limiti (fonte) | Esito |
|---|---|---|---|---|---|---|---|

   Più la verifica dell'alloggio: superficie complessiva rispetto al numero di
   abitanti previsto, presenza dei locali obbligatori, servizio igienico aerato
   naturalmente o meccanicamente.
5. **Esito.** Locali che diventano accessori se non conformi; possibilità di
   aerazione meccanica dove la fonte la ammette.

## Regole

- Le superfici sono utili (nette), salvo diversa definizione della fonte.
- La fonte più restrittiva applicabile prevale: la tabella la indica.
- Le deroghe si dichiarano con il testo e le condizioni, mai implicitamente.

## Errori da evitare

- Calcolare il rapporto con la superficie del serramento invece che della parte
  apribile.
- Considerare abitabile un sottotetto sulla base della sola altezza media senza
  la legge regionale che lo consente.
- Ignorare l'altezza minima nei punti più bassi richiesta da alcune norme
  regionali per il computo della superficie utile.
