#!/usr/bin/env python3
"""Test di fumo degli script inclusi nelle skill. Uso: python3 tools/test_script.py

Verifica che ogni script si avvii, produca l'output atteso su dati fittizi e,
per i calcoli, che alcuni risultati noti tornino. I test sui PDF richiedono
PyMuPDF e vengono saltati se non è installato.
"""
import json, math, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = ROOT / "skill"
ok, fail, skip = 0, 0, 0


def run(args, **kw):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, **kw)


def check(nome, cond, info=""):
    global ok, fail
    if cond:
        ok += 1; print(f"ok    {nome}")
    else:
        fail += 1; print(f"FAIL  {nome}\n{info}")


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    # registro
    r = S / "barriere-architettoniche-tracker/scripts/registro.py"
    a = run([r, "init", "--dir", t / "reg", "--titolo", "Prova", "--colonne", "Data,A,B"])
    b = run([r, "aggiungi", "--dir", t / "reg", "--valore", "A=x|y"])
    c = run([r, "aggiungi", "--dir", t / "reg", "--valore", "Z=1"])
    txt = (t / "reg/indice.md").read_text()
    check("registro: init, aggiungi, rifiuto colonne", a.returncode == 0 and b.returncode == 0 and c.returncode != 0 and "| x/y |" in txt, a.stderr + b.stderr)

    # parametri sismici: interpolazione e coefficienti
    p = run([S / "parametri-sismici/scripts/parametri_sismici.py", "--nodi", S / "parametri-sismici/assets/nodi-esempio-valori-fittizi.csv",
             "--lat", "43.7696", "--lon", "11.2558", "--vn", "50", "--classe-uso", "II", "--ag-unita", "g/10", "--sottosuolo", "C", "--topografica", "T1", "--json"])
    d = json.loads(p.stdout) if p.returncode == 0 else {}
    slv = d.get("stati_limite", {}).get("SLV", {})
    check("sismica: TR SLV = 475 anni circa", abs(slv.get("TR", 0) - 474.6) < 0.5, p.stderr)
    check("sismica: SS categoria C entro limiti", 1.0 <= slv.get("SS", 0) <= 1.5)
    tr_sld = -50 / math.log(1 - 0.63)
    check("sismica: TR SLD", abs(d["stati_limite"]["SLD"]["TR"] - round(tr_sld, 1)) < 0.11)

    # sole: solstizio d'inverno a Milano, altezza massima circa 21 gradi
    s = run([S / "studio-ombre/scripts/sole.py", "--lat", "45.4642", "--lon", "9.19", "--data", "2026-12-21", "--altezza", "10", "--fuso", "1"])
    alt = float(s.stdout.split("altezza massima ")[1].split("°")[0]) if "altezza massima" in s.stdout else 0
    check("sole: culminazione Milano 21/12 = 90-45,46-23,44", abs(alt - (90 - 45.4642 - 23.44)) < 0.5, s.stdout[-300:])

    # compenso DM 17/06/2016: P(1.000.000) = 0,03 + 10/1e6^0,4
    j = t / "c.json"
    j.write_text(json.dumps({"opere": [{"id": "X", "V": 1000000, "G": 1, "prestazioni": [{"codice": "Q", "Q": 1}]}], "spese_percentuale": None}))
    c = run([S / "calcolo-compenso/scripts/compenso_dm2016.py", j])
    atteso = 1000000 * (0.03 + 10 / 1000000 ** 0.4)
    val = c.stdout.split("Compenso CP: € ")[1].split("\n")[0].replace(".", "").replace(",", ".") if "Compenso CP" in c.stdout else "0"
    check("compenso: CP con V=1 M€, G=Q=1", abs(float(val) - atteso) < 0.01, c.stdout + c.stderr)

    # punteggio LEED (dati fittizi)
    sc = t / "s.csv"
    sc.write_text("Codice,Categoria,Credito,Tipo,Max,Stato,Punti\nP1,EA,Pre,Prerequisito,0,Si,\nC1,EA,X,Credito,10,Si,6\nC2,LT,Y,Credito,5,Forse,\n")
    l = run([S / "leed-tracker/scripts/punteggio.py", sc, "--soglie", "A=5,B=10"])
    check("leed: somma e livelli", "Punti certi (Si): 6 su 15 -> livello: A" in l.stdout and "Con i Forse: 11 -> livello: B" in l.stdout, l.stdout)

    # confronto criteri
    cc = t / "k.csv"
    cc.write_text("Criterio,Limite,Verso,Valore,Unita,Fonte_limite,Fonte_valore\nA,15,max,14,kWh,x,y\nB,0.6,max,0.7,1/h,x,y\nC,,max,1,,,\n")
    k = run([S / "passivhaus-casaclima-tracker/scripts/confronta_criteri.py", cc])
    check("criteri: conforme / non conforme / non verificato", "conforme: 1" in k.stdout and "non conforme: 1" in k.stdout and "non verificato: 1" in k.stdout, k.stdout)

    # normalizzazione abachi
    raw = t / "a.json"
    raw.write_text(json.dumps({"tipo": "porte", "pagine": [{"pagina": 1, "tavola": "ARC-21", "intestazioni": ["Cod.", "L", "H", "REI", "Colore"], "righe": [["P01", "80", "210", "EI 30", "bianco"]], "righe_incerte": [0]}]}))
    n = run([S / "estrazione-abachi/scripts/normalizza_abaco.py", "--raw", raw, "--tipo", "porte", "--out", t / "p.csv"])
    csvt = (t / "p.csv").read_text() if (t / "p.csv").exists() else ""
    check("abachi: sinonimi italiani e colonne extra", n.returncode == 0 and "P01,,80,210" in csvt and "EI 30" in csvt and "Colore" in csvt.splitlines()[0], n.stderr)

    # PDF (PyMuPDF)
    try:
        import pymupdf  # noqa: F401
    except ImportError:
        try:
            import fitz as pymupdf  # noqa: F401
        except ImportError:
            pymupdf = None
    if pymupdf is None:
        skip += 3; print("skip  test PDF (PyMuPDF non installato)")
    else:
        for nome, codici in (("v", ["ARC-01", "ARC-02", "STR-01"]), ("n", ["ARC-01", "ARC.02", "IE-01"])):
            doc = pymupdf.open()
            for c in codici:
                pg = doc.new_page(width=842, height=595); pg.insert_text((50, 100), "Pianta"); pg.insert_text((700, 570), c)
            doc.save(t / f"{nome}.pdf")
        m = run([S / "confronto-tavole/scripts/abbina_tavole.py", "--vecchio", t / "v.pdf", "--nuovo", t / "n.pdf", "--out", t / "ab.json"])
        res = json.loads((t / "ab.json").read_text()) if m.returncode == 0 else {}
        check("pdf: abbinamento per codice", len(res.get("coppie", [])) == 1 and len(res.get("coppie_da_verificare", [])) == 1 and len(res.get("aggiunte", [])) == 1, m.stdout + m.stderr)
        tree = t / "b.json"
        tree.write_text(json.dumps({"gruppi": [{"etichetta": "ARC", "figli": [{"etichetta": "ARC-01", "pagina": 1}, {"etichetta": "ARC-02", "pagina": 2}]}]}))
        bk = run([S / "segnalibri-tavole-pdf/scripts/applica_segnalibri.py", "--pdf", t / "v.pdf", "--albero", tree, "--out", t / "vb.pdf"])
        check("pdf: segnalibri", bk.returncode == 0 and len(pymupdf.open(t / "vb.pdf").get_toc()) == 3, bk.stdout + bk.stderr)
        cs = run([S / "confronto-tavole/scripts/confronta_tavola.py", "--old", t / "v.pdf", "--new", t / "n.pdf", "--old-page", "1", "--new-page", "1", "--sheet", "ARC-01", "--out-dir", t / "diff"])
        check("pdf: confronto tavola identica", cs.returncode == 0 and (t / "diff/ARC-01.json").exists(), cs.stdout + cs.stderr)

print(f"\n{ok} ok, {fail} falliti, {skip} saltati")
sys.exit(1 if fail else 0)
