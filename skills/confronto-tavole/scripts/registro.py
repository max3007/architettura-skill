#!/usr/bin/env python3
"""Registro: crea e aggiorna un indice Markdown (tabella) in una cartella di lavoro.

Script unico condiviso da tutte le skill del catalogo architettura-skill che
tengono un registro in docs/. Solo libreria standard, nessuna dipendenza.

  python3 scripts/registro.py init --dir docs/esodo \
      --titolo "Verifiche di esodo" --colonne "Data,Area,Norma,Esito,File"
  python3 scripts/registro.py aggiungi --dir docs/esodo \
      --valore Data=2026-12-02 --valore Area="Piano 1" --valore Esito=conforme
  python3 scripts/registro.py elenca --dir docs/esodo

Regole: non cancella mai righe, non riordina, rifiuta colonne sconosciute,
sostituisce '|' nei valori per non rompere la tabella.
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

INDICE = "indice.md"


def leggi_colonne(path: Path):
    for riga in path.read_text(encoding="utf-8").splitlines():
        if riga.startswith("|") and not set(riga.replace("|", "").strip()) <= {"-", ":", " "}:
            return [c.strip() for c in riga.strip().strip("|").split("|")]
    raise SystemExit(f"Nessuna intestazione di tabella in {path}")


def cmd_init(a):
    d = Path(a.dir)
    d.mkdir(parents=True, exist_ok=True)
    p = d / INDICE
    if p.exists():
        print(f"Indice già presente: {p}")
        return
    colonne = [c.strip() for c in a.colonne.split(",") if c.strip()]
    if not colonne:
        raise SystemExit("Indicare almeno una colonna con --colonne")
    oggi = dt.date.today().isoformat()
    testo = (f"# {a.titolo}\n\nCreato il {oggi}. Righe aggiunte in coda; nessuna riga viene cancellata.\n\n"
             "| " + " | ".join(colonne) + " |\n|" + "|".join("---" for _ in colonne) + "|\n")
    p.write_text(testo, encoding="utf-8")
    print(f"Creato: {p}")


def cmd_aggiungi(a):
    p = Path(a.dir) / INDICE
    if not p.exists():
        raise SystemExit(f"{p} non esiste: eseguire prima 'init'")
    colonne = leggi_colonne(p)
    valori = {}
    for v in a.valore or []:
        if "=" not in v:
            raise SystemExit(f"Valore '{v}' non nel formato Colonna=valore")
        k, val = v.split("=", 1)
        k = k.strip()
        if k not in colonne:
            raise SystemExit(f"Colonna sconosciuta '{k}'. Colonne: {', '.join(colonne)}")
        valori[k] = val.strip().replace("|", "/").replace("\n", " ")
    if "Data" in colonne and "Data" not in valori:
        valori["Data"] = dt.date.today().isoformat()
    riga = "| " + " | ".join(valori.get(c, "") for c in colonne) + " |\n"
    testo = p.read_text(encoding="utf-8")
    if not testo.endswith("\n"):
        testo += "\n"
    p.write_text(testo + riga, encoding="utf-8")
    print(f"Aggiunta riga a {p}")


def cmd_elenca(a):
    p = Path(a.dir) / INDICE
    if not p.exists():
        raise SystemExit(f"{p} non esiste")
    sys.stdout.write(p.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init"); i.add_argument("--dir", required=True); i.add_argument("--titolo", required=True); i.add_argument("--colonne", required=True)
    g = sub.add_parser("aggiungi"); g.add_argument("--dir", required=True); g.add_argument("--valore", action="append")
    e = sub.add_parser("elenca"); e.add_argument("--dir", required=True)
    a = ap.parse_args()
    {"init": cmd_init, "aggiungi": cmd_aggiungi, "elenca": cmd_elenca}[a.cmd](a)


if __name__ == "__main__":
    main()
