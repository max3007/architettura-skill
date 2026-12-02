#!/usr/bin/env python3
"""Abbina le pagine di due PDF di elaborati per codice di tavola letto nel cartiglio.

L'ordine delle pagine non si usa: tra una revisione e l'altra le tavole si
aggiungono e si tolgono. Ispirato a archaiflow-skills (drawing-diff/
match_sheets.py, MIT), riscritto per le convenzioni italiane di codifica:

  A01, A.01, ARC-01, ARC_01, TAV.3, TAV 03, S-101, IE-02, IM.03, AR.PE.01,
  codici ISO 19650/UNI 11337 tipo PRG-STU-ZZ-01-DR-A-0001

Uso:
  python3 abbina_tavole.py --vecchio rev0.pdf --nuovo rev1.pdf --out docs/confronti/abbinamento.json
  python3 abbina_tavole.py ... --forza 12=ARC-05 --forza nuovo:3=STR-01
Richiede PyMuPDF (pip install PyMuPDF).
"""
import argparse, json, re, sys
from pathlib import Path

try:
    import pymupdf
except ImportError:
    try:
        import fitz as pymupdf
    except ImportError:
        sys.exit("ERRORE: PyMuPDF non installato. Installare con: pip install PyMuPDF")

CODICE_RE = re.compile(
    r"^(?:TAV\.?\s?)?"
    r"(?:[A-Z]{1,4}[-._]?){1,3}\d{1,4}(?:[-._]\d{1,4})*[A-Z]?$"
    r"|^(?:[A-Z0-9]{2,6}-){5,6}\d{3,5}$"
)
TAV_RE = re.compile(r"^TAV\.?$", re.I)
ANGOLO_X, ANGOLO_Y = 0.55, 0.50  # cartiglio in basso a destra (convenzione prevalente)


def chiave_larga(c):
    return re.sub(r"[-._ ]|^TAV", "", c.upper())


def codice_pagina(page):
    parole = page.get_text("words")
    if not parole:
        return None, "senza-testo"
    r = page.rect
    cx, cy = r.width * ANGOLO_X, r.height * ANGOLO_Y
    angolo, altrove = [], []
    prev = None
    for x0, y0, x1, y1, w, *_ in parole:
        t = w.strip().upper().rstrip(",;:")
        cand = None
        if prev and TAV_RE.match(prev) and re.fullmatch(r"\d{1,3}[A-Z]?", t):
            cand = f"TAV.{t}"
        elif CODICE_RE.match(t) and re.search(r"\d", t) and re.search(r"[A-Z]", t):
            cand = t
        prev = t
        if not cand:
            continue
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        d = ((r.width - mx) ** 2 + (r.height - my) ** 2) ** 0.5
        (angolo if mx >= cx and my >= cy else altrove).append((d, cand))
    if angolo:
        return min(angolo)[1], "cartiglio"
    if altrove:
        return min(altrove)[1], "corpo-pagina"
    return None, "codice-non-trovato"


def leggi(path, forzati):
    doc = pymupdf.open(path)
    out = []
    for i, p in enumerate(doc, start=1):
        if i in forzati:
            out.append({"pagina": i, "codice": forzati[i], "origine": "forzato"}); continue
        c, o = codice_pagina(p)
        out.append({"pagina": i, "codice": c, "origine": o})
    doc.close()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vecchio", required=True)
    ap.add_argument("--nuovo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--forza", action="append", metavar="[vecchio:|nuovo:]PAGINA=CODICE")
    a = ap.parse_args()
    fv, fn = {}, {}
    for raw in a.forza or []:
        tgt = "entrambi"
        if raw.startswith(("vecchio:", "nuovo:")):
            tgt, raw = raw.split(":", 1)
        pg, cod = raw.split("=", 1)
        if tgt in ("vecchio", "entrambi"): fv[int(pg)] = cod.strip().upper()
        if tgt in ("nuovo", "entrambi"): fn[int(pg)] = cod.strip().upper()
    V, N = leggi(a.vecchio, fv), leggi(a.nuovo, fn)
    ev, en = {}, {}
    for p in V:
        if p["codice"]: ev.setdefault(p["codice"], []).append(p["pagina"])
    for p in N:
        if p["codice"]: en.setdefault(p["codice"], []).append(p["pagina"])
    lv = {}
    for p in N:
        if p["codice"]: lv.setdefault(chiave_larga(p["codice"]), []).append(p["pagina"])
    coppie, larghe, uv, un = [], [], set(), set()
    for c, pv in ev.items():
        if c in en:
            for x, y in zip(pv, en[c]):
                coppie.append({"codice": c, "pagina_vecchio": x, "pagina_nuovo": y}); uv.add(x); un.add(y)
    for c, pv in ev.items():
        k = chiave_larga(c)
        if c in en or k not in lv: continue
        for x, y in zip(pv, lv[k]):
            if x in uv or y in un: continue
            nc = next(p["codice"] for p in N if p["pagina"] == y)
            larghe.append({"codice": c, "codice_nuovo": nc, "pagina_vecchio": x, "pagina_nuovo": y}); uv.add(x); un.add(y)
    res = {
        "vecchio": Path(a.vecchio).name, "nuovo": Path(a.nuovo).name,
        "coppie": sorted(coppie, key=lambda p: p["codice"]),
        "coppie_da_verificare": larghe,
        "rimosse": [p for p in V if p["codice"] and p["pagina"] not in uv],
        "aggiunte": [p for p in N if p["codice"] and p["pagina"] not in un],
        "illeggibili_vecchio": [p for p in V if not p["codice"]],
        "illeggibili_nuovo": [p for p in N if not p["codice"]],
    }
    o = Path(a.out); o.parent.mkdir(parents=True, exist_ok=True)
    o.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Scritto: {o}")
    print(f"  abbinate {len(res['coppie'])}, da verificare {len(larghe)}, aggiunte {len(res['aggiunte'])}, rimosse {len(res['rimosse'])}")
    ill = len(res["illeggibili_vecchio"]) + len(res["illeggibili_nuovo"])
    if ill:
        print(f"  illeggibili {ill}: leggere a vista e rilanciare con --forza PAGINA=CODICE")


if __name__ == "__main__":
    main()
