/* Architettura Skill — sito di consultazione del catalogo.
   Nessuna dipendenza esterna. Dati: dati/catalogo.json generato da tools/build.py. */
(() => {
  "use strict";

  const TIPI = { skill: "Skill", agente: "Agente", comando: "Comando" };
  const TIPI_PLURALE = { skill: "skill", agente: "agenti", comando: "comandi" };
  const stato = { dati: null, q: "", area: "", tipo: "", tag: "" };
  const $vista = document.getElementById("vista");

  // ---------------------------------------------------------------- utilità
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const norm = (s) => String(s ?? "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  const repoUrl = () => `https://github.com/${stato.dati.repo}`;
  const fileUrl = (p) => `${repoUrl()}/blob/main/${p}`;
  const areaDi = (id) => stato.dati.aree.find((a) => a.id === id);
  const invocazione = (e) => (e.tipo === "comando" ? `/${e.nome}` : e.nome);

  function bottoneCopia(testo) {
    const b = document.getElementById("tpl-copia").content.firstElementChild.cloneNode(true);
    b.dataset.testo = testo;
    return b.outerHTML;
  }
  document.addEventListener("click", async (ev) => {
    const b = ev.target.closest(".copia");
    if (!b) return;
    try {
      await navigator.clipboard.writeText(b.dataset.testo);
      b.textContent = "Copiato";
      b.classList.add("fatto");
      setTimeout(() => { b.textContent = "Copia"; b.classList.remove("fatto"); }, 1600);
    } catch {
      b.textContent = "Seleziona e copia";
    }
  });

  function riga(cmd) {
    return `<div class="cmd"><code>${esc(cmd)}</code>${bottoneCopia(cmd)}</div>`;
  }

  // ---------------------------------------------------------- markdown minimo
  function inline(s) {
    let t = esc(s);
    const codici = [];
    t = t.replace(/`([^`]+)`/g, (_, c) => { codici.push(c); return `\u0000${codici.length - 1}\u0000`; });
    t = t.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    t = t.replace(/(^|[\s(])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
    t = t.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, txt, url) => {
      const u = url.replace(/&amp;/g, "&");
      if (!/^(https?:\/\/|#|\.{0,2}\/)/.test(u)) return txt;
      return `<a href="${esc(u)}" rel="noopener">${txt}</a>`;
    });
    t = t.replace(/\u0000(\d+)\u0000/g, (_, i) => {
      const c = codici[+i];
      const nome = c.replace(/^\//, "");
      const el = stato.dati && stato.dati.indice[nome];
      if (el) return `<a href="#/${el.tipo}/${el.nome}"><code>${c}</code></a>`;
      return `<code>${c}</code>`;
    });
    return t;
  }

  function tabella(righe) {
    const celle = (r) => r.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
    const testa = celle(righe[0]);
    const corpo = righe.slice(2).map(celle);
    return `<div class="tabella"><table><thead><tr>${testa.map((c) => `<th>${inline(c)}</th>`).join("")}</tr></thead><tbody>${corpo
      .map((r) => `<tr>${r.map((c) => `<td>${inline(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  }

  function markdown(md) {
    const linee = md.replace(/\r/g, "").split("\n");
    const out = [];
    let i = 0;
    while (i < linee.length) {
      const l = linee[i];
      if (/^```/.test(l)) {
        const buf = [];
        i++;
        while (i < linee.length && !/^```/.test(linee[i])) buf.push(linee[i++]);
        i++;
        out.push(`<pre><code>${esc(buf.join("\n"))}</code></pre>`);
        continue;
      }
      const h = l.match(/^(#{1,4})\s+(.*)$/);
      if (h) { out.push(`<h${h[1].length}>${inline(h[2])}</h${h[1].length}>`); i++; continue; }
      if (/^\s*\|/.test(l) && i + 1 < linee.length && /^\s*\|?\s*:?-{3,}/.test(linee[i + 1])) {
        const buf = [];
        while (i < linee.length && /^\s*\|/.test(linee[i])) buf.push(linee[i++]);
        out.push(tabella(buf));
        continue;
      }
      if (/^>\s?/.test(l)) {
        const buf = [];
        while (i < linee.length && /^>\s?/.test(linee[i])) buf.push(linee[i++].replace(/^>\s?/, ""));
        out.push(`<blockquote>${markdown(buf.join("\n"))}</blockquote>`);
        continue;
      }
      if (/^\s*([-*]|\d+\.)\s+/.test(l)) {
        const ordinata = /^\s*\d+\./.test(l);
        const voci = [];
        while (i < linee.length && (/^\s*([-*]|\d+\.)\s+/.test(linee[i]) || (/^\s{2,}\S/.test(linee[i]) && voci.length))) {
          const m = linee[i].match(/^(\s*)([-*]|\d+\.)\s+(.*)$/);
          if (m && m[1].length < 2) voci.push({ testo: m[3], figli: [] });
          else if (m) voci[voci.length - 1].figli.push(m[3]);
          else voci[voci.length - 1].testo += " " + linee[i].trim();
          i++;
        }
        const tag = ordinata ? "ol" : "ul";
        out.push(`<${tag}>${voci.map((v) => `<li>${inline(v.testo)}${v.figli.length ? `<ul>${v.figli.map((f) => `<li>${inline(f)}</li>`).join("")}</ul>` : ""}</li>`).join("")}</${tag}>`);
        continue;
      }
      if (!l.trim()) { i++; continue; }
      const buf = [];
      while (i < linee.length && linee[i].trim() && !/^(#{1,4}\s|```|>|\s*([-*]|\d+\.)\s+|\s*\|)/.test(linee[i])) buf.push(linee[i++]);
      if (!buf.length) { buf.push(linee[i++]); }
      out.push(`<p>${inline(buf.join(" "))}</p>`);
    }
    return out.join("\n");
  }

  // ---------------------------------------------------------------- ricerca
  function filtra() {
    const parole = norm(stato.q).split(/\s+/).filter(Boolean);
    return stato.dati.elementi.filter((e) => {
      if (stato.area && e.area !== stato.area) return false;
      if (stato.tipo && e.tipo !== stato.tipo) return false;
      if (stato.tag && !e.tag.includes(stato.tag)) return false;
      if (!parole.length) return true;
      return parole.every((p) => e._cerca.includes(p));
    }).sort((a, b) => punteggio(b, parole) - punteggio(a, parole) || a.titolo.localeCompare(b.titolo, "it"));
  }
  function punteggio(e, parole) {
    let s = 0;
    for (const p of parole) {
      if (norm(e.titolo).includes(p)) s += 5;
      if (e.nome.includes(p)) s += 4;
      if (norm(e.sintesi).includes(p)) s += 2;
      if (norm(e.tag.join(" ")).includes(p)) s += 2;
    }
    return s;
  }

  function scheda(e) {
    const area = areaDi(e.area);
    return `<a class="scheda" href="#/${e.tipo}/${e.nome}">
      <div class="meta-riga"><span class="badge ${e.tipo}">${TIPI[e.tipo]}</span><span class="area-nome">${esc(area ? area.titolo : "")}</span></div>
      <h3>${esc(e.titolo)}</h3>
      <p>${esc(e.sintesi)}</p>
      <span class="nome">${esc(invocazione(e))}</span>
    </a>`;
  }

  function aggiornaURLFiltri() {
    const p = new URLSearchParams();
    if (stato.q) p.set("q", stato.q);
    if (stato.tipo) p.set("tipo", stato.tipo);
    if (stato.tag) p.set("tag", stato.tag);
    const base = stato.area ? `#/area/${stato.area}` : "#/";
    const nuovo = base + (p.toString() ? `?${p}` : "");
    if (location.hash !== nuovo) history.replaceState(null, "", nuovo);
  }

  function disegnaRisultati() {
    const r = filtra();
    const info = document.getElementById("info-risultati");
    const griglia = document.getElementById("griglia");
    if (!info || !griglia) return;
    const n = { skill: 0, agente: 0, comando: 0 };
    r.forEach((e) => n[e.tipo]++);
    const filtri = stato.q || stato.tipo || stato.tag || stato.area;
    info.innerHTML = `<span>${r.length} risultati — ${n.skill} skill, ${n.agente} agenti, ${n.comando} comandi</span>${filtri ? '<button class="pulisci" type="button" id="pulisci">Azzera filtri</button>' : ""}`;
    griglia.innerHTML = r.length ? r.map(scheda).join("") : `<div class="vuoto">Nessuno strumento corrisponde. Prova parole diverse (es. "esodo", "CILA", "cappotto", "SAL") o azzera i filtri.</div>`;
    const pul = document.getElementById("pulisci");
    if (pul) pul.onclick = () => {
      Object.assign(stato, { q: "", tipo: "", tag: "", area: "" });
      history.replaceState(null, "", "#/");
      ultimoPercorso = "#/";
      vistaCatalogo("", "");
    };
    aggiornaURLFiltri();
  }

  // ---------------------------------------------------------------- viste
  function vistaCatalogo(areaId, query) {
    const d = stato.dati;
    const p = new URLSearchParams(query || "");
    stato.area = areaId || "";
    stato.q = p.get("q") || stato.q || "";
    stato.tipo = p.get("tipo") || "";
    stato.tag = p.get("tag") || "";
    const area = areaDi(stato.area);
    const tot = { skill: 0, agente: 0, comando: 0 };
    d.elementi.forEach((e) => tot[e.tipo]++);
    const tags = [...new Set(d.elementi.filter((e) => !stato.area || e.area === stato.area).flatMap((e) => e.tag))].sort((a, b) => a.localeCompare(b, "it"));
    if (stato.tag && !tags.includes(stato.tag)) stato.tag = "";
    const eroe = area
      ? `<div class="eroe"><div class="briciole"><a href="#/">Catalogo</a> › ${esc(area.titolo)}</div><h1>${esc(area.titolo)}</h1><p>${esc(area.descrizione)}</p>
         <div>${riga(`/plugin install ${area.plugin}@${d.marketplace}`)}</div></div>`
      : `<div class="eroe"><h1>Claude per architetti in Italia</h1>
         <p>Skill, agenti e comandi per la professione: dalle NTA del piano comunale allo stato legittimo, dal Codice di prevenzione incendi alla Legge 10, dal computo metrico al certificato di ultimazione lavori. Cerca, leggi, installa.</p>
         <div class="conteggi"><span class="conteggio"><b>${tot.skill}</b> skill</span><span class="conteggio"><b>${tot.agente}</b> agenti</span><span class="conteggio"><b>${tot.comando}</b> comandi</span><span class="conteggio"><b>${d.aree.length}</b> aree</span></div></div>`;
    const aree = area ? "" : `<h2 class="sr-titolo" style="font-size:18px;margin:6px 0 0">Aree</h2><div class="aree">${d.aree.map((a) => {
      const n = d.elementi.filter((e) => e.area === a.id).length;
      return `<a class="area-scheda" href="#/area/${a.id}"><h3>${esc(a.titolo)}</h3><p>${esc(a.descrizione)}</p><div class="num">${n} strumenti →</div></a>`;
    }).join("")}</div><h2 style="font-size:18px;margin:26px 0 10px">Tutti gli strumenti</h2>`;
    $vista.innerHTML = `${eroe}${aree}
      <section class="filtri" aria-label="Ricerca e filtri">
        <div class="cerca"><input id="q" type="search" placeholder="Cerca: esodo, CILA, stato legittimo, cappotto, SAL, compenso…" aria-label="Cerca nel catalogo" value="${esc(stato.q)}" autocomplete="off"></div>
        <div class="riga-filtri" role="group" aria-label="Tipo"><span class="etichetta">Tipo</span>
          ${["", "skill", "agente", "comando"].map((t) => `<button type="button" class="chip" data-tipo="${t}" aria-pressed="${stato.tipo === t}">${t ? TIPI[t] : "Tutti"}</button>`).join("")}
          <span class="etichetta" style="margin-left:12px">Tema</span>
          <select class="chip" id="tag" aria-label="Filtra per tema"><option value="">Tutti i temi</option>${tags.map((t) => `<option ${t === stato.tag ? "selected" : ""}>${esc(t)}</option>`).join("")}</select>
        </div>
        ${area ? "" : `<div class="riga-filtri" role="group" aria-label="Area"><span class="etichetta">Area</span>${d.aree.map((a) => `<a class="chip" href="#/area/${a.id}">${esc(a.titolo)}</a>`).join("")}</div>`}
      </section>
      <div class="risultati-info" id="info-risultati"></div>
      <div class="griglia" id="griglia"></div>`;
    const q = document.getElementById("q");
    let timer;
    q.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(() => { stato.q = q.value; disegnaRisultati(); }, 120); });
    $vista.querySelectorAll("[data-tipo]").forEach((b) => b.addEventListener("click", () => {
      stato.tipo = b.dataset.tipo;
      $vista.querySelectorAll("[data-tipo]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
      disegnaRisultati();
    }));
    document.getElementById("tag").addEventListener("change", (ev) => { stato.tag = ev.target.value; disegnaRisultati(); });
    disegnaRisultati();
    document.title = area ? `${area.titolo} — Architettura Skill` : "Architettura Skill — strumenti di Claude per architetti in Italia";
  }

  function vistaDettaglio(tipo, nome) {
    const d = stato.dati;
    const e = d.elementi.find((x) => x.tipo === tipo && x.nome === nome);
    if (!e) return vistaNonTrovato();
    const area = areaDi(e.area);
    const percorsoFile = e.tipo === "comando" ? `${e.percorso}/${e.nome}.md` : e.tipo === "skill" ? `${e.percorso}/SKILL.md` : e.percorso;
    const correlati = d.elementi.filter((x) => x.area === e.area && x !== e && x.tag.some((t) => e.tag.includes(t))).slice(0, 6);
    const uso = e.tipo === "comando"
      ? `<p class="piccolo">Digita in Claude Code o nel Cowork:</p>${riga(`/${e.nome} ${e.argomenti || ""}`.trim())}`
      : e.tipo === "agente"
        ? `<p class="piccolo">Chiedi a Claude di usare l'agente, ad esempio:</p>${riga(`Usa l'agente ${e.nome} per rivedere questo progetto`)}`
        : `<p class="piccolo">Si attiva da sola quando la richiesta corrisponde alla descrizione, oppure chiedila per nome:</p>${riga(`Usa la skill ${e.nome}`)}`;
    $vista.innerHTML = `<div class="dettaglio">
      <article>
        <div class="briciole"><a href="#/">Catalogo</a> › <a href="#/area/${e.area}">${esc(area.titolo)}</a> › ${esc(e.titolo)}</div>
        <div class="meta-riga"><span class="badge ${e.tipo}">${TIPI[e.tipo]}</span>${e.tag.map((t) => `<a class="area-nome" href="#/area/${e.area}?tag=${encodeURIComponent(t)}">#${esc(t)}</a>`).join(" ")}</div>
        <h1>${esc(e.titolo)}</h1>
        <p class="sintesi">${esc(e.sintesi)}</p>
        <div class="descrizione"><b>Quando si usa</b>${esc(e.descrizione)}</div>
        <div class="md">${markdown(e.testo)}</div>
      </article>
      <aside class="lato" aria-label="Installazione e file">
        <div class="riquadro"><h2>Installa</h2>
          <p class="piccolo">Solo questo strumento:</p>${riga(`/plugin install ${e.nome}@${d.marketplace}`)}
          <p class="piccolo">Tutta l'area «${esc(area.titolo)}»:</p>${riga(`/plugin install ${area.plugin}@${d.marketplace}`)}
          <p class="piccolo">Prima volta? Aggiungi il marketplace:</p>${riga(`/plugin marketplace add ${d.repo}`)}
        </div>
        <div class="riquadro"><h2>Uso</h2>${uso}</div>
        <div class="riquadro"><h2>File</h2>
          <ul class="lista-file"><li><a href="${fileUrl(percorsoFile)}" rel="noopener">${esc(percorsoFile.split("/").pop())}</a></li>${e.file.map((f) => `<li><a href="${fileUrl(`${e.percorso}/${f}`)}" rel="noopener">${esc(f)}</a></li>`).join("")}</ul>
          ${e.strumenti ? `<p class="piccolo" style="margin-top:10px">Strumenti dell'agente: ${esc(e.strumenti)}</p>` : ""}
          ${e.sostituisce ? `<p class="piccolo" style="margin-top:10px">Corrisponde a <code>${esc(e.sostituisce)}</code> nel catalogo americano originale.</p>` : `<p class="piccolo" style="margin-top:10px">Strumento nuovo, specifico del contesto italiano.</p>`}
        </div>
        ${correlati.length ? `<div class="riquadro"><h2>Correlati</h2><ul class="lista-file" style="font-family:inherit">${correlati.map((c) => `<li><a href="#/${c.tipo}/${c.nome}">${esc(c.titolo)}</a></li>`).join("")}</ul></div>` : ""}
      </aside>
    </div>`;
    document.title = `${e.titolo} — Architettura Skill`;
    window.scrollTo(0, 0);
  }

  function vistaInstallazione() {
    const d = stato.dati;
    const n = (id) => d.elementi.filter((e) => e.area === id).length;
    $vista.innerHTML = `<div class="pagina md">
      <h1 style="display:block">Installazione</h1>
      <p>Il catalogo è un <em>marketplace</em> di plugin per Claude. Puoi installare un'area intera, un singolo strumento o tutto il catalogo.</p>
      <h2>Nell'app Claude (Chat, Cowork, scheda Code)</h2>
      <ol class="passi"><li>Apri <strong>Personalizza › Plugin › Aggiungi marketplace</strong> e incolla:${riga(d.repo)}</li>
      <li>Scegli un bundle di area o un singolo strumento e installalo. Comparirà anche in Claude Code alla sessione successiva.</li>
      <li>Per usare le skill in Chat attiva l'esecuzione del codice in <strong>Impostazioni › Funzionalità</strong>.</li></ol>
      <h2>In Claude Code (terminale)</h2>
      ${riga(`/plugin marketplace add ${d.repo}`)}
      ${riga(`/plugin install normativa-urbanistica@${d.marketplace}`)}
      <h2>Bundle disponibili</h2>
      <table class="tabella-semplice"><thead><tr><th>Plugin</th><th>Area</th><th>Strumenti</th></tr></thead><tbody>
      ${d.aree.map((a) => `<tr><td><code>${a.plugin}</code></td><td><a href="#/area/${a.id}">${esc(a.titolo)}</a></td><td>${n(a.id)}</td></tr>`).join("")}
      <tr><td><code>architettura-completo</code></td><td>Tutto il catalogo</td><td>${d.elementi.length}</td></tr></tbody></table>
      <blockquote><p>Il bundle completo aggiunge a ogni sessione le descrizioni di tutti gli strumenti (decine di migliaia di token). Conviene installare solo le aree che usi.</p></blockquote>
      <h2>Cosa funziona dove</h2>
      <table class="tabella-semplice"><thead><tr><th></th><th>Chat</th><th>Cowork</th><th>Claude Code</th></tr></thead><tbody>
      <tr><td>Skill</td><td>Sì</td><td>Sì</td><td>Sì</td></tr><tr><td>Comandi</td><td>Come skill</td><td>Sì</td><td>Sì</td></tr><tr><td>Agenti</td><td>No</td><td>Sì</td><td>Sì</td></tr></tbody></table>
      <h2>Script</h2>
      <p>Alcune skill includono script Python (solo libreria standard, salvo il confronto e i segnalibri dei PDF che richiedono <code>PyMuPDF</code>): registri in <code>docs/</code>, parametri sismici NTC 2018, posizione del sole, compenso DM 17/06/2016, confronto tra revisioni di tavole.</p>
    </div>`;
    document.title = "Installazione — Architettura Skill";
  }

  function vistaGuida() {
    $vista.innerHTML = `<div class="pagina md">
      <h1 style="display:block">Come funziona</h1>
      <h2>Tre tipi di strumenti</h2>
      <ul><li><strong>Skill</strong>: procedure di lavoro complete (es. <code>stato-legittimo</code>, <code>progetto-esodo</code>, <code>computo-metrico-builder</code>). Claude le attiva quando la richiesta corrisponde.</li>
      <li><strong>Agenti</strong>: consulenti virtuali con un punto di vista (es. <code>istruttore-tecnico-comunale</code>, <code>funzionario-soprintendenza</code>, <code>impresa-senior</code>) che leggono il progetto come lo leggerebbe quella figura.</li>
      <li><strong>Comandi</strong>: azioni rapide da digitare con la barra (es. <code>/verifica-esodo</code>, <code>/spiega-nta</code>, <code>/stato-avanzamento-lavori</code>).</li></ul>
      <h2>Il principio: la norma la porti tu</h2>
      <p>Gli strumenti di verifica non contengono soglie normative da applicare a memoria. Le norme italiane cambiano spesso e convivono su tre livelli (Stato, Regione, Comune): un valore ricordato male, o superato, sembra corretto finché qualcuno non lo controlla. Per questo ogni limite arriva da un testo che fornisci (incollato, da file o da fonte ufficiale con la tua autorizzazione) ed è citato accanto al risultato. Le voci senza limite restano «non verificate», e lo dicono.</p>
      <p>Il file <code>docs/profilo-normativo.md</code>, creato con la skill <code>profilo-normativo</code>, registra una volta per progetto le fonti e i limiti, con articolo e data: le altre skill lo rileggono e non ti chiedono due volte lo stesso numero.</p>
      <h2>Registri di progetto</h2>
      <p>Molte skill tengono un registro nella cartella <code>docs/</code> del progetto (titoli abilitativi, varianti, chiarimenti, campionature, compensi, decisioni). I registri non cancellano: aggiungono righe datate.</p>
      <h2>Responsabilità</h2>
      <p>Sono strumenti di supporto per professionisti abilitati. Non firmano, non asseverano, non sostituiscono il progettista, il direttore dei lavori, il professionista antincendio, il coordinatore per la sicurezza né l'istruttoria degli enti.</p>
    </div>`;
    document.title = "Come funziona — Architettura Skill";
  }

  function vistaProgetto() {
    const d = stato.dati;
    const nuovi = d.elementi.filter((e) => !e.sostituisce);
    $vista.innerHTML = `<div class="pagina md">
      <h1 style="display:block">Il progetto</h1>
      <p>Architettura Skill è l'adattamento al contesto professionale italiano del catalogo americano <a href="https://github.com/DavidCho1999/archaiflow-skills" rel="noopener">archaiflow-skills</a> (licenza MIT). Non è una traduzione: gli strumenti legati al sistema statunitense (IBC, ADA, zoning di New York, modulo federale SF330, contratti AIA, MasterFormat) sono stati sostituiti con i loro equivalenti italiani, e sono stati aggiunti strumenti che in Italia servono e là non esistono.</p>
      <h2>Strumenti nuovi per l'Italia (${nuovi.length})</h2>
      <ul>${nuovi.map((e) => `<li><a href="#/${e.tipo}/${e.nome}">${esc(e.titolo)}</a> — ${esc(e.sintesi)}</li>`).join("")}</ul>
      <h2>Contribuire</h2>
      <p>Il codice sorgente, la tabella di corrispondenza con l'originale e il documento con le osservazioni critiche sono nel <a href="${repoUrl()}" rel="noopener">repository</a>. Segnalazioni e proposte sono benvenute tramite issue e pull request.</p>
    </div>`;
    document.title = "Il progetto — Architettura Skill";
  }

  function vistaNonTrovato() {
    $vista.innerHTML = `<div class="vuoto"><p>Pagina non trovata.</p><p><a href="#/">Torna al catalogo</a></p></div>`;
  }

  // ---------------------------------------------------------------- router
  function router() {
    if (!stato.dati) return;
    const [percorso, query] = (location.hash.replace(/^#/, "") || "/").split("?");
    const parti = percorso.split("/").filter(Boolean);
    document.querySelectorAll(".menu a").forEach((a) => a.removeAttribute("aria-current"));
    const evidenzia = (h) => { const a = document.querySelector(`.menu a[href="${h}"]`); if (a) a.setAttribute("aria-current", "page"); };
    if (!parti.length) { evidenzia("#/"); return vistaCatalogo("", query); }
    if (parti[0] === "area" && parti[1]) { evidenzia("#/"); return areaDi(parti[1]) ? vistaCatalogo(parti[1], query) : vistaNonTrovato(); }
    if (TIPI[parti[0]] && parti[1]) return vistaDettaglio(parti[0], parti[1]);
    if (parti[0] === "installazione") { evidenzia("#/installazione"); return vistaInstallazione(); }
    if (parti[0] === "guida") { evidenzia("#/guida"); return vistaGuida(); }
    if (parti[0] === "progetto") { evidenzia("#/progetto"); return vistaProgetto(); }
    vistaNonTrovato();
  }

  let ultimoPercorso = "";
  window.addEventListener("hashchange", () => {
    const p = location.hash.split("?")[0];
    if (p === ultimoPercorso && document.getElementById("griglia")) return; // solo filtri cambiati
    ultimoPercorso = p;
    router();
    document.getElementById("contenuto").focus({ preventScroll: true });
  });

  fetch("dati/catalogo.json")
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((d) => {
      d.indice = {};
      d.elementi.forEach((e) => {
        d.indice[e.nome] = e;
        e._cerca = norm([e.nome, e.titolo, e.sintesi, e.descrizione, e.tag.join(" "), e.sostituisce].join(" "));
      });
      stato.dati = d;
      document.getElementById("link-github").href = repoUrl();
      document.getElementById("versione").textContent = `Versione ${d.versione}`;
      ultimoPercorso = location.hash.split("?")[0];
      router();
    })
    .catch(() => { $vista.innerHTML = `<div class="vuoto">Impossibile caricare il catalogo. Se apri il file in locale, avvia un server: <code>python3 -m http.server -d sito</code>.</div>`; });
})();
