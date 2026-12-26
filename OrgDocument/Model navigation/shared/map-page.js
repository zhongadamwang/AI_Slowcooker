/* Org Model Map — page: reads the map data and renders scenes from map-scene.js to SVG.
 *
 * Two modes. The single page embeds the whole map data. A level page (Model navigation: <body data-folder>) draws
 * one model level from its level-data.js and the shared model index; moving to another model opens that level's
 * page, and an entity defined at another level loads its properties from its home level's data. */
(function () {
  "use strict";
  const MN = window.ModelNavigation, HERE = MN && MN.here ? MN.here() : null;
  const LEVEL = HERE !== null && MN.levels[HERE] ? MN.levels[HERE].map : null;  // this level's data, on a level page
  const DATA = LEVEL ? MapScene.levelDocument(LEVEL, MN.index)
    : JSON.parse(document.getElementById("org-model-map-data").textContent);
  const CONFIG = LEVEL ? { navigator: "process-navigator.html" }
    : JSON.parse((document.getElementById("org-model-map-config") || {}).textContent || "{}");
  const FOLDER_OF = LEVEL ? Object.fromEntries(MN.index.models.map(m => [m.id, m.folder])) : null;
  const IX = MapScene.index(DATA);
  const FOLDERS = MapScene.modelFolders(DATA);  // shared with the Process Navigator's scene ids
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.getElementById("svg");
  // One selection shared by the tree and the relationship view (DD-007). The selected model is the
  // focused one: it is drawn large in the centre with rings for its related models (DD-011).
  const state = { level: 0, selected: null, entity: null, line: null, ghost: null, placeholder: null };
  const REDUCED = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let current = [];   // outlines last drawn: {model, x, y, w, h, r, role}
  let anim = null;
  // tree rows whose submodels are shown: all of them, or on a level page the path down to the level
  const open = new Set(LEVEL ? MapScene.ancestors(IX, LEVEL.model.id) : DATA.models.map(m => m.id));

  function el(tag, attrs, parent, text) {
    const n = document.createElementNS(NS, tag);
    for (const k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) n.setAttribute(k, attrs[k]);
    if (text !== undefined) n.textContent = text;
    if (parent) parent.appendChild(n);
    return n;
  }
  const fit = (s, px, size = 12) => {
    const max = Math.max(1, Math.floor(px / (size * 0.58)));
    return s.length <= max ? s : s.slice(0, Math.max(1, max - 1)) + "…";
  };
  function pathD(a, c, bendMax) {
    const mx = (a.x + c.x) / 2, my = (a.y + c.y) / 2, dx = c.x - a.x, dy = c.y - a.y, len = Math.hypot(dx, dy) || 1;
    const bend = Math.min(bendMax, len * 0.15);
    return `M${a.x},${a.y} Q${mx - dy / len * bend},${my + dx / len * bend} ${c.x},${c.y}`;
  }
  const endName = end => (end.kind === "entity" ? IX.E.get(end.key).name : IX.M.get(end.key).name);

  function render(scene) {
    const lineSel = state.line && scene.lines.find(l => l.key === state.line);
    const hl = lineSel ? MapScene.highlightFor(IX, lineSel) : { boxes: [], models: [] };
    const hlBoxes = new Set(hl.boxes), hlModels = new Set(hl.models);
    svg.replaceChildren();
    const defs = el("defs", {}, svg);
    const sh = el("filter", { id: "sh", x: "-20%", y: "-20%", width: "140%", height: "140%" }, defs);
    el("feDropShadow", { dx: 0, dy: 4, stdDeviation: 7, "flood-color": "#5A64B4", "flood-opacity": .16 }, sh);
    const gBubbles = el("g", { "data-layer": "bubbles" }, svg), gLines = el("g", { "data-layer": "lines" }, svg),
          gItems = el("g", { "data-layer": "items" }, svg);

    // large outlines first, so rings sit on top of the focused model's edge
    for (const b of [...scene.bubbles].sort((p, q) => q.w * q.h - p.w * p.h)) {
      if (b.w < 1 || b.h < 1) continue;
      const sel = b.model === state.selected;
      const g = el("g", { "data-model": b.model, "data-role": b.role, "data-selected": sel ? "true" : null,
                          style: sel ? null : "cursor:pointer" }, gBubbles);
      if (!sel) {
        g.addEventListener("click", () => select(b.model));
        el("title", {}, g, `${b.name}: click to explore`);
      }
      const on = hlModels.has(b.model);
      const top = b.y - b.h / 2, ring = scene.focus && b.model !== scene.focus;
      el("rect", { x: b.x - b.w / 2, y: top, width: b.w, height: b.h, rx: Math.min(b.big ? 26 : 12, b.h / 2), fill: ring ? "#F7F8FF" : "#fff",
                   stroke: on ? "#FF6B8B" : "#8E9BFF", "stroke-width": sel || on ? 4 : ring ? 2 : 2.5,
                   filter: "url(#sh)", "data-highlight": on ? "true" : null }, g);
      if (b.big) {
        el("text", { x: b.x, y: top + 30, "text-anchor": "middle", "font-size": 18, "font-weight": 800, fill: "#2B2F4A" }, g, fit(b.name, b.w - 40, 18));
        el("text", { x: b.x, y: top + 48, "text-anchor": "middle", "font-size": 11, "font-weight": 700, fill: "#8E9BFF" }, g, `Level ${b.level}`);
      } else if (ring) {  // a ring holds its name; the parent's says it is one level up
        el("text", { x: b.x, y: b.y + 4, "text-anchor": "middle", "font-size": 12, "font-weight": 800, fill: "#4A4F78" }, g,
           fit((b.role === "parent" ? "↑ " : "") + b.name, b.w - 16));
      } else {
        el("text", { x: b.x, y: top + 17, "text-anchor": "middle", "font-size": 12, "font-weight": 800, fill: "#4A4F78" }, g, fit(b.name, b.w - 16));
      }
    }
    for (const x of scene.boxes) {
      const g = gBubbles.querySelector(`[data-model="${CSS.escape(x.model)}"]`);
      const on = hlBoxes.has(x.id);
      el("rect", { x: x.x, y: x.y, width: x.w, height: x.h, rx: Math.min(12, x.w / 8), fill: x.color[0], stroke: on ? "#FF6B8B" : x.color[1],
                   "stroke-width": on ? 4.5 : 1.6, "data-box": x.id, "data-highlight": on ? "true" : null }, g);
      if (x.labelled) el("text", { x: x.x + 10, y: x.y + 17, "font-size": 12, "font-weight": 800, fill: x.color[1] }, g, fit(x.label, x.w - 16));
    }
    for (const ln of scene.lines) {
      if (Math.hypot(ln.from.x - ln.to.x, ln.from.y - ln.to.y) < 1) continue;
      const n = MapScene.relTexts(IX, ln.relationships.map(id => IX.R.get(id))).length;
      const d = pathD(ln.from, ln.to, 40), sel = state.line === ln.key;
      const g = el("g", { "data-line": ln.key, "data-selected": sel ? "true" : null, style: "cursor:pointer" }, gLines);
      // green inside the current model and its submodels, blue-grey towards other models
      el("path", { d, fill: "none", stroke: sel ? "#FF6B8B" : ln.inside ? "#3BA776" : "#7A85B8", "stroke-width": sel ? 4 : 2.2 + Math.min(2, (n - 1) * 0.8),
                   "stroke-linecap": "round", opacity: scene.focus || sel ? 1 : 0.6 }, g);
      el("path", { d, fill: "none", stroke: "transparent", "stroke-width": 14 }, g);  // easier to hit
      el("title", {}, g, `${endName(ln.a)} ↔ ${endName(ln.b)}: ${n} relationship${n > 1 ? "s" : ""}, click for details`);
      g.addEventListener("click", ev => { ev.stopPropagation(); pickLine(ln); });
    }
    for (const o of scene.owned || []) {  // thin tie from an owner's icon to each entity it owns
      if (Math.hypot(o.from.x - o.to.x, o.from.y - o.to.y) < 1) continue;
      el("line", { x1: o.from.x, y1: o.from.y, x2: o.to.x, y2: o.to.y, stroke: "#B9BEDD", "stroke-width": 1.2,
                   "stroke-dasharray": "2 3", "data-owned": o.entity, "pointer-events": "none" }, gLines);
    }
    for (const gh of scene.ghosts || []) {  // dashed line from the entity to its ghost chip (I-7)
      const sel = state.ghost === gh.key, d = pathD(gh.from, gh, 0);
      const g = el("g", { "data-ghost-line": gh.key, style: "cursor:pointer" }, gLines);
      el("path", { d, fill: "none", stroke: sel ? "#FF6B8B" : "#C2C6DC", "stroke-width": sel ? 3.5 : 1.6,
                   "stroke-dasharray": "5 4", "stroke-linecap": "round" }, g);
      el("path", { d, fill: "none", stroke: "transparent", "stroke-width": 14 }, g);
      el("title", {}, g, `${gh.name}: related class${gh.home ? `, defined in ${gh.home}` : " with no entity on the map yet"}`);
      g.addEventListener("click", ev => { ev.stopPropagation(); pickGhost(gh); });
    }
    for (const e of scene.entities) {
      const stroke = e.color ? e.color[1] : "#B4BAE0", sel = state.entity === e.id;
      const pickable = !e.dot && e.model === scene.focus;
      const g = el("g", { "data-entity": e.id, "data-selected": sel ? "true" : null, style: pickable ? "cursor:pointer" : null,
                          "pointer-events": e.dot ? "none" : null }, gItems);
      if (e.dot) {
        el("circle", { cx: e.x, cy: e.y, r: e.dotR, fill: stroke }, g);
      } else {
        const elsewhere = LEVEL && IX.E.get(e.id).home !== null && IX.E.get(e.id).home !== undefined;  // defined at another level
        el("rect", { x: e.x - e.w / 2, y: e.y - e.h / 2, width: e.w, height: e.h, rx: 3, fill: "#fff",
                     stroke: sel ? "#FF6B8B" : stroke, "stroke-width": sel ? 3.5 : 1.8, "stroke-dasharray": elsewhere ? "5 3" : null,
                     "data-elsewhere": elsewhere ? "true" : null }, g);
        el("text", { x: e.x, y: e.y + 4, "text-anchor": "middle", "font-size": 12, "font-weight": 700, fill: "#2B2F4A" }, g, fit(e.name, e.w - 10));
      }
      const ownerName = e.under ? (IX.M.get(e.under) || IX.P.get(e.under)).name : null;
      const ownedBy = ownerName ? ` (owned by ${ownerName})` : IX.E.get(e.id).owner === "Organization" ? " (organization master data)" : "";
      el("title", {}, g, (pickable ? `${e.name}: click to see its properties` : e.name) + ownedBy);
      if (pickable) g.addEventListener("click", ev => { ev.stopPropagation(); pickEntity(e.id); });
    }
    for (const gh of scene.ghosts || []) {
      const sel = state.ghost === gh.key;
      const g = el("g", { "data-ghost": gh.key, "data-selected": sel ? "true" : null, style: "cursor:pointer" }, gItems);
      el("rect", { x: gh.x - gh.w / 2, y: gh.y - gh.h / 2, width: gh.w, height: gh.h, rx: 3, fill: "#FAFAFD",
                   stroke: sel ? "#FF6B8B" : "#A9AEC8", "stroke-width": sel ? 2.5 : 1.5, "stroke-dasharray": "4 3" }, g);
      el("text", { x: gh.x, y: gh.y + 4, "text-anchor": "middle", "font-size": 11.5, "font-style": "italic", "font-weight": 600,
                   fill: "#8C91AE" }, g, gh.name);
      el("title", {}, g, `${gh.name}: related class${gh.home ? `, defined in ${gh.home}` : " with no entity on the map yet"}, click for details`);
      g.addEventListener("click", ev => { ev.stopPropagation(); pickGhost(gh); });
    }
    for (const p of scene.placeholders || []) {  // planned decomposition: dashed outline, no model behind it yet
      const sel = state.placeholder === p.id;
      const g = el("g", { "data-placeholder": p.id, "data-selected": sel ? "true" : null, style: "cursor:pointer" }, gItems);
      g.addEventListener("click", ev => { ev.stopPropagation(); pickPlaceholder(p.id); });
      el("rect", { x: p.x - p.w / 2, y: p.y - p.h / 2, width: p.w, height: p.h, rx: Math.min(10, p.h / 2), fill: "#FFFDF5",
                   stroke: sel ? "#FF6B8B" : "#D9A93A", "stroke-width": sel ? 3 : 1.8, "stroke-dasharray": "5 4" }, g);
      if (p.labelled) {
        el("text", { x: p.x, y: p.y - 5, "text-anchor": "middle", "font-size": 8.5, "font-weight": 800, fill: "#C08F1E",
                     "letter-spacing": ".06em" }, g, "PLANNED");
        el("text", { x: p.x, y: p.y + 10, "text-anchor": "middle", "font-size": 11, "font-weight": 700, "font-style": "italic",
                     fill: "#8C7A4A" }, g, fit(p.name, p.w - 12, 11));
      }
      el("title", {}, g, `${p.name}: decomposition planned${p.rationale ? ` (${p.rationale})` : ""}, click for details`);
    }
    for (const s of scene.submodels) {
      const g = el("g", { "data-submodel": s.model, style: "cursor:pointer" }, gItems);
      g.addEventListener("click", ev => { ev.stopPropagation(); select(s.model); });
      el("rect", { x: s.x - s.w / 2, y: s.y - s.h / 2, width: s.w, height: s.h, rx: Math.min(10, s.h / 2), fill: "#F3F4FF", stroke: "#8E9BFF",
                   "stroke-width": 2, "stroke-dasharray": s.labelled ? null : "3 3" }, g);
      if (s.labelled) {  // the level badge, then the name
        const left = s.x - s.w / 2;
        el("text", { x: left + 9, y: s.y + 4, "font-size": 10, "font-weight": 800, fill: "#8E9BFF" }, g, "L" + s.level);
        el("text", { x: left + 30, y: s.y + 4, "font-size": 11, "font-weight": 700, fill: "#4A4F78" }, g, fit(s.name, s.w - 36, 11));
      }
      el("title", {}, g, `${s.name} (submodel): click to dive in`);
    }
  }

  function renderLevels() {
    const box = document.getElementById("levels");
    box.replaceChildren();
    for (const l of DATA.levels) {
      const b = document.createElement("button");
      b.textContent = `Level ${l.level}`;
      b.className = state.level === l.level ? "on" : "";
      b.onclick = () => goLevel(l.level);
      box.appendChild(b);
    }
  }

  function renderTree() {
    const root = document.getElementById("treeRoot");
    root.replaceChildren();
    for (const r of MapScene.treeRows(IX, open)) {
      const li = document.createElement("li"), row = document.createElement("div");
      row.className = "row" + (r.model === state.selected ? " on" : "");
      row.dataset.model = r.model;
      row.style.paddingLeft = 8 + r.depth * 14 + "px";
      row.setAttribute("role", "treeitem");
      row.setAttribute("aria-level", r.depth + 1);
      if (r.children) row.setAttribute("aria-expanded", r.open);
      const tw = document.createElement("span");
      tw.className = "tw";
      tw.textContent = r.children ? (r.open ? "▾" : "▸") : "";
      tw.onclick = ev => { ev.stopPropagation(); open.has(r.model) ? open.delete(r.model) : open.add(r.model); renderTree(); };
      const lv = document.createElement("span"); lv.className = "lv"; lv.textContent = "L" + r.level;
      const nm = document.createElement("span"); nm.className = "nm"; nm.textContent = r.name; nm.title = r.name;
      const n = document.createElement("span"); n.className = "n";
      n.textContent = r.entities ? `${r.entities} entit${r.entities === 1 ? "y" : "ies"}` : "";
      row.append(tw, lv, nm, n);
      row.onclick = () => select(r.model);
      li.appendChild(row);
      root.appendChild(li);
    }
  }

  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const relRow = r => `<div class="rel">${esc(r.source)} — ${esc(r.label)} → ${esc(r.target)}</div>`;
  function showCard(html) { document.getElementById("cardBody").innerHTML = html; document.getElementById("card").classList.add("show"); }
  function hideCard() { document.getElementById("card").classList.remove("show"); }

  function pickEntity(eid) {
    const c = MapScene.entityCard(IX, eid);
    state.entity = eid; state.line = state.ghost = state.placeholder = null;
    let h = `<div class="title">${esc(c.title)}</div><div class="sub">${esc(c.boundary || "Outside any boundary")} · ${esc(c.model)}</div>`;
    if (c.masterData) h += `<div class="rel"><b>Organization master data</b>: owned by the organization, used at every level</div>`;
    else if (c.owner) h += `<div class="rel">Owned by <b>${esc(c.owner)}</b></div>`;
    h += "<h2>Properties</h2>";
    h += c.properties.length
      ? "<table>" + c.properties.map(p => `<tr><td>${esc(p.name)}</td><td class="t">${esc(p.typeLabel)}</td></tr>`).join("") + "</table>"
      : `<div class="empty">No properties recorded yet.</div>`;
    const e = IX.E.get(eid);
    if (LEVEL && e.home !== null && e.home !== undefined) {
      const home = MN.byFolder(MN.index)[e.home];
      h += `<h2>Defined at</h2><div class="rel"><a href="${esc(MN.href(HERE, e.home, "org-model-map.html"))}">${esc(home ? home.name : e.home)}</a>` +
           ` · this level uses it</div>`;
      if (!e.loaded) {  // its members are at its home: load that level's data once
        e.loaded = true;
        MN.load(e.home, d => {
          const cls = d && d.map.classes.find(x => x.class === e.class);
          if (cls) { e.properties = cls.properties; e.operations = cls.operations; }
          if (state.entity === eid) pickEntity(eid);
        });
      }
    }
    if (c.relationships.length) h += "<h2>Relationships</h2>" + c.relationships.map(relRow).join("");
    showCard(h);
    redraw();
  }

  function pickLine(line) {
    const c = MapScene.lineCard(IX, line, state.selected);
    state.line = line.key; state.entity = state.ghost = state.placeholder = null;
    const n = c.relationships.length;
    let h = `<div class="title">${esc(c.title)}</div><div class="sub">${n} relationship${n > 1 ? "s" : ""}</div>` + c.relationships.map(relRow).join("");
    h += c.crossing.length
      ? `<div class="rel" style="margin-top:8px">Crosses boundaries: ${c.crossing.map(b => `<b>${esc(b)}</b>`).join(" and ")} ${c.crossing.length > 1 ? "are" : "is"} highlighted.</div>`
      : `<div class="rel" style="margin-top:8px">Both ends are in <b>${esc(c.sameBoundary)}</b>, so no boundary is highlighted.</div>`;
    showCard(h);
    redraw();
  }

  /* A ghost chip's card (I-7): the related class, its relationships in words, and why it is not
   * on the map. Nothing is highlighted. */
  function pickGhost(gh) {
    const c = MapScene.ghostCard(IX, gh);
    state.ghost = gh.key; state.entity = state.line = state.placeholder = null;
    const why = c.home
      ? `${esc(c.title)} is defined in <b>${esc(c.home)}</b>, but no collaboration diagram uses it as a participant, so it has no place on the map. `
      : `No business entity uses ${esc(c.title)} yet, so it has no place on the map. `;
    showCard(`<div class="title">${esc(c.title)}</div><div class="sub">Related class, ${c.home ? `defined in ${esc(c.home)}` : "not on the map yet"}</div>` +
      c.relationships.map(relRow).join("") +
      `<div class="empty" style="margin-top:8px">${why}It is shown here because ${esc(c.entity)} relates to it.</div>`);
    redraw();
  }

  /* A planned placeholder's card: the control, why its decomposition waits, and what it owns. */
  function pickPlaceholder(pid) {
    const c = MapScene.placeholderCard(IX, pid);
    state.placeholder = pid; state.entity = state.line = state.ghost = null;
    let h = `<div class="title">${esc(c.title)}</div><div class="sub">${esc(c.boundary || "Outside any boundary")} · ${esc(c.model)}</div>` +
      `<div class="rel">Decomposition <b>planned</b>: it has no sub-model yet.</div>`;
    if (c.rationale) h += `<div class="rel">${esc(c.rationale)}</div>`;
    if (c.owned.length) h += "<h2>Owns</h2>" + c.owned.map(n => `<div class="rel">${esc(n)}</div>`).join("");
    showCard(h);
    redraw();
  }

  const picked = () => state.entity || state.line || state.ghost || state.placeholder;
  function clearPick() { state.entity = state.line = state.ghost = state.placeholder = null; hideCard(); }
  function redraw() { if (!anim) draw(window.__orgModelMap.scene); updateHint(); }
  function updateHint() {
    const f = state.selected;
    document.getElementById("hint").textContent = !f ? `Level ${state.level} · click a model to explore, or a line for its details`
      : picked() ? "Esc or click empty space to clear the selection"
      : `${IX.M.get(f).name} · click an entity, a line or a ring · ${LEVEL ? (IX.M.get(f).parent ? "Esc to go up a level" : "a ring opens its level") : "Esc for the level overview"}`;
  }

  const size = () => ({ w: Math.max(320, svg.clientWidth || 800), h: Math.max(320, svg.clientHeight || 600) });

  /* Move the bubbles to their places for the current state with a short spring (T08: springy zoom).
   * A model that appears grows out of its submodel icon; one that goes away shrinks to nothing. */
  function show() {
    const { w, h } = size();
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
    const focus = state.selected;
    const target = focus ? MapScene.focusBubbles(IX, focus, w, h) : MapScene.levelBubbles(IX, state.level, w, h);
    const final = MapScene.sceneFor(IX, target, focus, { w, h });
    window.__orgModelMap.scene = final;
    renderLevels();
    updateHint();
    syncLinks();
    const was = new Map(current.map(b => [b.model, b]));
    const icons = new Map(((window.__orgModelMap.drawn || {}).submodels || []).map(s => [s.model, s]));
    const from = target.map(t => was.get(t.model) || icons.get(t.model) || { x: t.x, y: t.y, w: 0, h: 0, r: 0 });
    const leaving = current.filter(b => !target.some(t => t.model === b.model));
    current = target;
    if (REDUCED || !from.length) { draw(final); return; }
    const t0 = performance.now(), spring = p => (p >= 1 ? 1 : 1 - Math.exp(-6.2 * p) * Math.cos(9.4 * p));
    const step = now => {
      if (anim !== step) return;
      const p = Math.min(1, (now - t0) / 720), e = spring(p);
      if (p >= 1) { anim = null; draw(final); return; }
      const mix = (a, b) => a + (b - a) * e;
      const grow = (a, b) => Math.max(0, mix(a || 0, b));
      const frame = target.map((t, i) => ({ ...t, x: mix(from[i].x, t.x), y: mix(from[i].y, t.y),
                                            w: grow(from[i].w, t.w), h: grow(from[i].h, t.h), r: grow(from[i].r, t.r) }))
        .concat(leaving.map(b => { const s = 1 - Math.min(1, p * 2); return { ...b, w: b.w * s, h: b.h * s, r: b.r * s }; }));
      draw(MapScene.sceneFor(IX, frame, focus, { w, h }));
      requestAnimationFrame(step);
    };
    anim = step;
    requestAnimationFrame(step);
  }
  function draw(scene) { render(scene); window.__orgModelMap.drawn = scene; }

  /* The address names the focused model (#model=<folder>), and the navigator link plays it. */
  function syncLinks() {
    if (LEVEL) return;  // a level page's links are fixed: its navigator sits beside it
    const folder = state.selected ? FOLDERS[state.selected] : null;
    if (history.replaceState) history.replaceState(null, "", folder ? `#model=${folder}` : location.pathname + location.search);
    const link = document.getElementById("navlink");
    if (!link) return;
    link.hidden = !(CONFIG.navigator && folder);
    if (!link.hidden) link.href = `${CONFIG.navigator}#scene=${folder}`;
  }
  function modelInAddress() {
    const m = /(?:^#|&)model=([^&]+)/.exec(location.hash);
    return m ? MapScene.modelForFolder(DATA, decodeURIComponent(m[1])) : null;
  }

  /* Select (focus) a model from either view: the tree highlights it, expanding its ancestors, and
   * the relationship view moves it to the centre. */
  function select(mid) {
    if (LEVEL && mid !== LEVEL.model.id) {  // another model: open its level's map
      if (FOLDER_OF[mid] !== undefined) location.href = MN.href(HERE, FOLDER_OF[mid], "org-model-map.html");
      return;
    }
    if (state.selected === mid) return;
    clearPick();
    state.selected = mid;
    state.level = IX.M.get(mid).level;
    for (const a of MapScene.ancestors(IX, mid).slice(1)) open.add(a);
    renderTree();
    const row = document.querySelector(`#tree .row[data-model="${CSS.escape(mid)}"]`);
    if (row) row.scrollIntoView({ block: "nearest" });
    show();
  }

  /* Overview of one level. A level with a single model (Level 0: Organisation) focuses it. */
  function goLevel(level) {
    const lv = DATA.levels.find(l => l.level === level);
    if (lv && lv.models.length === 1) return select(lv.models[0]);
    clearPick();
    state.selected = null;
    state.level = level;
    renderTree();
    show();
  }

  /* A level page's header: the path from the organization (every level a link), Up, and the level's navigator. */
  function levelHeader() {
    const trail = MN.trail(MN.index, HERE), crumbs = document.getElementById("crumbs");
    document.title = `Org Model Map · ${trail[trail.length - 1].name}`;
    crumbs.hidden = false;
    crumbs.replaceChildren(...trail.flatMap((m, i) => {
      const node = i < trail.length - 1 ? Object.assign(document.createElement("a"), { href: MN.href(HERE, m.folder, "org-model-map.html") })
        : document.createElement("b");
      node.textContent = m.name;
      return i ? [Object.assign(document.createElement("span"), { className: "sep", textContent: "›" }), node] : [node];
    }));
    const up = document.getElementById("uplink");
    if (trail.length > 1) { up.hidden = false; up.href = MN.href(HERE, trail[trail.length - 2].folder, "org-model-map.html"); }
    document.getElementById("levels").style.display = "none";
    const nav = document.getElementById("navlink");
    if (nav) { nav.hidden = false; nav.href = CONFIG.navigator; }
  }

  window.__orgModelMap = { data: DATA, state, select, goLevel, showLevel: goLevel, pickEntity, pickPlaceholder, scene: null, drawn: null };
  // entity, line and submodel clicks stop here; any other click clears the card
  svg.addEventListener("click", () => { if (picked()) { clearPick(); redraw(); } });
  document.getElementById("cardClose").onclick = () => { clearPick(); redraw(); };
  window.addEventListener("resize", show);
  document.addEventListener("keydown", ev => {
    if (ev.key !== "Escape") return;
    if (picked()) { clearPick(); redraw(); }
    else if (LEVEL) { if (IX.M.get(LEVEL.model.id).parent) select(IX.M.get(LEVEL.model.id).parent); }
    else if (state.selected) goLevel(IX.M.get(state.selected).level);
  });
  document.getElementById("treeRoot").setAttribute("role", "tree");
  window.addEventListener("hashchange", () => { const mid = modelInAddress(); if (mid) select(mid); });
  renderTree();
  if (LEVEL) {
    levelHeader();
    select(LEVEL.model.id);
  } else {
    const asked = modelInAddress();
    if (asked) select(asked); else goLevel(0);
  }
})();
