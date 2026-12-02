#!/usr/bin/env python3
"""Compenso professionale con il metodo del DM 17/06/2016 ("decreto parametri").

  CP = sum(V x G x Q_i x P)       per ogni categoria/ID opera e prestazione
  P  = 0,03 + 10 / V^0,4          (art. 4 del DM)
  Spese e oneri accessori: misura MASSIMA 25% per V <= 1.000.000 EUR, 10% per V >= 25.000.000 EUR,
  interpolazione lineare tra i due valori (art. 5 del DM).

G (grado di complessità per ID opera, tavola Z-1) e Q (parametri delle
prestazioni, tavola Z-2) li fornisce l'utente leggendoli dal DM: lo script non
li contiene. Verificare formule e percentuali sul testo vigente prima dell'uso.

JSON in ingresso:
  {"opere": [
     {"id": "E.20", "descrizione": "Ristrutturazione residenziale", "V": 650000, "G": 0.95,
      "prestazioni": [{"codice": "QbII.01", "descrizione": "Relazioni ...", "Q": 0.23}, ...]}
  ],
   "spese_percentuale": null}      # null = calcolo con art. 5; numero = percentuale fissata
  python3 compenso_dm2016.py compenso.json [--markdown]
Solo libreria standard.
"""
import argparse, json, sys


def P(V):
    return 0.03 + 10 / V ** 0.4


def K(V):
    if V <= 1_000_000:
        return 0.25
    if V >= 25_000_000:
        return 0.10
    return 0.25 - (V - 1_000_000) * (0.15 / 24_000_000)


def eur(x):
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--markdown", action="store_true")
    a = ap.parse_args()
    d = json.load(open(a.file, encoding="utf-8"))
    tot_cp, righe = 0.0, []
    for o in d["opere"]:
        V, G = float(o["V"]), float(o["G"])
        if V <= 0:
            sys.exit(f"V non valido per {o['id']}")
        p = P(V)
        for pr in o["prestazioni"]:
            cp = V * G * float(pr["Q"]) * p
            tot_cp += cp
            righe.append((o["id"], eur(V), G, pr["codice"], pr.get("descrizione", ""), pr["Q"], round(p * 100, 4), cp))
    Vtot = sum(float(o["V"]) for o in d["opere"])
    kp = d.get("spese_percentuale")
    k = (kp / 100) if kp is not None else K(Vtot)
    spese = tot_cp * k
    print("| ID opera | V (€) | G | Prestazione | Descrizione | Q | P (%) | CP (€) |")
    print("|---|---|---|---|---|---|---|---|")
    for r in righe:
        print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {eur(r[7])} |")
    print(f"\nCompenso CP: € {eur(tot_cp)}")
    print(f"Spese e oneri accessori (max {k*100:.2f}% {'fissata' if kp is not None else 'art. 5, su V totale € ' + eur(Vtot)}): € {eur(spese)}")
    print(f"Totale (CP + S), al netto di contributo previdenziale e IVA: € {eur(tot_cp + spese)}")
    print("\nAvvertenze: G e Q forniti dall'utente; verificare formule e percentuali sul DM vigente; "
          "il risultato è un riferimento (equo compenso L. 49/2023, base d'asta nei lavori pubblici), non un preventivo.")


if __name__ == "__main__":
    main()
