---
name: progetto-parete-esterna
description: "Compone una parete esterna strato per strato e posiziona i quattro strati di controllo (acqua, aria, vapore, calore) per il sistema scelto: muratura monolitica, muratura con cappotto (sistema ETICS con ETA), facciata ventilata, parete in legno (telaio o X-lam), muratura a cassa vuota, isolamento interno per edifici vincolati. Verifica trasmittanza rispetto al limite fornito, massa e trasmittanza periodica per l'estate, condensa, reazione al fuoco della facciata (guida tecnica VVF), acustica di facciata, durabilità e manutenzione. Usare per \"stratigrafia parete\", \"cappotto\", \"facciata ventilata\", \"parete in legno\", \"isolamento interno\". Restituisce la stratigrafia e le verifiche."
license: MIT
metadata:
  titolo: "Progetto parete esterna"
  sintesi: "Componi una parete esterna e posiziona i suoi quattro strati di controllo"
  area: "involucro-energia"
  tag: "Involucro, Energia, Dettagli"
  sostituisce: "design-wall-assembly"
---

# Progetto parete esterna

Ogni sistema di parete risolve i quattro strati di controllo in modo diverso.
Sceglierlo vuol dire scegliere dove sta ciascuno strato e chi lo posa.

## Procedura

1. **Requisiti** della faccia (da `progetto-involucro`): U limite, prestazione
   estiva, acustica, fuoco, sicurezza, aspetto.
2. **Sistema** e stratigrafia con funzione di ogni strato.
3. **Verifiche**:
   - trasmittanza (`/calcola-trasmittanza`) con λ da scheda;
   - prestazione estiva (trasmittanza periodica o massa, metodo richiesto);
   - condensa (`verifica-condensa`);
   - reazione al fuoco del sistema e misure per le facciate (guida VVF);
   - isolamento acustico di facciata (con i serramenti).
4. **Nodi**: attacco a terra (zoccolatura), serramenti, solai e balconi,
   parapetti, angoli, giunti.
5. **Output**: stratigrafia, verifiche con esito e fonte, nodi da dettagliare.

## Errori da evitare

- Cappotto con componenti non appartenenti allo stesso sistema certificato.
- Facciata ventilata con isolante combustibile senza le misure richieste.
