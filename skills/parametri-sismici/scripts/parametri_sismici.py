#!/usr/bin/env python3
"""Parametri di pericolosità sismica di un sito secondo l'impostazione NTC 2018.

Il sito non viene "cercato": i valori dei 4 nodi del reticolo che circondano il
sito li fornisce l'utente (Allegato B alle NTC 2008, richiamato dalle NTC 2018,
o file esportato da un software di cui l'utente si assume la fonte).

Calcola:
  1. VR = VN * CU e TR = -VR / ln(1 - PVR) per SLO, SLD, SLV, SLC;
  2. per ciascun TR tabellato, ag/F0/Tc* nel sito come media pesata con
     l'inverso della distanza dai 4 nodi (Allegato A);
  3. per TR non tabellati, interpolazione logaritmica tra i due TR adiacenti;
  4. (opzionale) SS, CC, ST per categoria di sottosuolo e topografica.

Costanti normative usate (verificarle sul testo vigente prima dell'uso):
  PVR: SLO 81%, SLD 63%, SLV 10%, SLC 5% (NTC 2018 Tab. 3.2.I)
  CU:  classe I 0,7 - II 1,0 - III 1,5 - IV 2,0 (NTC 2018 Tab. 2.4.II)
  SS, CC: NTC 2018 Tab. 3.2.IV; ST: Tab. 3.2.V

CSV dei nodi (una riga per nodo e per TR):
  ID,LAT,LON,TR,ag,F0,Tc
Esempio d'uso:
  python3 parametri_sismici.py --nodi nodi.csv --lat 43.7696 --lon 11.2558 \
      --vn 50 --classe-uso II --ag-unita g/10 --sottosuolo C --topografica T1
Solo libreria standard.
"""
import argparse, csv, json, math, sys
from collections import defaultdict

PVR = {"SLO": 0.81, "SLD": 0.63, "SLV": 0.10, "SLC": 0.05}
CU = {"I": 0.7, "II": 1.0, "III": 1.5, "IV": 2.0}
ST = {"T1": 1.0, "T2": 1.2, "T3": 1.2, "T4": 1.4}


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def ss_cc(cat, ag_g, f0, tc):
    x = f0 * ag_g
    if cat == "A":
        return 1.0, 1.0
    if cat == "B":
        return min(max(1.40 - 0.40 * x, 1.00), 1.20), 1.10 * tc ** -0.20
    if cat == "C":
        return min(max(1.70 - 0.60 * x, 1.00), 1.50), 1.05 * tc ** -0.33
    if cat == "D":
        return min(max(2.40 - 1.50 * x, 0.90), 1.80), 1.25 * tc ** -0.50
    if cat == "E":
        return min(max(2.00 - 1.10 * x, 1.00), 1.60), 1.15 * tc ** -0.40
    raise SystemExit(f"Categoria di sottosuolo non gestita: {cat} (A-E)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--nodi", required=True)
    ap.add_argument("--lat", type=float, required=True)
    ap.add_argument("--lon", type=float, required=True)
    ap.add_argument("--vn", type=float, required=True, help="vita nominale in anni")
    ap.add_argument("--classe-uso", required=True, choices=CU.keys())
    ap.add_argument("--ag-unita", required=True, choices=["g", "g/10"], help="unità di ag nel CSV")
    ap.add_argument("--sottosuolo", choices=list("ABCDE"))
    ap.add_argument("--topografica", choices=ST.keys())
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    nodi = defaultdict(dict)
    pos = {}
    with open(a.nodi, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            nid = r["ID"].strip()
            pos[nid] = (float(r["LAT"]), float(r["LON"]))
            k = 10.0 if a.ag_unita == "g/10" else 1.0
            nodi[nid][int(float(r["TR"]))] = (float(r["ag"]) / k, float(r["F0"]), float(r["Tc"]))
    if len(nodi) != 4:
        sys.exit(f"Servono esattamente 4 nodi, trovati {len(nodi)}")
    trs = sorted(set.intersection(*(set(v) for v in nodi.values())))
    if len(trs) < 2:
        sys.exit("I nodi devono avere in comune almeno due periodi di ritorno")

    dist = {n: haversine(a.lat, a.lon, *pos[n]) for n in nodi}
    if min(dist.values()) < 1e-6:
        base = min(dist, key=dist.get)
        sito = {tr: nodi[base][tr] for tr in trs}
    else:
        w = {n: 1 / d for n, d in dist.items()}
        sw = sum(w.values())
        sito = {tr: tuple(sum(w[n] * nodi[n][tr][i] for n in nodi) / sw for i in range(3)) for tr in trs}

    vr = a.vn * CU[a.classe_uso]
    out = {"VN": a.vn, "CU": CU[a.classe_uso], "VR": vr, "distanze_km": {n: round(d, 3) for n, d in dist.items()}, "stati_limite": {}}
    for sl, p in PVR.items():
        tr = -vr / math.log(1 - p)
        if tr <= trs[0]:
            t1, t2 = trs[0], trs[1]
            nota = "TR sotto il minimo tabellato: estrapolazione" if tr < trs[0] else ""
        elif tr >= trs[-1]:
            t1, t2 = trs[-2], trs[-1]
            nota = "TR sopra il massimo tabellato: estrapolazione" if tr > trs[-1] else ""
        else:
            t1 = max(t for t in trs if t <= tr); t2 = min(t for t in trs if t > tr); nota = ""
        vals = []
        for i in range(3):
            p1, p2 = sito[t1][i], sito[t2][i]
            vals.append(math.exp(math.log(p1) + math.log(p2 / p1) * math.log(tr / t1) / math.log(t2 / t1)))
        ag, f0, tc = vals
        rec = {"PVR": p, "TR": round(tr, 1), "ag_g": round(ag, 4), "F0": round(f0, 3), "Tc_s": round(tc, 3), "TR_interpolazione": [t1, t2]}
        if nota:
            rec["nota"] = nota
        if a.sottosuolo:
            ss, cc = ss_cc(a.sottosuolo, ag, f0, tc)
            rec.update({"SS": round(ss, 3), "CC": round(cc, 3)})
            if a.topografica:
                rec["ST"] = ST[a.topografica]
                rec["S"] = round(ss * ST[a.topografica], 3)
        out["stati_limite"][sl] = rec

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2)); return
    print(f"VN = {a.vn} anni, CU = {CU[a.classe_uso]}, VR = {vr} anni")
    print("Distanze dai nodi (km): " + ", ".join(f"{n}: {d:.3f}" for n, d in dist.items()))
    print("| SL | PVR | TR (anni) | ag (g) | F0 | Tc* (s) | SS | CC | ST |")
    print("|---|---|---|---|---|---|---|---|---|")
    for sl, r in out["stati_limite"].items():
        print(f"| {sl} | {r['PVR']:.0%} | {r['TR']} | {r['ag_g']} | {r['F0']} | {r['Tc_s']} | {r.get('SS','')} | {r.get('CC','')} | {r.get('ST','')} |")
        if r.get("nota"):
            print(f"  Nota {sl}: {r['nota']}")


if __name__ == "__main__":
    main()
