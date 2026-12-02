---
name: revisione-contratti-consulenti
description: "Controlla che i contratti con i consulenti e i sub-incaricati (strutturista, impiantisti, geologo, acustico, antincendio, CSP, BIM, rendering) siano coerenti con ciò che lo studio ha promesso al committente: prestazioni e livelli di progettazione corrispondenti, tempi coerenti con le scadenze del contratto principale, compenso e pagamenti (pagamento al ricevimento dal committente e suoi limiti), responsabilità e polizze adeguate, proprietà degli elaborati, riservatezza, partecipazione a riunioni e assistenza in gara o in cantiere, subappalto della progettazione nei lavori pubblici (limiti e RTP). Usare per \"contratti con i consulenti\", \"sub-incarichi\", \"allineare i contratti\", \"consulente strutture contratto\". Restituisce i disallineamenti."
license: MIT
metadata:
  titolo: "Revisione contratti consulenti"
  sintesi: "Verifica che i contratti dei consulenti coprano ciò che hai promesso"
  area: "studio"
  tag: "Contratti, Studio, Rischi"
  sostituisce: "subconsultant-agreement-review"
---

# Revisione contratti consulenti

Se il contratto principale promette l'esecutivo con BIM e assistenza al
collaudo, ma lo strutturista ha un contratto per il definitivo senza BIM, la
differenza la paga lo studio.

## Procedura

1. **Contratto principale**: prestazioni per disciplina, tempi, penali, polizze,
   proprietà degli elaborati, obblighi di partecipazione.
2. **Contratti dei consulenti**: stesse voci.
3. **Matrice** `Voce | Promesso al committente | Previsto nel contratto del
   consulente | Disallineamento | Rischio | Modifica proposta`.
4. **Lavori pubblici**: forma giuridica (RTP, sub-incarico ammesso), requisiti
   e dichiarazioni in gara coerenti.
5. **Output**: disallineamenti per consulente e priorità.

## Errori da evitare

- Penali verso il committente senza corrispondenti penali o tempi nei
  contratti dei consulenti.
