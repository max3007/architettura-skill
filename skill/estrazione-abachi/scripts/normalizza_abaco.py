#!/usr/bin/env python3
"""Normalizza un abaco estratto (JSON) in un CSV con colonne standard italiane.

JSON in ingresso (prodotto da Claude leggendo le pagine del PDF):
  {"tipo": "porte"|"finestre"|"finiture"|"apparecchiature",
   "pdf": "set.pdf",
   "pagine": [{"pagina": 42, "tavola": "ARC-21",
               "intestazioni": ["Cod.", "L", "H", "REI", "Note"],
               "righe": [["P01", "80", "210", "EI 30", ""]],
               "righe_incerte": [0]}]}

Le colonne non riconosciute sono conservate in coda con il nome originale.
  python3 normalizza_abaco.py --raw abaco.json --tipo porte --out docs/abachi/porte.csv [--anteprima porte.md]
Solo libreria standard.
"""
import argparse, csv, json, sys
from pathlib import Path

SINONIMI = {
    "porte": {
        "Codice": ["codice", "cod", "cod.", "sigla", "n", "n.", "nr", "id", "tipo porta", "rif"],
        "Tipo": ["tipo", "tipologia", "tip."],
        "Larghezza": ["l", "larghezza", "luce netta", "l netta", "larg.", "b"],
        "Altezza": ["h", "altezza", "alt.", "h netta"],
        "Spessore": ["sp", "sp.", "spessore", "s"],
        "Materiale": ["materiale", "mat.", "anta", "finitura anta"],
        "Telaio": ["telaio", "controtelaio", "stipite"],
        "Apertura": ["apertura", "verso", "senso di apertura", "manovra"],
        "Ferramenta": ["ferramenta", "accessori", "maniglia", "maniglione", "chiudiporta"],
        "ResistenzaFuoco": ["rei", "ei", "resistenza al fuoco", "classe fuoco", "classe ei", "tagliafuoco"],
        "Acustica": ["rw", "acustica", "isolamento acustico"],
        "Note": ["note", "osservazioni", "annotazioni"],
    },
    "finestre": {
        "Codice": ["codice", "cod", "cod.", "sigla", "n", "n.", "id", "tipo serramento", "rif"],
        "Tipo": ["tipo", "tipologia"],
        "Larghezza": ["l", "larghezza", "luce", "b", "larg."],
        "Altezza": ["h", "altezza", "alt."],
        "Materiale": ["materiale", "telaio", "profilo", "mat."],
        "Vetro": ["vetro", "vetrata", "vetrocamera", "composizione vetro"],
        "Uw": ["uw", "trasmittanza", "u"],
        "FattoreSolare": ["g", "ggl", "fattore solare"],
        "Apertura": ["apertura", "manovra", "tipo apertura"],
        "Oscurante": ["oscurante", "avvolgibile", "persiana", "schermatura", "frangisole"],
        "Note": ["note", "osservazioni"],
    },
    "finiture": {
        "CodiceLocale": ["codice", "cod", "n. locale", "locale n", "n", "n.", "codice locale"],
        "NomeLocale": ["locale", "nome", "nome locale", "destinazione", "ambiente"],
        "Pavimento": ["pavimento", "pav.", "pavimentazione"],
        "Battiscopa": ["battiscopa", "zoccolino"],
        "Pareti": ["pareti", "parete", "finitura pareti", "rivestimento"],
        "Soffitto": ["soffitto", "controsoffitto", "plafone"],
        "AltezzaNetta": ["h", "h netta", "altezza", "altezza netta"],
        "Note": ["note", "osservazioni"],
    },
    "apparecchiature": {
        "Sigla": ["sigla", "codice", "tag", "id", "n", "n."],
        "Descrizione": ["descrizione", "apparecchiatura", "denominazione", "oggetto"],
        "Produttore": ["produttore", "marca", "costruttore"],
        "Modello": ["modello", "tipo", "codice prodotto"],
        "Potenza": ["potenza", "kw", "w", "pot."],
        "Alimentazione": ["alimentazione", "tensione", "v"],
        "Peso": ["peso", "kg"],
        "Note": ["note", "osservazioni"],
    },
}
META = ["TavolaOrigine", "PaginaOrigine", "Incerto"]


def mappa(tipo):
    m = {}
    for std, syn in SINONIMI[tipo].items():
        for s in syn + [std.lower()]:
            m[s] = std
    return m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--tipo", required=True, choices=SINONIMI.keys())
    ap.add_argument("--out", required=True)
    ap.add_argument("--anteprima")
    a = ap.parse_args()
    raw = json.loads(Path(a.raw).read_text(encoding="utf-8"))
    if raw.get("tipo") and raw["tipo"] != a.tipo:
        print(f"AVVISO: --tipo={a.tipo} ma il JSON dichiara {raw['tipo']}", file=sys.stderr)
    M, std = mappa(a.tipo), list(SINONIMI[a.tipo])
    extra, righe = [], []
    for pg in raw.get("pagine", []):
        cols = []
        for h in pg.get("intestazioni", []):
            k = M.get(h.strip().lower().rstrip(":"))
            if k is None:
                if h not in extra: extra.append(h)
                cols.append(h)
            else:
                cols.append(k)
        incerte = set(pg.get("righe_incerte", []))
        for i, r in enumerate(pg.get("righe", [])):
            o = {c: "" for c in std + extra}
            for c, v in zip(cols, r):
                o[c] = (o[c] + " / " + v) if o.get(c) else v
            o.update({"TavolaOrigine": pg.get("tavola", ""), "PaginaOrigine": pg.get("pagina", ""), "Incerto": "sì" if i in incerte else ""})
            righe.append(o)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    cols = std + extra + META
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(righe)
    if extra:
        print(f"NOTA: {len(extra)} colonne non riconosciute conservate in coda: {', '.join(extra)}", file=sys.stderr)
    print(f"Scritto {out}: {len(righe)} righe")
    if a.anteprima:
        L = [f"# Abaco {a.tipo} — anteprima", "", f"Origine: `{raw.get('pdf','')}`, prime {min(20, len(righe))} righe.", "",
             "| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
        for r in righe[:20]:
            L.append("| " + " | ".join(str(r.get(c, "")).replace("|", "/") for c in cols) + " |")
        Path(a.anteprima).write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
