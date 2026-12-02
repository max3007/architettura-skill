---
name: zona-climatica
description: "Registra la zona climatica di un Comune (DPR 412/1993, gradi giorno A–F) e i requisiti energetici di involucro e impianti che ne dipendono secondo il DM 26/6/2015 \"requisiti minimi\" e le eventuali norme regionali più restrittive: trasmittanze limite per strutture opache, serramenti e divisori, edificio di riferimento, periodo di accensione degli impianti, verifiche per nuova costruzione, ristrutturazione importante di primo e secondo livello, riqualificazione energetica. Usare per \"zona climatica\", \"gradi giorno\", \"trasmittanza limite\", \"requisiti DM 26/6/2015\", \"che U devo rispettare\". Scrive una scheda in docs/energia/ con valori forniti dall'utente e relativa fonte."
license: MIT
metadata:
  titolo: "Zona climatica"
  sintesi: "Zona climatica del Comune e requisiti energetici che ne dipendono"
  area: "normativa"
  tag: "Energia, Involucro, Verifica"
  sostituisce: "climate-zone-mapper"
---

# Zona climatica

Gradi giorno e zona climatica determinano i limiti di trasmittanza, il periodo
di riscaldamento e, insieme al tipo di intervento, quali verifiche energetiche si
devono fare. La scheda serve all'architetto prima di scegliere le stratigrafie.

## Ambito e limiti — leggere prima

**Cosa fa.** Registra zona e gradi giorno con fonte, chiede il tipo di intervento,
elenca le verifiche richieste per quel caso e annota i limiti forniti, in
`docs/energia/zona-climatica.md`, con riga nell'indice.

**Cosa non fa.** Non fornisce gradi giorno né trasmittanze a memoria; non svolge
il calcolo della relazione energetica (vedi `relazione-legge-10`); non
determina se l'intervento è ristrutturazione importante senza le superfici
coinvolte (le chiede e applica la definizione che fornisci).

## Procedura

1. Indice: `python3 scripts/registro.py init --dir docs/energia --titolo "Energia" --colonne "Data,Documento,Comune,Zona,GG,Intervento,File"`
2. **Comune e quota.** Zona e gradi giorno dall'allegato A al DPR 412/1993 (e
   aggiornamenti) o dalla delibera comunale/regionale: fonte obbligatoria.
3. **Regione.** Alcune Regioni hanno norme proprie su requisiti e attestazione
   (es. Lombardia, Emilia-Romagna, Piemonte, Provincia di Bolzano): chiedi quale
   si applica.
4. **Tipo di intervento.** Nuova costruzione / demolizione e ricostruzione,
   ristrutturazione importante di primo livello, di secondo livello,
   riqualificazione energetica, sostituzione generatore. Per stabilirlo serve
   il rapporto tra superficie disperdente interessata e totale: chiedi i dati.
5. **Verifiche richieste** per quel caso (es. H'T, Asol,est/Asup utile,
   EPH,nd, EPC,nd, EPgl,tot, rendimenti, trasmittanze di singoli elementi,
   verifica igrometrica, quota rinnovabili ex D.Lgs. 199/2021): elencale come
   checklist con la fonte.
6. **Limiti forniti.** Tabella `Elemento | Limite | Unità | Fonte (tabella, anno di
   riferimento) | Note`. I limiti possono dipendere dall'anno: annotalo.

## Regole

- Zona e gradi giorno sempre con fonte.
- Le verifiche dipendono dal tipo di intervento: la scheda dice quale è stato
  assunto e perché.
- Le norme regionali più restrittive prevalgono: segnalare quando ci sono.

## Errori da evitare

- Usare i limiti della riqualificazione per una ristrutturazione importante.
- Dimenticare la verifica dei divisori verso ambienti non climatizzati.
- Prendere la zona del capoluogo per una frazione con gradi giorno diversi.
