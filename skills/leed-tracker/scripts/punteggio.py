#!/usr/bin/env python3
"""Somma i punti di una scorecard e stima il livello di certificazione.

La scorecard (CSV) e le soglie le fornisce l'utente dalla versione ufficiale
del protocollo: questo script non contiene crediti, punteggi né soglie.

CSV, colonne obbligatorie:
  Codice,Categoria,Credito,Tipo,Max,Stato,Punti
  Tipo:  Prerequisito | Credito
  Stato: Si | Forse | No | NA   (per i prerequisiti: Si | No | Da verificare)
  Punti: punti dichiarati (vuoto = Max se Stato=Si)

  python3 punteggio.py scorecard.csv --soglie "Certified=40,Silver=50,Gold=60,Platinum=80"
"""
import argparse, csv, sys
from collections import defaultdict


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--soglie", required=True, help='es. "Livello1=40,Livello2=50"')
    a = ap.parse_args()
    soglie = []
    for part in a.soglie.split(","):
        k, v = part.split("=")
        soglie.append((float(v), k.strip()))
    soglie.sort()
    tot = {"Si": 0.0, "Forse": 0.0}
    maxtot = 0.0
    cat = defaultdict(lambda: {"Si": 0.0, "Forse": 0.0, "Max": 0.0})
    prereq_ko, errori = [], []
    with open(a.csv, newline="", encoding="utf-8") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            tipo = (r.get("Tipo") or "").strip().lower()
            stato = (r.get("Stato") or "").strip()
            if tipo.startswith("prereq"):
                if stato != "Si":
                    prereq_ko.append(f"{r['Codice']} {r['Credito']} ({stato or 'vuoto'})")
                continue
            try:
                mx = float(r["Max"] or 0)
            except ValueError:
                errori.append(f"riga {i}: Max non numerico"); continue
            maxtot += mx
            cat[r["Categoria"]]["Max"] += mx
            if stato in ("Si", "Forse"):
                p = float(r["Punti"]) if (r.get("Punti") or "").strip() else mx
                if p > mx:
                    errori.append(f"riga {i}: punti {p} oltre il massimo {mx}")
                tot[stato] += p
                cat[r["Categoria"]][stato] += p
    def livello(p):
        lv = "nessuno"
        for s, n in soglie:
            if p >= s:
                lv = n
        return lv
    print("| Categoria | Si | Forse | Max |\n|---|---|---|---|")
    for c, v in cat.items():
        print(f"| {c} | {v['Si']:g} | {v['Forse']:g} | {v['Max']:g} |")
    print(f"\nPunti certi (Si): {tot['Si']:g} su {maxtot:g} -> livello: {livello(tot['Si'])}")
    print(f"Con i Forse: {tot['Si'] + tot['Forse']:g} -> livello: {livello(tot['Si'] + tot['Forse'])}")
    if prereq_ko:
        print("\nATTENZIONE: prerequisiti non confermati (nessuna certificazione possibile finché restano aperti):")
        for p in prereq_ko:
            print(" -", p)
    if errori:
        print("\nErrori:"); [print(" -", e) for e in errori]; sys.exit(1)


if __name__ == "__main__":
    main()
