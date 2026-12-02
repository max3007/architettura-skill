---
name: verifica-conformita-progetto
description: "Audit di un progetto su otto assi di esodo e accessibilità prima della consegna: affollamento, numero e posizione delle uscite, lunghezze d'esodo, larghezze, scale e rampe, percorsi accessibili, servizi igienici accessibili, segnaletica e spazi calmi. Usare per \"verifica di conformità\", \"controllo prima del deposito\", \"audit antincendio e barriere\", \"check del progetto prima della SCIA\". Scrive un rapporto in docs/conformita/ con ogni asse, la fonte del limite e l'esito, e tiene un indice delle revisioni. Coordina le skill specifiche (progetto-esodo, affollamento, progetto-scala, bagno-accessibile) e non fornisce limiti da memoria."
license: MIT
metadata:
  titolo: "Verifica conformità progetto"
  sintesi: "Audit di un progetto su otto assi di esodo e accessibilità"
  area: "normativa"
  tag: "Verifica, Antincendio, Accessibilità"
  sostituisce: "code-compliance-review"
---

# Verifica conformità progetto

Una passata unica, prima del deposito, su esodo e accessibilità. Ogni asse ha il
suo esito e la sua fonte; il rapporto dice anche cosa non è stato guardato.

## Ambito e limiti — leggere prima

**Cosa fa.** Organizza la verifica su otto assi, raccoglie i limiti dalle fonti
fornite (o da `docs/profilo-normativo.md`), applica le verifiche e scrive un
rapporto datato con indice delle revisioni.

**Cosa non fa.** Non sostituisce la valutazione del progetto da parte dei VVF né
l'istruttoria comunale; non verifica strutture, impianti, energia; non fornisce
soglie.

## Gli otto assi

| # | Asse | Skill di dettaglio |
|---|------|--------------------|
| 1 | Affollamento per compartimento | `affollamento` |
| 2 | Numero e indipendenza delle vie d'esodo | `progetto-esodo` |
| 3 | Lunghezze d'esodo e corridoi ciechi | `progetto-esodo` |
| 4 | Larghezze di percorsi, porte e scale | `progetto-esodo` |
| 5 | Geometria di scale e rampe | `progetto-scala`, `/verifica-rampa` |
| 6 | Percorsi accessibili e dislivelli | `barriere-architettoniche-tracker` |
| 7 | Servizi igienici accessibili | `bagno-accessibile` |
| 8 | Spazi calmi, segnaletica, gestione dell'esodo delle persone con disabilità | — |

## Procedura

1. **Inizializza** `docs/conformita/` se manca:
   `python3 scripts/registro.py init --dir docs/conformita --titolo "Verifiche di conformità" --colonne "Data,Revisione,Elaborati,Conformi,Non conformi,Non verificati,File"`
2. **Quadro.** Regola antincendio, profilo di rischio, livello di accessibilità
   per parte, elaborati in esame con revisione e data.
3. **Per ogni asse** raccogli dati e limiti, applica la verifica, registra
   esito e fonte. Se un asse è già stato verificato con una skill specifica,
   importa il risultato citandolo.
4. **Rapporto** `docs/conformita/AAAA-MM-GG-rev<x>.md`: sintesi, tabella per
   asse, elenco delle non conformità con tavola e posizione, elenco delle voci
   non verificate e cosa serve per chiuderle.
5. **Indice**: aggiungi una riga con `registro.py aggiungi`.

## Regole

- Ogni esito porta fonte, edizione e punto.
- Un asse senza dati è `non verificato`, mai `conforme`.
- Il rapporto è legato a una revisione precisa degli elaborati.

## Errori da evitare

- Verificare l'ultima versione di una tavola e la precedente di un'altra.
- Chiudere l'esodo senza aver controllato l'affollamento ereditato.
- Fondere esodo e accessibilità in un giudizio unico.

## Risorse

`scripts/registro.py` — indice delle revisioni in `docs/conformita/`.
