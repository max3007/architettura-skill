#!/usr/bin/env python3
"""Build e validazione del catalogo architettura-skill.

Fonte unica: skill/<nome>/SKILL.md, agenti/<nome>.md, comandi/<nome>.md.
Genera:
  - .claude-plugin/marketplace.json  (bundle per area + un plugin per strumento)
  - CATALOGO.md                       (indice leggibile su GitHub)
  - sito/dati/catalogo.json           (dati per il sito di consultazione)
Controlla:
  - frontmatter obbligatorio, nome = cartella/file, area valida, nomi unici
  - copie di tools/registro.py identiche all'originale
  - riferimenti `nome-skill` a strumenti inesistenti (avviso)

Uso:  python3 tools/build.py           (genera)
      python3 tools/build.py --check   (verifica che i file generati siano aggiornati)
"""
import argparse, json, re, sys, hashlib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
VERSION = (ROOT / "VERSION").read_text().strip()
REPO = "max3007/architettura-skill"
MARKETPLACE = "architettura-skill"
SITE_URL = "https://max3007.github.io/architettura-skill/"

AREE = [
    {"id": "progettazione", "plugin": "progettazione-tipologie",
     "titolo": "Progettazione e tipologie",
     "descrizione": "Dal brief al concept: programma, distribuzione, pianta, sezione, prospetti, interni e lettura critica del progetto, con i consulenti per tipologia edilizia."},
    {"id": "normativa", "plugin": "normativa-urbanistica",
     "titolo": "Normativa, urbanistica e sicurezza",
     "descrizione": "Titoli abilitativi, stato legittimo, PRG e vincoli, prevenzione incendi, barriere architettoniche, requisiti igienico-sanitari, sismica e rapporti con gli enti."},
    {"id": "strutture-impianti", "plugin": "strutture-impianti",
     "titolo": "Strutture e impianti",
     "descrizione": "Coordinamento con strutturista e impiantisti: lettura di calcoli e tavole, predimensionamenti, cavedi, locali tecnici, acustica e attraversamenti."},
    {"id": "involucro-energia", "plugin": "involucro-energia",
     "titolo": "Involucro, energia e sostenibilità",
     "descrizione": "Stratigrafie, nodi, condensa, tenuta all'aria, infiltrazioni, Legge 10 e APE, CAM edilizia, LEED, CasaClima/Passivhaus, carbonio incorporato e bonus edilizi."},
    {"id": "cantiere", "plugin": "appalto-cantiere",
     "titolo": "Elaborati, appalto e direzione lavori",
     "descrizione": "Elaborati e capitolati, computi e offerte, campionature, chiarimenti, varianti, SAL, sicurezza in cantiere, chiusura lavori e collaudo."},
    {"id": "studio", "plugin": "studio-professionale",
     "titolo": "Studio professionale e contratti",
     "descrizione": "Compensi (DM 17/06/2016), disciplinari d'incarico, gare, polizze, contenzioso, organizzazione dello studio e comunicazione con il committente."},
]
AREA_IDS = {a["id"] for a in AREE}
TIPI = {"skill": "skill", "agente": "agente", "comando": "comando"}


def frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path}: frontmatter mancante")
    return yaml.safe_load(m.group(1)) or {}, m.group(2).strip() + "\n"


def tags(v):
    if isinstance(v, list):
        return [str(x).strip() for x in v if str(x).strip()]
    return [t.strip() for t in str(v or "").split(",") if t.strip()]


def load():
    errors, items = [], []
    for d in sorted((ROOT / "skill").iterdir()):
        if not d.is_dir():
            continue
        f = d / "SKILL.md"
        if not f.exists():
            errors.append(f"{d}: SKILL.md mancante"); continue
        fm, body = frontmatter(f)
        meta = fm.get("metadata") or {}
        extra = set(fm) - {"name", "description", "license", "metadata", "allowed-tools", "compatibility"}
        if extra:
            errors.append(f"{f}: campi non ammessi nel frontmatter di una skill: {sorted(extra)}")
        if fm.get("name") != d.name:
            errors.append(f"{f}: name '{fm.get('name')}' diverso dalla cartella '{d.name}'")
        files = sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts)
        items.append(dict(tipo="skill", nome=d.name, path=f"skill/{d.name}", fm=fm, meta=meta, body=body, file=files, src=f))
    for kind, folder, pattern in (("agente", "agenti", "*.md"), ("comando", "comandi", "*/*.md")):
        for f in sorted((ROOT / folder).glob(pattern)):
            fm, body = frontmatter(f)
            nome = f.stem
            if kind == "comando" and f.parent.name != nome:
                errors.append(f"{f}: il comando deve stare in comandi/{nome}/{nome}.md")
            if kind == "agente" and fm.get("name") != nome:
                errors.append(f"{f}: name '{fm.get('name')}' diverso dal file")
            meta = {k: fm.get(k) for k in ("titolo", "sintesi", "area", "tag", "sostituisce")}
            items.append(dict(tipo=kind, nome=nome, path=(f"{folder}/{nome}" if kind == "comando" else f"{folder}/{f.name}"), fm=fm, meta=meta, body=body, file=[], src=f))
    seen = {}
    for it in items:
        m, fm = it["meta"], it["fm"]
        for k in ("titolo", "sintesi", "area"):
            if not m.get(k):
                errors.append(f"{it['src']}: manca '{k}'")
        if m.get("area") not in AREA_IDS:
            errors.append(f"{it['src']}: area '{m.get('area')}' non valida")
        desc = fm.get("description") or ""
        if len(desc) < 80:
            errors.append(f"{it['src']}: description assente o troppo corta")
        if len(desc) > 1024:
            errors.append(f"{it['src']}: description oltre 1024 caratteri ({len(desc)})")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", it["nome"]):
            errors.append(f"{it['src']}: nome non in kebab-case")
        if it["nome"] in seen:
            errors.append(f"nome duplicato: {it['nome']} ({seen[it['nome']]} e {it['src']})")
        seen[it["nome"]] = it["src"]
        if len(it["body"]) < 600:
            errors.append(f"{it['src']}: corpo troppo breve ({len(it['body'])} caratteri)")
    return items, errors


def check_registro(errors):
    master = (ROOT / "tools" / "registro.py").read_bytes()
    for p in ROOT.glob("skill/*/scripts/registro.py"):
        if p.read_bytes() != master:
            errors.append(f"{p}: diverso da tools/registro.py (esegui tools/build.py --sync)")


def sync_registro():
    master = (ROOT / "tools" / "registro.py").read_bytes()
    for p in ROOT.glob("skill/*/scripts/registro.py"):
        p.write_bytes(master)


def warn_refs(items):
    names = {it["nome"] for it in items}
    warns = []
    for it in items:
        for ref in set(re.findall(r"`/?([a-z0-9]+(?:-[a-z0-9]+)+)`", it["body"] + str(it["fm"].get("description", "")))):
            if ref not in names and not ref.startswith(("docs", "uni-", "en-")) and "/" not in ref:
                if re.search(r"(builder|tracker|review|verifica|progetto|lettura|revisione|spiega|registro|analisi|studio)", ref):
                    warns.append(f"{it['src'].relative_to(ROOT)}: riferimento a `{ref}` inesistente")
    return warns


def build_marketplace(items):
    plugins = []
    def comps(sel):
        out = {}
        sk = [f"./{i['path']}" for i in sel if i["tipo"] == "skill"]
        ag = [f"./{i['path']}" for i in sel if i["tipo"] == "agente"]
        cm = [f"./{i['path']}" for i in sel if i["tipo"] == "comando"]
        if sk: out["skills"] = sk
        if ag: out["agents"] = ag
        if cm: out["commands"] = cm
        return out
    def counts(sel):
        n = lambda t: sum(1 for i in sel if i["tipo"] == t)
        return f"{n('skill')} skill, {n('agente')} agenti e {n('comando')} comandi"
    base = {"author": {"name": "architettura-skill", "url": f"https://github.com/{REPO}"},
            "license": "MIT", "source": "./", "strict": False, "version": VERSION}
    allsel = items
    plugins.append({"name": "architettura-completo", **base,
                    "description": f"Tutto il catalogo per la professione di architetto in Italia: {counts(allsel)}.",
                    "category": "bundle", "homepage": SITE_URL, **comps(allsel)})
    for a in AREE:
        sel = [i for i in items if i["meta"]["area"] == a["id"]]
        plugins.append({"name": a["plugin"], **base,
                        "description": f"{a['titolo']}: {counts(sel)}. {a['descrizione']}",
                        "category": "bundle", "homepage": f"{SITE_URL}#/area/{a['id']}", **comps(sel)})
    for i in sorted(items, key=lambda x: (x["tipo"], x["nome"])):
        plugins.append({"name": i["nome"], **base, "description": i["meta"]["sintesi"],
                        "category": i["tipo"], "homepage": f"{SITE_URL}#/{i['tipo']}/{i['nome']}",
                        "keywords": tags(i["meta"].get("tag")), **comps([i])})
    return {
        "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
        "name": MARKETPLACE,
        "owner": {"name": "architettura-skill", "url": f"https://github.com/{REPO}"},
        "metadata": {"description": "Skill, agenti e comandi di Claude per la professione di architetto in Italia: sei bundle per area, poi ogni strumento singolarmente.",
                     "version": VERSION},
        "plugins": plugins,
    }


def build_site(items):
    out = []
    for i in items:
        m = i["meta"]
        out.append({
            "tipo": i["tipo"], "nome": i["nome"], "titolo": m["titolo"], "sintesi": m["sintesi"],
            "area": m["area"], "tag": tags(m.get("tag")), "descrizione": i["fm"].get("description", ""),
            "sostituisce": m.get("sostituisce") or "", "argomenti": i["fm"].get("argument-hint", ""),
            "strumenti": i["fm"].get("tools", ""), "file": i["file"], "percorso": i["path"],
            "testo": i["body"],
        })
    return {"versione": VERSION, "repo": REPO, "marketplace": MARKETPLACE, "aree": AREE,
            "elementi": sorted(out, key=lambda x: (x["area"], x["tipo"], x["titolo"].lower()))}


def build_catalogo_md(items):
    lines = ["# Catalogo", "", f"Versione {VERSION}. File generato da `tools/build.py`: non modificarlo a mano.", "",
             f"Consultazione online: {SITE_URL}", ""]
    for a in AREE:
        sel = [i for i in items if i["meta"]["area"] == a["id"]]
        lines += [f"## {a['titolo']}", "", a["descrizione"], "", f"Plugin: `{a['plugin']}@{MARKETPLACE}`", ""]
        for tipo, label in (("skill", "Skill"), ("agente", "Agenti"), ("comando", "Comandi")):
            s = sorted([i for i in sel if i["tipo"] == tipo], key=lambda x: x["meta"]["titolo"].lower())
            if not s: continue
            lines += [f"### {label} ({len(s)})", "", "| Nome | Titolo | Cosa fa |", "|---|---|---|"]
            for i in s:
                pre = "/" if tipo == "comando" else ""
                lines.append(f"| [`{pre}{i['nome']}`]({i['path'] + ('/' + i['nome'] + '.md' if tipo == 'comando' else '')}) | {i['meta']['titolo']} | {i['meta']['sintesi']} |")
            lines.append("")
    return "\n".join(lines)


def build_mappatura(items):
    orig = dict(json.loads((ROOT / "tools" / "originale-archaiflow.json").read_text()))
    by = {i["meta"].get("sostituisce"): i for i in items if i["meta"].get("sostituisce")}
    tipo_it = {"skill": "skill", "agent": "agente", "command": "comando"}
    lines = ["# Corrispondenza con il catalogo originale", "",
             "File generato da `tools/build.py`. Ogni strumento di "
             "[archaiflow-skills](https://github.com/DavidCho1999/archaiflow-skills) e il suo corrispondente italiano.", "",
             "| Originale (USA) | Tipo | Strumento italiano | Area | Note |", "|---|---|---|---|---|"]
    mancanti = []
    for nome, cat in sorted(orig.items()):
        i = by.get(nome)
        if not i:
            mancanti.append(nome); lines.append(f"| `{nome}` | {tipo_it[cat]} | — | — | non ancora adattato |"); continue
        cambio = "" if tipo_it[cat] == i["tipo"] else f"tipo cambiato in {i['tipo']}"
        lines.append(f"| `{nome}` | {tipo_it[cat]} | [`{i['nome']}`](../{i['path']}) {i['meta']['titolo']} | {i['meta']['area']} | {cambio} |")
    nuovi = sorted([i for i in items if not i["meta"].get("sostituisce")], key=lambda x: x["nome"])
    lines += ["", f"## Strumenti nuovi, senza corrispondente nell'originale ({len(nuovi)})", "",
              "| Strumento | Tipo | Area | Cosa fa |", "|---|---|---|---|"]
    lines += [f"| [`{i['nome']}`](../{i['path']}) | {i['tipo']} | {i['meta']['area']} | {i['meta']['sintesi']} |" for i in nuovi]
    lines += ["", f"Totale originali: {len(orig)}; adattati: {len(orig) - len(mancanti)}; nuovi: {len(nuovi)}.", ""]
    return "\n".join(lines), mancanti


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--sync", action="store_true", help="copia tools/registro.py nelle skill che lo usano")
    a = ap.parse_args()
    if a.sync:
        sync_registro()
    items, errors = load()
    check_registro(errors)
    for w in warn_refs(items):
        print("AVVISO", w)
    if errors:
        for e in errors:
            print("ERRORE", e)
        sys.exit(1)
    mappa, mancanti = build_mappatura(items)
    for m in mancanti:
        print("AVVISO originale senza corrispondente:", m)
    outputs = {
        ROOT / "docs" / "MAPPATURA.md": mappa,
        ROOT / ".claude-plugin" / "marketplace.json": dump(build_marketplace(items)),
        ROOT / "sito" / "dati" / "catalogo.json": json.dumps(build_site(items), ensure_ascii=False, separators=(",", ":")) + "\n",
        ROOT / "CATALOGO.md": build_catalogo_md(items),
    }
    stale = []
    for p, content in outputs.items():
        if a.check:
            if not p.exists() or p.read_text(encoding="utf-8") != content:
                stale.append(str(p.relative_to(ROOT)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
    n = lambda t: sum(1 for i in items if i["tipo"] == t)
    print(f"OK: {n('skill')} skill, {n('agente')} agenti, {n('comando')} comandi")
    if stale:
        print("File generati non aggiornati: " + ", ".join(stale) + " (esegui python3 tools/build.py)")
        sys.exit(1)


if __name__ == "__main__":
    main()
