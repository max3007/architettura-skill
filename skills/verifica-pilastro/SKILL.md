---
name: verifica-pilastro
description: "Verifica indicativa di un pilastro caricato assialmente (acciaio, legno, calcestruzzo armato, muratura) con i valori che la norma e il materiale forniscono: carico da area d'influenza e numero di piani, combinazione allo SLU con coefficienti indicati, resistenza della sezione e instabilità (snellezza, lunghezza libera di inflessione, coefficiente di riduzione dalle curve fornite). Usare per \"dimensione del pilastro\", \"verifica pilastro\", \"sezione minima del pilastro\", \"pilastro in legno\", \"snellezza\". Serve alla progettazione architettonica per gli ingombri; non considera azioni sismiche e flessione, che restano allo strutturista."
license: MIT
metadata:
  titolo: "Verifica pilastro"
  sintesi: "Verifica indicativa di un pilastro compresso con i valori della norma"
  area: "strutture-impianti"
  tag: "Strutture, Calcolo"
  sostituisce: "design-column"
---

# Verifica pilastro

In zona sismica i pilastri si dimensionano per azioni che questa skill non
considera. Serve per avere un ingombro minimo credibile e per accorgersi presto
di sezioni impossibili.

## Procedura

1. **Carico**: area d'influenza × carichi per m² (permanenti e variabili, con
   fonte) × numero di piani + peso proprio; combinazione SLU con coefficienti
   forniti.
2. **Sezione e materiale**: dimensioni, proprietà di resistenza e modulo
   elastico, coefficienti parziali (dall'utente).
3. **Resistenza**: Nrd = A × fd.
4. **Instabilità**: lunghezza libera L0 = β × L (β dal vincolo, indicato),
   snellezza λ = L0 / i, coefficiente di riduzione χ dalla curva fornita;
   Nb,Rd = χ × A × fd.
5. **Esito**: rapporto Ned/Nrd, sezione minima, avvertenza sulle azioni
   orizzontali e sismiche non considerate.

## Errori da evitare

- Usare la verifica assiale per pilastri di telai sismici come se fosse finale.
