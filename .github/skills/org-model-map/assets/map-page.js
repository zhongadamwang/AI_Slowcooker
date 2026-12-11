/* Org Model Map — page: reads the embedded map data and renders scenes from map-scene.js to SVG. */
(function () {
  "use strict";
  const DATA = JSON.parse(document.getElementById("org-model-map-data").textContent);
  const IX = MapScene.index(DATA);
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.getElementById("svg");
  // One selection shared by the tree and the relationship view (DD-007).
  const state = { level: 0, selected: null };
  const open = new Set(DATA.models.map(m => m.id));  // tree rows whose submodels are shown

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
    svg.replaceChildren();
    const defs = el("defs", {}, svg);
    const sh = el("filter", { id: "sh", x: "-20%", y: "-20%", width: "140%", height: "140%" }, defs);
    el("feDropShadow", { dx: 0, dy: 4, stdDeviation: 7, "flood-color": "#5A64B4", "flood-opacity": .16 }, sh);
    const gBubbles = el("g", { "data-layer": "bubbles" }, svg), gLines = el("g", { "data-layer": "lines" }, svg),
          gItems = el("g", { "data-layer": "items" }, svg);

    for (const b of scene.bubbles) {
      const sel = b.model === state.selected;
      const g = el("g", { "data-model": b.model, "data-selected": sel ? "true" : null, style: "cursor:pointer" }, gBubbles);
      g.addEventListener("click", () => select(b.model));
      el("circle", { cx: b.x, cy: b.y, r: b.r, fill: "#fff", stroke: sel ? "#FF6B8B" : "#8E9BFF", "stroke-width": sel ? 4 : 2.5, filter: "url(#sh)" }, g);
      if (b.big) {
        el("text", { x: b.x, y: b.y - b.r * 0.78, "text-anchor": "middle", "font-size": 18, "font-weight": 800, fill: "#2B2F4A" }, g, b.name);
        el("text", { x: b.x, y: b.y - b.r * 0.78 + 18, "text-anchor": "middle", "font-size": 11, "font-weight": 700, fill: "#8E9BFF" }, g, `Level ${b.level}`);
      } else {
        el("text", { x: b.x, y: b.y + b.r + 16, "text-anchor": "middle", "font-size": 12, "font-weight": 800, fill: "#4A4F78" }, g, fit(b.name, 150));
      }
    }
    for (const x of scene.boxes) {
      const g = gBubbles.querySelector(`[data-model="${CSS.escape(x.model)}"]`);
      el("rect", { x: x.x, y: x.y, width: x.w, height: x.h, rx: Math.min(18, x.w / 6), fill: x.color[0], stroke: x.color[1],
                   "stroke-width": 1.6, "data-box": x.id }, g);
      if (x.labelled) el("text", { x: x.x + 10, y: x.y + 17, "font-size": 12, "font-weight": 800, fill: x.color[1] }, g, fit(x.label, x.w - 16));
    }
    for (const ln of scene.lines) {
      const n = ln.relationships.length, d = pathD(ln.from, ln.to, 40);
      const g = el("g", { "data-line": ln.key }, gLines);
      el("path", { d, fill: "none", stroke: "#7A85B8", "stroke-width": 2.2 + Math.min(2, (n - 1) * 0.8), "stroke-linecap": "round" }, g);
      el("title", {}, g, `${endName(ln.a)} ↔ ${endName(ln.b)}: ${n} relationship${n > 1 ? "s" : ""}`);
    }
    for (const e of scene.entities) {
      const stroke = e.color ? e.color[1] : "#B4BAE0";
      const g = el("g", { "data-entity": e.id }, gItems);
      if (e.dot) {
        el("circle", { cx: e.x, cy: e.y, r: e.dotR, fill: stroke }, g);
      } else {
        el("rect", { x: e.x - e.w / 2, y: e.y - e.h / 2, width: e.w, height: e.h, rx: e.h / 2, fill: "#fff", stroke, "stroke-width": 1.8 }, g);
        el("text", { x: e.x, y: e.y + 4, "text-anchor": "middle", "font-size": 12, "font-weight": 700, fill: "#2B2F4A" }, g, fit(e.name, e.w - 10));
      }
      el("title", {}, g, e.name);
    }
    for (const s of scene.submodels) {
      const g = el("g", { "data-submodel": s.model, style: "cursor:pointer" }, gItems);
      g.addEventListener("click", ev => { ev.stopPropagation(); select(s.model); });
      el("circle", { cx: s.x, cy: s.y, r: s.r, fill: "#F3F4FF", stroke: "#8E9BFF", "stroke-width": 2, "stroke-dasharray": s.labelled ? null : "3 3" }, g);
      if (s.labelled) {
        el("text", { x: s.x, y: s.y + 4, "text-anchor": "middle", "font-size": 10, "font-weight": 800, fill: "#8E9BFF" }, g, "L" + s.level);
        el("text", { x: s.x, y: s.y + s.r + 13, "text-anchor": "middle", "font-size": 11, "font-weight": 700, fill: "#5A5F86" }, g, fit(s.name, s.cw));
      }
      el("title", {}, g, `${s.name} (submodel)`);
    }
  }

  function renderLevels() {
    const box = document.getElementById("levels");
    box.replaceChildren();
    for (const l of DATA.levels) {
      const b = document.createElement("button");
      b.textContent = `Level ${l.level}`;
      b.className = state.level === l.level ? "on" : "";
      b.onclick = () => showLevel(l.level);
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

  /* Select a model from either view: the tree highlights it (expanding its ancestors) and the
   * relationship view shows its level with its bubble marked. Focusing it is T11. */
  function select(mid) {
    state.selected = mid;
    for (const a of MapScene.ancestors(IX, mid).slice(1)) open.add(a);
    renderTree();
    showLevel(IX.M.get(mid).level);
    const row = document.querySelector(`#tree .row[data-model="${CSS.escape(mid)}"]`);
    if (row) row.scrollIntoView({ block: "nearest" });
  }

  function showLevel(level) {
    state.level = level;
    if (state.selected && IX.M.get(state.selected).level !== level) { state.selected = null; renderTree(); }
    renderLevels();
    const scene = MapScene.levelScene(IX, level, svg.clientWidth || 800, svg.clientHeight || 600);
    svg.setAttribute("viewBox", `0 0 ${svg.clientWidth || 800} ${svg.clientHeight || 600}`);
    render(scene);
    document.getElementById("hint").textContent = state.selected ? `Level ${level} · ${IX.M.get(state.selected).name} selected` : `Level ${level}`;
    window.__orgModelMap.scene = scene;
  }

  window.__orgModelMap = { data: DATA, state, showLevel, select, scene: null };
  window.addEventListener("resize", () => showLevel(state.level));
  document.getElementById("treeRoot").setAttribute("role", "tree");
  renderTree();
  showLevel(0);
})();
