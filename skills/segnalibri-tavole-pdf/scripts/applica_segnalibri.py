#!/usr/bin/env python3
"""Applica un albero di segnalibri a un PDF di elaborati (PyMuPDF).

JSON:
  {"gruppi": [
     {"etichetta": "Architettonico (ARC)", "figli": [
        {"etichetta": "ARC-01 — Planimetria generale", "pagina": 3},
        {"etichetta": "ARC-02 — Pianta piano terra", "pagina": 4}
     ]},
     {"etichetta": "Strutture (STR)", "figli": [...]}
  ]}
"pagina" è 1-based. I gruppi senza pagina puntano alla prima pagina del primo figlio.
Il file originale non viene mai sovrascritto.

  python3 applica_segnalibri.py --pdf set.pdf --albero segnalibri.json --out set-con-segnalibri.pdf
Richiede PyMuPDF (pip install PyMuPDF).
"""
import argparse, json, sys
from pathlib import Path

try:
    import pymupdf
except ImportError:
    try:
        import fitz as pymupdf
    except ImportError:
        sys.exit("ERRORE: PyMuPDF non installato. Installare con: pip install PyMuPDF")


def prima_pagina(nodo):
    if nodo.get("pagina"):
        return int(nodo["pagina"])
    for f in nodo.get("figli", []):
        p = prima_pagina(f)
        if p:
            return p
    return None


def appiattisci(nodi, livello, n_pag, toc, errori):
    for nd in nodi:
        p = prima_pagina(nd)
        if p is None or not (1 <= p <= n_pag):
            errori.append(f"'{nd.get('etichetta')}': pagina {p} fuori intervallo 1-{n_pag}")
            continue
        toc.append([livello, str(nd["etichetta"]), p])
        appiattisci(nd.get("figli", []), livello + 1, n_pag, toc, errori)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--albero", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if Path(a.out).resolve() == Path(a.pdf).resolve():
        sys.exit("ERRORE: --out deve essere diverso dal PDF originale")
    albero = json.loads(Path(a.albero).read_text(encoding="utf-8"))
    doc = pymupdf.open(a.pdf)
    toc, errori = [], []
    appiattisci(albero.get("gruppi", []), 1, doc.page_count, toc, errori)
    if errori:
        print("ERRORI:\n - " + "\n - ".join(errori)); sys.exit(1)
    doc.set_toc(toc)
    doc.save(a.out, garbage=3, deflate=True)
    foglie = sum(1 for i, t in enumerate(toc) if i + 1 == len(toc) or toc[i + 1][0] <= t[0])
    print(f"Scritto {a.out}: {len(toc)} segnalibri ({foglie} foglie) su {doc.page_count} pagine")


if __name__ == "__main__":
    main()
