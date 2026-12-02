#!/usr/bin/env python3
"""Confronta i valori di progetto con i criteri di un protocollo (Passivhaus, CasaClima, nZEB o altri).

CSV: Criterio,Limite,Verso,Valore,Unita,Fonte_limite,Fonte_valore
  Verso: max (valore <= limite) | min (valore >= limite)
Righe senza Limite o senza Valore risultano "non verificato".

  python3 confronta_criteri.py criteri.csv [--tolleranza 0]
"""
import argparse, csv


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--tolleranza", type=float, default=0.0, help="margine relativo per 'al limite' (es. 0.05)")
    a = ap.parse_args()
    conta = {}
    print("| Criterio | Valore | Limite | Esito | Margine | Fonte limite | Fonte valore |\n|---|---|---|---|---|---|---|")
    with open(a.csv, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            lim, val, verso = (r.get("Limite") or "").strip(), (r.get("Valore") or "").strip(), (r.get("Verso") or "").strip().lower()
            if not lim or not val or verso not in ("max", "min"):
                esito, margine = "non verificato", ""
            else:
                L, V = float(lim.replace(",", ".")), float(val.replace(",", "."))
                ok = V <= L if verso == "max" else V >= L
                m = (L - V) if verso == "max" else (V - L)
                rel = abs(m) / abs(L) if L else 0
                esito = ("conforme" if ok else "non conforme")
                if ok and rel <= a.tolleranza:
                    esito = "conforme al limite"
                margine = f"{m:+.3g} {r.get('Unita','')}"
            conta[esito] = conta.get(esito, 0) + 1
            print(f"| {r['Criterio']} | {val} | {verso} {lim} | {esito} | {margine} | {r.get('Fonte_limite','')} | {r.get('Fonte_valore','')} |")
    print("\nRiepilogo: " + ", ".join(f"{k}: {v}" for k, v in conta.items()))


if __name__ == "__main__":
    main()
