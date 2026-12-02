---
name: revisione-contratto-incarico
description: "Legge un contratto o disciplinare d'incarico redatto dal committente (privato, impresa, sviluppatore, ente pubblico) per ciò che sposta su di te: oggetto e prestazioni definite in modo aperto, livelli di progettazione e varianti incluse, tempi e penali, compenso e condizioni di pagamento (equo compenso L. 49/2023, clausole vessatorie), responsabilità e manleve oltre la polizza, proprietà intellettuale e uso degli elaborati, recesso, sospensione, foro e mediazione, obblighi di riservatezza, subappalto delle prestazioni, obblighi di coordinamento con altri consulenti. Usare per \"rivedi il contratto d'incarico\", \"disciplinare del committente\", \"clausole pericolose\", \"posso firmare?\". Restituisce clausole critiche con proposta di modifica; non è un parere legale."
license: MIT
metadata:
  titolo: "Revisione contratto d'incarico"
  sintesi: "Leggi un contratto del committente per ciò che sposta su di te"
  area: "studio"
  tag: "Contratti, Studio, Rischi"
  sostituisce: "contract-review"
---

# Revisione contratto d'incarico

Il contratto scritto dal committente è ottimizzato per il committente. La
revisione cerca dove trasferisce rischi non compensati e prestazioni non pagate.

## Procedura

1. **Struttura**: parti, oggetto, allegati, documenti richiamati, prevalenza.
2. **Checklist** delle clausole critiche:
   - prestazioni indefinite ("e quanto necessario", "tutte le varianti");
   - tempi senza dipendenze dal committente e penali sproporzionate;
   - compenso legato a eventi fuori controllo (finanziamento, approvazioni);
   - pagamenti oltre i termini ammessi; rinuncia a compensi per varianti;
   - responsabilità illimitate, manleve, garanzie oltre la polizza RC;
   - diritti d'autore e uso degli elaborati per altri progetti;
   - recesso senza compenso per il lavoro svolto;
   - foro, arbitrato, mediazione;
   - obblighi di coordinamento e responsabilità per consulenti non scelti da te.
3. **Equo compenso**: clausole che la L. 49/2023 considera nulle (testo fornito).
4. **Output**: tabella `Clausola | Testo | Rischio | Gravità | Proposta di modifica`,
   coerenza con la polizza (`polizze-assicurative`) e con i contratti dei consulenti
   (`revisione-contratti-consulenti`).

## Errori da evitare

- Firmare un contratto che richiama un capitolato d'incarico non allegato.

*Strumento di supporto, non un parere legale: per clausole gravi consultare un
legale (vedi agente `avvocato-edilizia`).*
