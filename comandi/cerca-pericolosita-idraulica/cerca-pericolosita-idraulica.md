---
description: "Individua dove verificare la pericolosità idraulica e geomorfologica di un lotto (Piano di Gestione del Rischio Alluvioni, Piano di Assetto Idrogeologico dell'Autorità di bacino distrettuale, piattaforma IdroGEO dell'ISPRA, geoportali regionali, studi comunali) e registra la classe, la fonte e le norme d'uso che ne derivano per il progetto. Recupera dati online solo con autorizzazione."
argument-hint: "<Comune, indirizzo o foglio e mappale>"
titolo: "Cerca pericolosità idraulica"
sintesi: "Pericolosità idraulica e geomorfologica del lotto, con la fonte"
area: normativa
tag: "Rischi, Urbanistica"
sostituisce: "lookup-flood-zone"
---

# Cerca pericolosità idraulica

La classe di pericolosità determina limiti a interrati, quote d'imposta e destinazioni. Il comando non deduce la classe: la legge dalla fonte.

Argomenti ricevuti: $ARGUMENTS

## Cosa serve

- localizzazione del lotto (coordinate o riferimento catastale)
- autorizzazione a consultare fonti online o estratti forniti

Se manca qualcosa, chiedilo in un unico messaggio prima di procedere.

## Procedura

1. Elenca le fonti competenti per il territorio.
2. Registra per ciascuna: classe, scenario, data della cartografia, link.
3. Individua le norme d'attuazione del piano applicabili alla classe (testo da fornire).
4. Effetti sul progetto e prossimi passi (studio di compatibilità idraulica?).

## Formato di output

```markdown
# Pericolosità idraulica e geomorfologica — <lotto>

| Fonte | Classe / scenario | Data | Link o estratto |
|---|---|---|---|

**Norme d'attuazione applicabili:** <citazione>
**Effetti sul progetto:** …
**Da fare:** …
```

## Vincoli

- Nessuna classe dichiarata senza fonte consultata.
- Recupero online solo su autorizzazione, con URL e data.
- Le norme del piano di bacino prevalgono sugli strumenti comunali: segnalarlo.
