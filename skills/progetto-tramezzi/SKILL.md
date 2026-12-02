---
name: progetto-tramezzi
description: "Definisce la stratigrafia di una partizione interna e dove si ferma: requisiti acustici (DPCM 5/12/1997 tra unità immobiliari, comfort interno), resistenza al fuoco se separa compartimenti, altezza (fino al solaio o al controsoffitto), carichi sospesi, umidità nei bagni, impianti incassati, giunti con solai e facciate, tolleranze. Confronta laterizio, blocchi, cartongesso a orditura singola o doppia, pareti mobili. Usare per \"tipologico pareti\", \"partizione interna\", \"parete in cartongesso\", \"tramezzo acustico\", \"parete tra unità\". Restituisce un tipologico pareti con prestazioni documentate da rapporti di prova forniti."
license: MIT
metadata:
  titolo: "Progetto tramezzi"
  sintesi: "Stratigrafia di una partizione interna e dove deve arrivare"
  area: "progettazione"
  tag: "Interni, Acustica, Dettagli"
  sostituisce: "design-partition"
---

# Progetto tramezzi

Un tramezzo è definito da tre cose: cosa deve fermare (suono, fuoco, umidità),
fin dove arriva, e cosa ci si appende. Il tipologico pareti le rende esplicite.

## Procedura

1. **Requisiti per tipo di parete**: separazione tra unità (requisiti acustici
   passivi, da fonte), tra compartimenti (classe EI), tra locali umidi,
   tra ambienti dello stesso utente; carichi appesi.
2. **Altezza e continuità**: fino all'intradosso del solaio quando separa unità
   o compartimenti; trattamento sopra il controsoffitto; giunto a solaio
   deformabile.
3. **Soluzioni** con prestazioni da rapporti di prova (indice Rw di laboratorio,
   classe EI, campo di applicazione); ricorda che il requisito acustico in opera
   (R'w) dipende dalle trasmissioni laterali (vedi
   `progetto-isolamento-acustico`).
4. **Impianti incassati**: tracce e scatole elettriche contrapposte riducono le
   prestazioni acustiche e al fuoco: regole di posa.
5. **Tipologico**: codice parete, stratigrafia, spessore, prestazioni con fonte,
   uso, dettagli di attacco.

## Errori da evitare

- Fermare la parete tra due appartamenti al controsoffitto.
- Prestazione di laboratorio scambiata per prestazione in opera.
