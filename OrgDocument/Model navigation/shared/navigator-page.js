/* Process Navigator — page.
 *
 * Starts the page from the scene data (references/scene-data-format.md) and a loaded figure set
 * (figure-core.js `load`): applies the set's colour tokens, fills the process picker, and shows the chosen
 * scene's path and stage, laid out by navigator-stage.js, and plays it frame by frame as navigator-play.js
 * decides. `sceneIndex`, `pathTo`, `stageMarkup` and `frameMarkup` are pure and tested with Node; `start`,
 * `renderScene` and `play` need a DOM.
 */
(function (root) {
  "use strict";

  /* {scene id: scene} for the document. */
  function sceneIndex(data) {
    const out = {};
    for (const s of data.scenes) out[s.id] = s;
    return out;
  }

  /* Every scene reached from the processes' top scenes by stepping into decomposed participants, in order. */
  function reachable(data) {
    const scenes = sceneIndex(data), seen = [];
    const visit = id => {
      if (!scenes[id] || seen.includes(id)) return;
      seen.push(id);
      for (const p of scenes[id].participants) if (p.sub_scene) visit(p.sub_scene);
    };
    for (const p of data.processes) visit(p.scene);
    return seen;
  }

  /* The scenes from the process's top scene down to `id`, following each scene's parent. */
  function pathTo(scenes, id) {
    const path = [];
    for (let cur = scenes[id]; cur; cur = cur.parent ? scenes[cur.parent.scene] : null) path.unshift(cur);
    return path;
  }

  /* {model folder (repository-relative): scene id}, from each scene's collaboration.md path. */
  function sceneByFolder(data) {
    const out = {};
    for (const s of data.scenes) out[s.path.replace(/\/collaboration\.md$/, "")] = s.id;
    return out;
  }

  /* HTML for a tab other than the scene: the model's flow, its domain model, or its sub-processes. */
  function docsMarkup(scene, tab, scenes, ctx, Docs) {
    const links = [["scene", "Scene"], ["flow", "Flow"], ["domain", "Domain model"], ["subs", "Sub-processes"]]
      .filter(([t]) => t !== tab).map(([t, w]) => `<a href="#" data-scene="${esc(scene.id)}" data-tab="${t}">${w}</a>`).join(" · ");
    const see = `<span>See also: ${links}</span>`;
    if (tab === "subs") {
      const subs = scene.participants.filter(p => p.sub_scene && scenes[p.sub_scene]);
      const up = scene.parent && scenes[scene.parent.scene]
        ? `<p>Part of <a href="#" data-scene="${esc(scene.parent.scene)}" data-tab="scene">${esc(scenes[scene.parent.scene].name)}</a>, ` +
          `where it is ${esc((scenes[scene.parent.scene].participants.find(p => p.id === scene.parent.participant) || {}).label || scene.parent.participant)}.</p>` : "";
      const list = subs.length
        ? `<ul class="subs">${subs.map(p => { const s = scenes[p.sub_scene];
            return `<li><a href="#" data-scene="${esc(s.id)}" data-tab="scene">▶ ${esc(p.label)}</a><small>${esc(s.name)}` +
              (s.stub ? "" : ` · ${s.participants.length} participants · ${s.steps.length} steps`) + `</small></li>`; }).join("")}</ul>`
        : `<p>No sub-processes: no participant of this model has a model of its own.</p>`;
      return `<div class="meta">${see}</div><h2>Sub-processes of ${esc(scene.name)}</h2>${up}${list}`;
    }
    const d = scene.documents && scene.documents[tab === "flow" ? "flow" : "domain_model"];
    if (!d) return `<div class="meta">${see}</div><p>This model has no ${tab === "flow" ? "process.md" : "domain-model.md"}.</p>`;
    const href = (ctx.repoBase ? `${ctx.repoBase}/` : "") + d.path;
    return `<div class="meta"><span>Source: <a href="${esc(href)}" target="_blank" rel="noopener">${esc(d.path)}</a></span>${see}</div>` +
      Docs.render(d.text, d.path, ctx);
  }

  function start(data, figures, doc, config) {
    const $ = id => doc.getElementById(id);
    const scenes = sceneIndex(data);
    const lv = config && config.level;  // a level page (startLevel): the other levels are pages of their own
    if (lv) for (const s of lv.stubs) if (!scenes[s.id]) scenes[s.id] = s;
    const ctx = { repoBase: (config && config.repo_base) || "", sceneByFolder: lv ? lv.sceneByFolder : sceneByFolder(data) };
    const mapPage = config && config.map;
    const shared = new Set((data.organization && data.organization.classes) || []);
    const state = { scene: null, tab: "scene", player: null, saved: {} };  // saved: where each scene above was left, by scene id
    $("figure-tokens").textContent = figures.tokenCss();

    const picker = $("process");
    for (const p of data.processes) {
      const opt = doc.createElement("option");
      opt.value = p.scene;
      opt.textContent = `${p.id} · ${p.name}`;
      picker.appendChild(opt);
    }
    picker.onchange = () => { state.saved = {}; show(picker.value); };
    if (lv) picker.closest("label").style.display = "none";
    $("up").onclick = () => {
      const s = scenes[state.scene];
      if (lv) return goUp();
      if (s && s.parent) show(s.parent.scene);
    };
    /* Up on a level page: back in the browser's history when this page was opened by stepping inside from the parent
     * (the parent page kept its step in its address), else the parent's page. */
    function goUp() {
      if (lv.parent === null) return;
      if (lv.from && lv.from.split("@")[0] === lv.parent && root.history.length > 1) root.history.back();
      else root.location.href = lv.pageFor(lv.parent);
    }
    /* Leave a level page for another level, keeping this page's step and choices in its address so that the browser's
     * back button returns to them. */
    function leave(folder, tab) {
      const st = state.player ? state.player.state : { i: 0, choices: {} };
      root.history.replaceState(null, "", `#at=${st.i}&c=${encodeURIComponent(JSON.stringify(st.choices || {}))}` +
                                          (lv.from ? `&from=${encodeURIComponent(lv.from)}` : ""));
      const into = scenes[folder] && scenes[folder].parent && scenes[folder].parent.scene === state.scene;
      root.location.href = lv.pageFor(folder) + (into ? `#from=${encodeURIComponent(`${lv.here}@${st.i}`)}` : "") +
                           (tab && tab !== "scene" ? `${into ? "&" : "#"}tab=${tab}` : "");
    }
    $("theme").onclick = () => {
      const html = doc.documentElement;
      const dark = html.dataset.theme ? html.dataset.theme === "dark"
        : root.matchMedia && root.matchMedia("(prefers-color-scheme: dark)").matches;
      html.dataset.theme = dark ? "light" : "dark";
    };
    doc.querySelectorAll("#tabs button").forEach(b => { b.onclick = () => showTab(b.dataset.tab); });
    $("docs").addEventListener("click", e => {
      const a = e.target.closest && e.target.closest("a[data-scene]");
      if (!a) return;
      e.preventDefault();
      if (a.dataset.scene === state.scene) showTab(a.dataset.tab);
      else { if (a.dataset.tab === "scene" && scenes[a.dataset.scene] && scenes[a.dataset.scene].parent &&
                 scenes[a.dataset.scene].parent.scene === state.scene) enter(a.dataset.scene, "scene");
             else show(a.dataset.scene, a.dataset.tab); }
    });

    /* Show one tab of the current scene: the playing scene, or one of its model's documents. */
    function showTab(tab) {
      state.tab = tab;
      doc.querySelectorAll("#tabs button").forEach(b => b.setAttribute("aria-selected", b.dataset.tab === tab ? "true" : "false"));
      const onScene = tab === "scene";
      $("scenepane").hidden = !onScene;
      $("docs").hidden = onScene;
      if (!onScene) {
        if (state.player) state.player.pause();
        $("docs").innerHTML = docsMarkup(scenes[state.scene], tab, scenes, ctx, root.NavigatorDocs);
      }
    }

    $("footer").textContent = lv ? `figures: ${figures.name}`
      : `${data.processes.length} processes · ${data.scenes.length} scenes · figures: ${figures.name} · built ${data.generated_at}`;

    /* Step into a sub-scene, remembering the step and choices of the scene being left. */
    function enter(child, tab) {
      if (lv && (!scenes[child] || scenes[child].stub)) return leave(child, tab);
      if (state.player) state.saved[state.scene] = { i: state.player.state.i, choices: Object.assign({}, state.player.state.choices) };
      show(child, tab);
    }

    function show(id, tab) {
      const scene = scenes[id];
      if (lv && scene && scene.stub) return leave(id, tab);
      if (!scene) return;
      state.scene = id;
      // scenes below this one are left behind; this one resumes where it was left
      for (const k of Object.keys(state.saved)) if (k !== id && k.startsWith(id + "/")) delete state.saved[k];
      picker.value = pathTo(scenes, id)[0].id;
      $("up").disabled = lv ? lv.parent === null : !scene.parent;
      const crumbs = $("crumbs");
      crumbs.textContent = "";
      (lv ? lv.trail : pathTo(scenes, id)).forEach((s, i, all) => {
        if (i) {
          const sep = doc.createElement("span");
          sep.className = "sep";
          sep.textContent = "›";
          crumbs.appendChild(sep);
        }
        if (i < all.length - 1) {
          const b = doc.createElement("button");
          b.type = "button";
          b.textContent = s.name;
          b.onclick = lv ? () => { root.location.href = s.href; } : () => show(s.id);
          crumbs.appendChild(b);
        } else {
          crumbs.appendChild(doc.createTextNode(s.name));
        }
      });
      if (state.player) state.player.pause();
      state.player = root.NavigatorPage.renderScene(scene, figures, doc, enter, shared).player;
      if (lv && lv.initial) { state.player.restore(lv.initial); lv.initial = null; }  // where this page was left
      if (state.saved[id]) {
        state.player.restore(state.saved[id]);
        delete state.saved[id];
      }
      showTab(tab || "scene");
      // the address names the scene, and the map link shows the same model there
      if (!lv && root.history && root.history.replaceState) root.history.replaceState(null, "", `#scene=${id}`);
      const link = $("maplink");
      link.hidden = !mapPage;
      if (mapPage) link.href = lv ? mapPage : `${mapPage}#model=${id}`;
    }

    const inAddress = () => {
      const m = /(?:^#|&)scene=([^&]+)/.exec((root.location && root.location.hash) || "");
      return m && scenes[decodeURIComponent(m[1])] ? decodeURIComponent(m[1]) : null;
    };
    if (lv) {
      if (scenes[lv.here] && !scenes[lv.here].stub) show(lv.here, lv.tab);
      else chooser();
      return { show, enter, state };
    }
    if (root.addEventListener) root.addEventListener("hashchange", () => { const id = inAddress(); if (id && id !== state.scene) show(id); });
    show(inAddress() || (data.processes.length ? data.processes[0].scene : null));
    return { show, enter, state };

    /* The organization level has no flow: it offers the processes, each opening its own navigator. */
    function chooser() {
      $("up").disabled = true;
      $("crumbs").textContent = lv.trail.length ? lv.trail[0].name : "";
      doc.querySelectorAll("#tabs button").forEach(b => { b.hidden = b.dataset.tab !== "scene"; });
      $("scenepane").innerHTML = `<div class="start"><div class="say">Where do you want to start?</div>` +
        `<div class="who">The organization's processes. Each opens its own navigator.</div><div class="cards">` +
        lv.processes.map(p => `<a class="card" href="${esc(lv.pageFor(p.id))}"><b>${esc(p.name)}</b><small>Process ${esc(p.id)}</small></a>`).join("") +
        `</div></div>`;
      const link = $("maplink");
      link.hidden = !mapPage;
      if (mapPage) link.href = mapPage;
    }
  }

  /* Start a level page (Model navigation): its scene comes from its level-data.js, the other levels' names from the
   * shared model index (ModelNavigation), and where it was left from its address (#at, #c, #from, #tab). */
  function startLevel(MN, figures, doc, base) {
    const here = MN.here(), level = MN.levels[here].scene, F = MN.byFolder(MN.index), me = F[here];
    const hash = {};
    String((root.location && root.location.hash) || "").replace(/^#/, "").split("&").filter(Boolean)
      .forEach(p => { const i = p.indexOf("="); hash[p.slice(0, i)] = decodeURIComponent(p.slice(i + 1)); });
    const scene = level.scene;
    const prefix = scene ? scene.path.slice(0, scene.path.length - `${here}/collaboration.md`.length) : "";
    const sceneByFolderAll = {};
    for (const m of MN.index.models) if (m.folder) sceneByFolderAll[prefix + m.folder] = m.folder;
    const data = { format: "process-navigator-scenes", format_version: "1.3", generated_at: "", sources: [],
                   processes: scene ? [{ id: here, name: me.name, scene: here }] : [], scenes: scene ? [scene] : [],
                   organization: { domain_model: null, classes: level.shared }, verbs: { input: [], deliverable: [] }, warnings: level.warnings };
    const pageFor = f => MN.href(here, f, "process-navigator.html");
    const config = {
      repo_base: (base && base.repo_base) || "", map: "org-model-map.html",
      level: {
        here, parent: me.parent, from: hash.from || null, tab: hash.tab || null, pageFor, sceneByFolder: sceneByFolderAll,
        initial: hash.at !== undefined ? { i: Number(hash.at) || 0, choices: hash.c ? JSON.parse(hash.c) : {} } : null,
        trail: MN.trail(MN.index, here).map(m => ({ id: m.folder, name: m.name, href: pageFor(m.folder) })),
        stubs: MN.index.models.filter(m => m.folder !== here && m.folder).map(m => ({
          id: m.folder, name: m.name, stub: true, participants: [], steps: [],
          parent: m.parent ? { scene: m.parent, participant: null } : null })),
        processes: (level.processes || []).map(p => ({ id: p.id, name: (F[p.id] || p).name })),
      },
    };
    doc.title = `Process Navigator · ${me.name}`;
    return start(data, figures, doc, config);
  }

  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const FIGURE_WORDS = { person: "person", team: "the parent process", boundary: "boundary", control: "control", entity: "entity" };

  /* SVG markup for a scene's stage, and its layout: rooms, lifelines, floor, figures with their names. */
  function stageMarkup(scene, figures, Stage, shared) {
    const L = Stage.layout(scene);
    const lane = {};
    for (const l of L.lanes) lane[l.id] = l;
    let svg = "";
    for (const r of L.rooms) {
      const signW = Math.min(r.width - 16, r.label.length * 8.6 + 36);
      svg += `<g class="room"><rect x="${r.x}" y="40" width="${r.width}" height="${L.floor - 40}" rx="14" fill="var(--wall)" ` +
        `stroke="var(--wall-edge)" stroke-width="3"/>` +
        `<rect x="${r.x + r.width / 2 - signW / 2}" y="26" width="${signW}" height="30" rx="10" fill="var(--dark)"/>` +
        `<text x="${r.x + r.width / 2}" y="46" text-anchor="middle" fill="var(--paper)" font-size="15" font-weight="800">${esc(r.label)}</text></g>`;
    }
    for (const l of L.lanes) {
      svg += `<line class="lifeline" x1="${l.x}" y1="64" x2="${l.x}" y2="${L.floor - 4}" stroke="var(--line)" stroke-width="2" stroke-dasharray="4 6"/>`;
    }
    svg = `<defs>${["in", "out", "call"].map(k => `<marker id="ah-${k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" ` +
      `markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="var(--${k === "in" ? "input" : k === "out" ? "deliv" : "ink"})"/></marker>`).join("")}</defs>` + svg;
    svg += `<rect class="floor" x="0" y="${L.floor}" width="${L.width}" height="14" fill="var(--floor)"/><g id="spots"></g>`;
    const chars = Math.max(6, Math.floor(L.lane / (L.fontSize * 0.56)));
    for (const p of scene.participants) {
      const l = lane[p.id];
      const common = p.figure === "entity" && shared && shared.has(p.class);
      const words = `${p.label}, ${FIGURE_WORDS[p.figure]}` + (common ? ", shared by the whole organization" : "") +
        (p.sub_scene ? ", has its own scene" : "");
      svg += `<g class="fig" id="fig-${esc(p.id)}" data-id="${esc(p.id)}" tabindex="0" role="img" aria-label="${esc(words)}">` +
        `<title>${esc(words)}</title>` +
        `<g transform="translate(${l.x} ${L.floor}) scale(${L.scale})">` +
        `<rect class="ring" x="-52" y="-134" width="104" height="140" rx="14" fill="none" stroke="var(--accent)" stroke-width="4"/>` +
        figures.figure(p.figure, p.figure === "entity" ? figures.iconFor(p.label) : undefined) +
        (common ? `<g class="shared"><rect x="-24" y="-17" width="48" height="15" rx="7.5" fill="var(--accent)"/>` +
          `<text x="0" y="-6" text-anchor="middle" font-size="10" font-weight="800" fill="#fff">shared</text></g>` : "") +
        `<g class="newdoc" transform="translate(-16 -100)" visibility="hidden">${figures.newBadge()}</g></g>`;
      Stage.wrap(p.label, chars).forEach((line, k) => {
        svg += `<text class="name" x="${l.x}" y="${Stage.labelY(L, l) + k * L.lineHeight}" text-anchor="middle" ` +
          `font-size="${L.fontSize}" font-weight="700" fill="var(--ink)">${esc(line)}</text>`;
      });
      svg += `</g>`;
      if (p.sub_scene) {
        svg += `<g class="inside" data-sub="${esc(p.sub_scene)}" tabindex="0" role="button" aria-label="Step inside ${esc(p.label)}" ` +
          `transform="translate(${l.x} ${L.floor - 136 * L.scale - 16}) scale(${Math.max(L.scale, 0.8)})">` +
          `<title>Step inside ${esc(p.label)}</title>${figures.stepInsideSign()}</g>`;
      }
    }
    if (!scene.participants.length) {
      svg += `<text x="${L.width / 2}" y="${L.floor / 2}" text-anchor="middle" font-size="20" fill="var(--muted)">This model has no flow yet</text>`;
    }
    svg += `<g id="msg"></g>`;
    return { svg, layout: L };
  }

  /* SVG markup for what moves at a frame: the spotlights under the two participants, and the arrow with its item. */
  function frameMarkup(v, layout, figures, scene) {
    if (v.kind === "none" || v.kind === "choice") return { spots: "", msg: "", arc: null };
    const lane = {};
    for (const l of layout.lanes) lane[l.id] = l;
    const byId = {};
    for (const p of scene.participants) byId[p.id] = p;
    const spots = [...new Set([v.from, v.to])].map(id =>
      `<ellipse cx="${lane[id].x}" cy="${layout.floor + 2}" rx="${Math.min(46, lane[id].width / 2)}" ry="12" fill="var(--spot)"/>`).join("");
    const colour = v.kind === "in" ? "var(--input)" : v.kind === "out" ? "var(--deliv)" : "var(--ink)";
    const marker = v.kind === "in" || v.kind === "out" ? v.kind : "call";
    const y = layout.floor - 140 * layout.scale;
    const [a, b] = v.travel.map(id => lane[id].x);
    let d, px, py, arc = null;
    if (a === b) {  // a message to itself: a small loop above the figure
      d = `M${a - 14} ${y} C${a - 40} ${y - 70} ${a + 40} ${y - 70} ${a + 14} ${y}`;
      px = a; py = y - 54;
    } else {
      const dir = b > a ? 1 : -1;
      const x1 = a + dir * 14, x2 = b - dir * 14;
      const h = Math.min(y - 92, Math.max(64, 34 + Math.abs(x2 - x1) * 0.22));  // high enough for the item to clear the arrowhead
      d = `M${x1} ${y} Q${(x1 + x2) / 2} ${y - 2 * h} ${x2} ${y}`;
      px = (x1 + x2) / 2; py = y - h;
      arc = { x1, y1: y, cx: (x1 + x2) / 2, cy: y - 2 * h, x2, y2: y };
    }
    let msg = `<path class="arrow" d="${d}" fill="none" stroke="${colour}" stroke-width="3.5"${v.reply ? ' stroke-dasharray="9 7"' : ""} marker-end="url(#ah-${marker})"/>`;
    const shown = v.items.slice(0, 3);
    if (shown.length) {
      shown.forEach((it, k) => {
        const dx = (k - (shown.length - 1) / 2) * 40;
        const role = it.role === "carry" ? "carry" : it.role;
        const dy = shown.length > 1 ? -26 : 0;
        msg += `<g class="moving" data-dx="${dx}" data-dy="${dy}" transform="translate(${px + dx} ${py + dy})">` +
          `${figures.itemBadge(figures.iconFor(byId[it.entity].label), role)}</g>`;
      });
    } else {
      msg += `<g class="moving" data-dx="0" data-dy="0" transform="translate(${px} ${py})">${figures.messageToken(v.reply ? "reply" : "request")}</g>`;
    }
    return { spots, msg, arc };
  }

  /* Play a drawn scene: Back, Next, Restart, the step dots, the arrow keys, and the cards of a choice frame. */
  function play(scene, layout, figures, doc, shared) {
    const $ = id => doc.getElementById(id);
    const Play = root.NavigatorPlay;
    const label = id => byId[id].label + (byId[id].figure === "entity" && shared && shared.has(byId[id].class) ? " (shared)" : "");
    const st = { choices: {}, i: 0, playing: false, speed: 1, timer: null, anim: null };
    const reduced = () => !!(root.matchMedia && root.matchMedia("(prefers-reduced-motion: reduce)").matches);
    const byId = {};
    for (const p of scene.participants) byId[p.id] = p;

    /* The items ride the arc from the sender to the top, where they rest; the arrow fades in meanwhile. */
    function travel(arc) {
      const moving = [...doc.querySelectorAll("#msg .moving")];
      const arrow = doc.querySelector("#msg .arrow");
      if (!arc || reduced() || !root.requestAnimationFrame) return;
      const ms = Play.TRAVEL / st.speed;
      const t0 = root.performance ? root.performance.now() : Date.now();
      const place = t => {
        const p = Play.pointOn(arc, t / 2);
        moving.forEach(g => g.setAttribute("transform", `translate(${p.x + +g.dataset.dx * t} ${p.y + +g.dataset.dy * t})`));
        if (arrow) arrow.setAttribute("opacity", 0.25 + 0.75 * t);
      };
      place(0);
      const tick = now => {
        const t = Math.min(1, (now - t0) / ms);
        const eased = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
        place(eased);
        st.anim = t < 1 ? root.requestAnimationFrame(tick) : null;
      };
      st.anim = root.requestAnimationFrame(tick);
    }

    function draw(moving) {
      if (st.anim && root.cancelAnimationFrame) root.cancelAnimationFrame(st.anim);
      st.anim = null;
      const v = Play.view(scene, st.choices, st.i);
      const active = new Set(v.kind === "none" || v.kind === "choice" ? [] : [v.from, v.to]);
      doc.querySelectorAll("#stage .fig").forEach(g => {
        const id = g.getAttribute("data-id");
        const lit = !active.size || active.has(id);
        g.setAttribute("opacity", lit ? 1 : 0.42);
        g.querySelectorAll(".name").forEach(t => t.setAttribute("font-weight", active.has(id) ? 800 : 700));
        const badge = g.querySelector(".newdoc");
        if (badge) badge.setAttribute("visibility", v.written.includes(id) ? "visible" : "hidden");
      });
      const m = frameMarkup(v, layout, figures, scene);
      $("spots").innerHTML = m.spots;
      $("msg").innerHTML = m.msg;
      if (moving) travel(m.arc);
      $("badges").innerHTML = v.loops.map(l => `<span class="badge">⟳ Repeats: ${esc(l)}</span>`).join("");
      const item = $("item");
      item.className = "item none";
      item.textContent = "";
      $("choices").innerHTML = "";
      if (v.kind === "none") {
        $("stepno").textContent = "";
        $("say").textContent = scene.name;
        $("who").textContent = scene.participants.length ? "No messages" : "This model has no flow yet";
      } else if (v.kind === "choice") {
        $("stepno").textContent = v.blockKind === "alt" ? "Choose a way" : "Optional";
        $("say").textContent = v.question;
        $("who").textContent = "Pick one, or press Next for the highlighted one";
        v.options.forEach(o => {
          const b = doc.createElement("button");
          b.type = "button";
          b.className = "choice" + (o.chosen ? " on" : "");
          b.innerHTML = `<span class="mark"></span><span>${esc(o.label)}<small>${o.steps ? `${o.steps} step${o.steps > 1 ? "s" : ""}` : "goes straight on"}` +
            `${o.chosen ? " · taken if you press Next" : ""}</small></span>`;
          b.onclick = () => { pause(); st.choices[v.block] = o.branch; go(st.i + 1, true); };
          $("choices").appendChild(b);
        });
      } else {
        $("stepno").textContent = `Step ${v.stepNumber} of ${v.steps}`;
        $("say").textContent = v.text || "(no caption)";
        $("who").textContent = v.who;
        if (v.kind === "in" || v.kind === "out") {
          item.className = "item " + v.kind;
          item.innerHTML = `<span class="tag">${v.kind === "in" ? "Input" : "Deliverable"}</span>${esc(label(v.items[0].entity))}`;
        } else if (v.items.length) {
          item.textContent = "Carries: " + v.items.map(it => label(it.entity)).join(", ");
        } else {
          item.textContent = v.reply ? "An answer" : "A request";
        }
      }
      const fs = Play.frames(scene, st.choices);
      const dots = $("dots");
      dots.textContent = "";
      fs.forEach((f, k) => {
        const b = doc.createElement("button");
        b.type = "button";
        b.className = (f.type === "choice" ? "ask " : "") + (k === st.i ? "on" : k < st.i ? "done" : "");
        b.title = f.type === "choice" ? "A choice" : `Step: ${scene.steps[f.n].text}`;
        b.setAttribute("aria-label", b.title);
        b.onclick = () => { pause(); go(k); };
        dots.appendChild(b);
      });
      $("back").disabled = $("restart").disabled = st.i <= 0;
      $("next").disabled = st.i >= fs.length - 1;
      $("play").disabled = !fs.length;
      $("play").textContent = st.playing ? "❚❚ Pause" : "▶ Play";
      $("play").setAttribute("aria-pressed", st.playing ? "true" : "false");
    }

    function go(i, moving) {
      const n = Play.frames(scene, st.choices).length;
      const to = Math.max(0, Math.min(n - 1, i));
      const forward = to === st.i + 1;
      st.i = to;
      draw(moving && forward);
    }

    /* Playing by itself: each frame stays for its dwell, then Next; a choice takes its highlighted card. */
    function schedule() {
      clearTimeout(st.timer);
      if (!st.playing) return;
      const fs = Play.frames(scene, st.choices);
      if (st.i >= fs.length - 1) {
        st.timer = setTimeout(pause, Play.dwell(Play.view(scene, st.choices, st.i), st.speed));
        return;
      }
      st.timer = setTimeout(() => { go(st.i + 1, true); schedule(); }, Play.dwell(Play.view(scene, st.choices, st.i), st.speed));
    }
    function playNow() {
      if (!Play.frames(scene, st.choices).length) return;
      if (st.i >= Play.frames(scene, st.choices).length - 1) go(0);
      st.playing = true;
      draw();
      schedule();
    }
    function pause() {
      clearTimeout(st.timer);
      if (st.playing) {
        st.playing = false;
        draw();
      }
    }

    $("next").onclick = () => { pause(); go(st.i + 1, true); };
    $("back").onclick = () => { pause(); go(st.i - 1); };
    $("restart").onclick = () => { pause(); go(0); };
    $("play").onclick = () => (st.playing ? pause() : playNow());
    $("speed").onchange = () => { st.speed = +$("speed").value || 1; if (st.playing) schedule(); };
    st.speed = +$("speed").value || 1;
    doc.onkeydown = e => {
      if (e.target && /^(SELECT|INPUT|TEXTAREA|BUTTON)$/.test(e.target.tagName) && e.key === " ") return;
      if (e.target && /^(SELECT|INPUT|TEXTAREA)$/.test(e.target.tagName)) return;
      if (e.key === "ArrowRight") { e.preventDefault(); pause(); go(st.i + 1, true); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); pause(); go(st.i - 1); }
      else if (e.key === "Home") { e.preventDefault(); pause(); go(0); }
      else if (e.key === " ") { e.preventDefault(); st.playing ? pause() : playNow(); }
    };
    go(0);
    /* Show the step and choices a scene was left at. */
    function restore(saved) {
      st.choices = Object.assign({}, saved.choices);
      go(saved.i);
    }
    return { go, restore, play: playNow, pause, state: st };
  }

  /* Draw a scene on the stage and play it; `open` steps into another scene (a sub-scene's sign calls it), and
   * `shared` holds the organization's master data classes. */
  function renderScene(scene, figures, doc, open, shared) {
    const $ = id => doc.getElementById(id);
    const stage = $("stage");
    const { svg, layout } = stageMarkup(scene, figures, root.NavigatorStage, shared);
    stage.setAttribute("viewBox", `0 0 ${layout.width} ${layout.height}`);
    stage.style.width = layout.scrolls ? `${(layout.width / root.NavigatorStage.VIEW_WIDTH) * 100}%` : "100%";
    stage.innerHTML = svg;
    stage.setAttribute("aria-label", `Stage for ${scene.name}: ${scene.participants.length} participants`);
    stage.querySelectorAll(".inside").forEach(sign => {
      const enter = () => open && open(sign.getAttribute("data-sub"));
      sign.addEventListener("click", enter);
      sign.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); enter(); } });
    });
    return { layout, player: play(scene, layout, figures, doc, shared) };
  }

  const api = { sceneIndex, reachable, pathTo, sceneByFolder, docsMarkup, start, startLevel, stageMarkup, frameMarkup, play, renderScene };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorPage = api;
})(typeof window !== "undefined" ? window : globalThis);
