---
name: revisione-tavole-consulenti
description: "Legge le tavole di qualunque consulente (strutture, impianti meccanici, elettrici, idrico-sanitari, antincendio, acustica, illuminotecnica, facciate) rispetto al progetto architettonico: stessa base e revisione, griglia e quote, ingombri, forometrie, cavedi, controsoffitti, terminali visibili (bocchette, corpi illuminanti, sprinkler, rivelatori), unità esterne, locali tecnici, compatibilità con finiture e arredi. Usare per \"coordinamento consulenti\", \"rivedi le tavole impianti\", \"confronto con le tavole del consulente\", \"clash con l'architettonico\". Restituisce un registro dei conflitti da inserire in registro-coordinamento."
license: MIT
metadata:
  titolo: "Revisione tavole consulenti"
  sintesi: "Leggi le tavole di un consulente contro l'architettonico"
  area: "strutture-impianti"
  tag: "Coordinamento, Revisione, Impianti"
  sostituisce: "consultant-drawing-review"
---

# Revisione tavole consulenti

Il conflitto tipico non è un errore del consulente: è che il consulente ha
lavorato su una base architettonica vecchia. La prima verifica è sempre la base.

## Procedura

1. **Base**: su quale revisione architettonica è stata disegnata la tavola?
   Stessa griglia, stesse quote, stessi nomi dei locali?
2. **Ingombri e quote**: elementi del consulente che occupano spazio
   architettonico (travi, canali, quadri, macchine) e loro compatibilità con
   altezze nette e controsoffitti.
3. **Forometrie**: aperture nei solai e nelle pareti, compatibilità con
   struttura e compartimentazioni (vedi `revisione-attraversamenti`).
4. **Terminali visibili**: posizione rispetto al disegno dei soffitti e delle
   pareti, allineamenti, interferenze con arredi.
5. **Locali tecnici e cavedi**: dimensioni richieste contro quelle disponibili.
6. **Esterni**: unità esterne, prese d'aria ed espulsioni, rispetto a facciate,
   vicini (rumore), vincoli paesaggistici.
7. **Registro**: `# | tavola consulente | tavola architettonica | posizione |
   conflitto | proposta | chi risolve`, da riportare in `registro-coordinamento`.

## Errori da evitare

- Rivedere la tavola del consulente senza conoscere la revisione di base.
