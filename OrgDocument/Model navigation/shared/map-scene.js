/* Org Model Map — scene layout (pure functions, no DOM).
 *
 * Turns map data (format 2.2, references/map-data-format.md; 2.0 and 2.1 are read too) into a scene: positioned
 * model bubbles, box boundaries, entities, submodel icons, planned placeholders and relationship lines.
 * An entity placed under its owner (2.1 `placed_under`) is drawn beneath the owner's icon. The page renders a
 * scene to SVG; tests check scenes directly with Node.
 *
 * Coordinates are in pixels of a view of the given width and height.
 */
(function (root) {
  "use strict";

  const PALETTE = [["#FFD9E4", "#F08AA8"], ["#CCF3E4", "#53C29A"], ["#D9E6FF", "#6E95E8"],
                   ["#FFF1C4", "#E0B53D"], ["#E9DDFF", "#9A7BE0"], ["#FFE3C7", "#E8995A"]];

  /* A class name in words, for people (R-019): "PackageReview" -> "Package Review",
   * "SCMControlSystem" -> "SCM Control System", "EServiceExpress" -> "EService Express". */
  function words(cls) {
    if (!cls) return cls;
    return String(cls).replace(/_/g, " ").replace(/([a-z0-9])([A-Z])/g, "$1 $2")
      .replace(/([A-Z]{2,})([A-Z][a-z])/g, "$1 $2").replace(/\s+/g, " ").trim();
  }

  /* A property type in words: "ProcessNode[]" -> "list of Process Node", "List~Step~" -> "list of Step". */
  function typeWords(type) {
    if (!type) return "";
    const t = String(type).trim();
    const list = t.match(/^(.*)\[\]$/) || t.match(/^(?:List|Set|Array|Collection)\s*[~<](.*)[~>]$/);
    return list ? `list of ${words(list[1])}` : words(t.replace(/~/g, " "));
  }

  function index(data) {
    return {
      data,
      M: new Map(data.models.map(m => [m.id, m])),
      B: new Map(data.boundaries.map(b => [b.id, b])),
      E: new Map(data.entities.map(e => [e.id, e])),
      P: new Map((data.placeholders || []).map(p => [p.id, p])),
      R: new Map(data.relationships.map(r => [r.id, r])),
      H: new Map((data.class_homes || []).map(h => [`${h.process}|${h.class}`, h.model])),  // 2.2: where a class is defined
      interiors: new Map(),
    };
  }

  /* Layout of a model's inside in unit-circle coordinates: one region per box boundary (plus one
   * for items outside every box), each holding its entities and the submodels drawn in it. */
  function interior(ix, mid) {
    if (ix.interiors.has(mid)) return ix.interiors.get(mid);
    const m = ix.M.get(mid);
    const regions = m.boundaries.map((bid, i) => ({ id: bid, label: ix.B.get(bid).label, color: PALETTE[i % PALETTE.length], items: [] }));
    const outside = { id: null, label: null, color: null, items: [] };
    const byId = new Map(regions.map(r => [r.id, r]));
    const owners = new Map();  // submodel or placeholder id -> its item
    for (const cid of m.children) {
      const it = { kind: "model", id: cid, owned: [] };
      owners.set(cid, it);
      (byId.get(ix.M.get(cid).boundary) || outside).items.push(it);
    }
    for (const pid of m.placeholders || []) {
      const it = { kind: "placeholder", id: pid, owned: [] };
      owners.set(pid, it);
      (byId.get(ix.P.get(pid).boundary) || outside).items.push(it);
    }
    for (const eid of m.entities) {
      const e = ix.E.get(eid), region = byId.get(e.boundary) || outside, own = owners.get(e.placed_under);
      // an owned entity sits beneath its owner's icon when both are in the same box
      if (own && region.items.includes(own)) own.owned.push(eid);
      else region.items.push({ kind: "entity", id: eid });
    }
    if (outside.items.length) regions.push(outside);
    const n = Math.max(regions.length, 1), cols = Math.ceil(Math.sqrt(n)), rows = Math.ceil(n / cols);
    const side = 1.44, cw = side / cols, ch = (side * (rows === 1 ? 0.62 : 0.94)) / rows, top = -(ch * rows) / 2 + 0.11;
    // one row of regions shares the width by what each holds (a labelled entity takes more room than an icon), so a
    // box of many entities beside a few sub-models is not squeezed into half; several rows keep equal cells
    const weight = r => Math.max(1, r.items.reduce((s, it) => s + (it.kind === "entity" || (it.owned && it.owned.length) ? 1.6 : 1), 0));
    const total = regions.reduce((s, r) => s + weight(r), 0);
    const clamped = regions.map(r => Math.min(Math.max(side * weight(r) / total, side * 0.22), side * 0.78));
    const widths = clamped.map(w => w * side / clamped.reduce((s, x) => s + x, 0));  // back to the full width
    let left = -side / 2;
    regions.forEach((r, i) => {
      const c = i % cols, row = Math.floor(i / cols);
      const inRow = row === rows - 1 ? n - cols * (rows - 1) : cols;
      r.x = -(cw * inRow) / 2 + c * cw + 0.03; r.y = top + row * ch + 0.03; r.w = cw - 0.06; r.h = ch - 0.06;
      if (rows === 1 && n > 1) {
        r.x = left + 0.03; r.w = widths[i] - 0.06; left += widths[i];
      }
      const k = Math.max(r.items.length, 1), pillish = r.items.some(x => x.kind === "entity" || (x.owned && x.owned.length)) ? 3 : 1;
      const ic = Math.min(k, Math.max(1, Math.round(Math.sqrt(k * r.w / r.h / pillish)))), ir = Math.ceil(k / ic);
      r.items.forEach((it, j) => {
        const a = j % ic, b = Math.floor(j / ic);
        it.u = r.x + (a + 0.5) * r.w / ic; it.v = r.y + 0.07 + (b + 0.5) * (r.h - 0.07) / ir;
        it.cw = r.w / ic; it.ch = (r.h - 0.07) / ir;
      });
    });
    const out = { regions };
    ix.interiors.set(mid, out);
    return out;
  }

  /* Positions of the bubbles for one level's overview: every model at that level, in a grid. */
  function levelBubbles(ix, level, width, height) {
    const lv = ix.data.levels.find(l => l.level === level);
    const ids = lv ? lv.models : [];
    const n = ids.length, cols = Math.min(Math.max(n, 1), 3), rows = Math.ceil(n / cols);
    const r = Math.min(n === 1 ? Math.min(width * 0.31, height * 0.39) : 165, width / (cols * 2.35), (height - 60) / (rows * 2.3));
    return ids.map((id, i) => {
      const c = i % cols, row = Math.floor(i / cols), inRow = row === rows - 1 ? n - cols * (rows - 1) : cols;
      return { model: id, x: width / 2 + (c - (inRow - 1) / 2) * r * 2.35, y: 30 + (height - 30) / 2 + (row - (rows - 1) / 2) * r * 2.3, r };
    });
  }

  /* Draw the given bubbles: boxes, entities and submodel icons inside each, then the lines.
   * Lines follow DD-011: one line per pair of drawn ends, listing every relationship it stands for.
   * An entity that is not drawn is represented by the nearest drawn model that contains it.
   * A line is `inside` when both its ends are drawn in the same bubble (the focused model and the
   * submodels under it); a line to another bubble is not.
   * With `focus`, only the focused model's entities, its submodel icons and the rings end lines.
   * `view` ({w, h}, optional) keeps ghost chips inside the view. */
  function sceneFor(ix, bubbles, focus, view) {
    const scene = { focus: focus || null, bubbles: [], boxes: [], entities: [], submodels: [], placeholders: [], owned: [],
                    lines: [], ghosts: [] };
    const shown = new Set(bubbles.map(b => b.model));
    const entityAt = new Map(), modelAt = new Map(), pillAt = new Map();
    for (const b of bubbles) {
      const m = ix.M.get(b.model), big = b.r >= 150;
      scene.bubbles.push({ model: b.model, name: m.name, level: m.level, x: b.x, y: b.y, r: b.r, big,
                           role: b.role || (focus ? null : "level") });
      modelAt.set(b.model, { x: b.x, y: b.y });
      for (const reg of interior(ix, b.model).regions) {
        const box = reg.id ? { id: reg.id, model: b.model, label: reg.label, color: reg.color,
                               x: b.x + reg.x * b.r, y: b.y + reg.y * b.r, w: reg.w * b.r, h: reg.h * b.r, labelled: b.r >= 110 } : null;
        if (box) scene.boxes.push(box);
        const addEntity = (eid, x, y, w, h, under) => {
          const e = ix.E.get(eid);
          scene.entities.push({ id: eid, name: e.name, model: b.model, boundary: reg.id, color: reg.color,
                                x, y, w, h, dot: !big, dotR: Math.max(2.5, b.r / 30), under: under || null });
          if (!focus || b.model === focus) entityAt.set(eid, { x, y });
          if (focus && b.model === focus && big) pillAt.set(eid, { x, y, box, center: { x: b.x, y: b.y } });
        };
        for (const it of reg.items) {
          let x = b.x + it.u * b.r, y = b.y + it.v * b.r, cw = it.cw * b.r, ch = it.ch * b.r;
          const owned = it.owned || [];
          if (owned.length) {
            // owner icon in the top part of the cell, its entities stacked beneath it
            const top = y - ch / 2, iconH = ch * (big ? 0.42 : 0.5);
            const rest = ch - iconH, n = owned.length;
            const ph = big ? Math.min(24, rest / n - 4) : 0, pw = big ? Math.min(cw * 0.9, 140) : 0;
            const ux = x, iy = top + iconH / 2 + (big ? 2 : 0);
            owned.forEach((eid, j) => {
              const ey = top + iconH + (j + 0.5) * rest / n;
              const ex = big ? ux : ux + (j - (n - 1) / 2) * Math.max(6, b.r / 12);
              addEntity(eid, ex, big ? ey : top + iconH + rest / 2, pw, Math.max(ph, 0), it.id);
              scene.owned.push({ entity: eid, owner: it.id, from: { x: ux, y: iy }, to: { x: ex, y: big ? ey : top + iconH + rest / 2 } });
            });
            y = iy; ch = iconH + (big ? 16 : 0);
          }
          if (it.kind === "entity") {
            addEntity(it.id, x, y, big ? Math.min(cw * 0.9, 150) : 0, big ? Math.min(28, ch * 0.66) : 0);
          } else if (it.kind === "placeholder") {
            const p = ix.P.get(it.id);
            const r = big ? Math.max(5, Math.min(cw * 0.3, ch * 0.32, ch / 2 - 15)) : Math.max(3, Math.min(cw, ch) * 0.3);
            const sy = big && !owned.length ? Math.min(y - Math.min(7, Math.max(0, ch / 2 - r - 19)), y + ch / 2 - r - 15.5) : y;
            scene.placeholders.push({ id: it.id, name: p.name, model: b.model, rationale: p.rationale, x, y: sy, r, labelled: big, cw });
          } else if (!shown.has(it.id)) {
            // a labelled icon sits a little above the middle of its cell so that its name, drawn
            // underneath, stays inside the cell and off the boundary's bottom edge
            const r = big ? Math.max(5, Math.min(cw * 0.36, ch * 0.36, ch / 2 - 19)) : Math.max(3, Math.min(cw, ch) * 0.3);
            // in a short cell (a box holding many items) the minimum radius leaves no room, so the
            // icon moves up until its name ends inside the cell (SKILL-CHG-001)
            const sy = big && !owned.length ? Math.min(y - Math.min(7, Math.max(0, ch / 2 - r - 19)), y + ch / 2 - r - 15.5) : y;
            const sm = ix.M.get(it.id);
            scene.submodels.push({ model: it.id, name: sm.name, level: sm.level, parent: b.model, x, y: sy, r, labelled: big, cw });
            if (!focus || b.model === focus) modelAt.set(it.id, { x, y: sy });
          }
        }
      }
    }
    const endOf = eid => {
      if (entityAt.has(eid)) return { kind: "entity", key: eid };
      let mid = ix.E.get(eid).model;
      while (mid && !modelAt.has(mid)) mid = ix.M.get(mid).parent;
      return mid ? { kind: "model", key: mid } : null;
    };
    // the bubble an end is drawn in: an entity's own model, a bubble itself, or a submodel icon's parent
    const bubbleOf = end => (end.kind === "entity" ? ix.E.get(end.key).model
      : shown.has(end.key) ? end.key : ix.M.get(end.key).parent);
    const groups = new Map();
    for (const r of ix.data.relationships) {
      if (!r.source_entity || !r.target_entity) continue;
      const a = endOf(r.source_entity), b = endOf(r.target_entity);
      if (!a || !b || (a.kind === b.kind && a.key === b.key)) continue;
      if (a.kind === "model" && b.kind === "model") continue;  // neither end drawn as an entity
      const ends = [a, b].sort((p, q) => (p.kind + p.key < q.kind + q.key ? -1 : 1));
      const key = ends.map(e => e.kind + ":" + e.key).join("|");
      if (!groups.has(key)) {
        const pos = e => (e.kind === "entity" ? entityAt : modelAt).get(e.key);
        groups.set(key, { key, a: ends[0], b: ends[1], from: pos(ends[0]), to: pos(ends[1]),
                          inside: bubbleOf(ends[0]) === bubbleOf(ends[1]), relationships: [] });
      }
      groups.get(key).relationships.push(r.id);
    }
    scene.lines = [...groups.values()];
    const obstacles = scene.boxes.map(x => ({ x: x.x, y: x.y, w: x.w, h: x.h }))
      .concat(scene.entities.filter(e => !e.dot).map(e => ({ x: e.x - e.w / 2, y: e.y - e.h / 2, w: e.w, h: e.h })))
      .concat(scene.placeholders.map(p => ({ x: p.x - p.r, y: p.y - p.r, w: 2 * p.r, h: 2 * p.r })))
      .concat(scene.bubbles.filter(b => b.model !== focus).map(b => ({ x: b.x - b.r, y: b.y - b.r, w: 2 * b.r, h: 2 * b.r + 22 })))
      .concat(scene.bubbles.filter(b => b.big).map(b => {  // a large bubble's title and level
        const tw = b.name.length * 11 + 10;
        return { x: b.x - tw / 2, y: b.y - b.r * 0.78 - 20, w: tw, h: 44 };
      }));
    scene.ghosts = ghostsFor(ix, pillAt, obstacles, view);
    return scene;
  }

  /* Ghost chips (I-7, T08): for a relationship with one entity end in the focused model, a dashed
   * chip named after the other class, just outside the entity's boundary. One chip per entity and
   * class, listing every relationship it stands for. A ghost never highlights a boundary. */
  function ghostsFor(ix, pillAt, obstacles, view) {
    const chips = new Map(), perEntity = new Map();
    for (const r of ix.data.relationships) {
      if (!r.source_entity === !r.target_entity) continue;
      const eid = r.source_entity || r.target_entity, cls = r.source_entity ? r.target_class : r.source_class;
      if (!pillAt.has(eid) || !cls) continue;
      const key = `${eid}|${cls}`;
      if (!chips.has(key)) {
        const home = ix.H.get(`${ix.M.get(ix.E.get(eid).model).process}|${cls}`);
        chips.set(key, { key, entity: eid, cls, name: words(cls), home: home ? ix.M.get(home).name : null, relationships: [] });
        perEntity.set(eid, (perEntity.get(eid) || []).concat(key));
      }
      chips.get(key).relationships.push(r.id);
    }
    const taken = obstacles.slice();
    const outside = (x, y, w, h) => view && (x - w / 2 < 4 || x + w / 2 > view.w - 4 || y - h / 2 < 4 || y + h / 2 > view.h - 30);
    const hits = (x, y, w, h) => outside(x, y, w, h) || taken.some(o => x - w / 2 - 4 < o.x + o.w && x + w / 2 + 4 > o.x &&
                                                 y - h / 2 - 3 < o.y + o.h && y + h / 2 + 3 > o.y);
    for (const [eid, keys] of perEntity) {
      const a = pillAt.get(eid);
      const base = Math.atan2(a.y - a.center.y, a.x - a.center.x);
      keys.forEach((key, i) => {
        const c = chips.get(key), w = c.name.length * 7 + 18, h = 24;
        const want = base + (i - (keys.length - 1) / 2) * 0.5;
        // the nearest free spot outside the entity's boundary: try directions close to the
        // preferred one first, each at growing distances, so chips never cover a box, a pill,
        // a ring or each other
        let spot = null;
        for (let k = 0; k < 25 && !spot; k++) {
          const ang = want + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 0.26;
          const dx = Math.cos(ang), dy = Math.sin(ang);
          let dist = 70;
          if (a.box) {
            const bx = dx > 0 ? (a.box.x + a.box.w - a.x) / dx : dx < 0 ? (a.box.x - a.x) / dx : Infinity;
            const by = dy > 0 ? (a.box.y + a.box.h - a.y) / dy : dy < 0 ? (a.box.y - a.y) / dy : Infinity;
            dist = Math.min(Math.abs(bx), Math.abs(by)) + Math.min(Math.abs(dx) * w / 2 + Math.abs(dy) * h / 2, w / 2) + 14;
          }
          for (let step = 0; step < 14 && !spot; step++, dist += 16) {
            const x = a.x + dx * dist, y = a.y + dy * dist;
            if (!hits(x, y, w, h)) spot = { x, y };
          }
        }
        if (!spot) {  // crowded: fall back to the preferred direction, kept inside the view
          const dx = Math.cos(want), dy = Math.sin(want);
          spot = { x: a.x + dx * 90, y: a.y + dy * 90 };
          if (view) {
            spot.x = Math.min(Math.max(spot.x, w / 2 + 4), view.w - w / 2 - 4);
            spot.y = Math.min(Math.max(spot.y, h / 2 + 4), view.h - h / 2 - 30);
          }
        }
        taken.push({ x: spot.x - w / 2, y: spot.y - h / 2, w, h });
        Object.assign(c, { from: { x: a.x, y: a.y }, x: spot.x, y: spot.y, w, h });
      });
    }
    return [...chips.values()];
  }

  /* Where an entity outside the focused model f is shown (DD-011): the submodel drawn inside f
   * (when it is in a descendant), the ancestor itself, or the branch just below the closest common
   * ancestor. Returns {kind: "entity"|"model", key, inside}. */
  function targetFor(ix, f, eid) {
    const mx = ix.E.get(eid).model;
    if (mx === f) return { kind: "entity", key: eid, inside: true };
    const cf = new Set(ancestors(ix, f)), cx = ancestors(ix, mx), lca = cx.find(m => cf.has(m));
    if (lca === f) return { kind: "model", key: cx[cx.indexOf(f) - 1], inside: true };
    if (lca === mx) return { kind: "model", key: mx, inside: false };
    return { kind: "model", key: cx[cx.indexOf(lca) - 1], inside: false };
  }

  /* The models shown as rings around a focused model, in order: its parent, its siblings, then the
   * branches and ancestors its relationships reach (DD-011). Each is {model, role}. */
  function ringsFor(ix, f) {
    const m = ix.M.get(f), out = [];
    const add = (model, role) => { if (!out.some(r => r.model === model)) out.push({ model, role }); };
    if (m.parent) {
      add(m.parent, "parent");
      for (const s of ix.M.get(m.parent).children) if (s !== f) add(s, "sibling");
    }
    const mine = new Set(m.entities);
    for (const r of ix.data.relationships) {
      if (!r.source_entity || !r.target_entity) continue;
      const a = mine.has(r.source_entity), b = mine.has(r.target_entity);
      if (a === b) continue;
      const t = targetFor(ix, f, a ? r.target_entity : r.source_entity);
      if (!t.inside) add(t.key, ancestors(ix, f).includes(t.key) ? "ancestor" : "branch");
    }
    return out;
  }

  /* Bubble positions with model f focused: f large in the centre, its parent ring at the top, the
   * other rings around it (sides first, straight down last). */
  function focusBubbles(ix, f, width, height) {
    const cx = width / 2, cy = height / 2 + 10;
    const rx = Math.min(width * 0.31 + 120, width / 2 - 60), ry = Math.max(60, height / 2 - 74);
    const R = Math.max(40, Math.min(width * 0.31, height * 0.39, ry - 20));
    const out = [{ model: f, x: cx, y: cy, r: R, role: "focus" }];
    const rings = ringsFor(ix, f), rest = rings.filter(r => r.role !== "parent");
    const parent = rings.find(r => r.role === "parent");
    if (parent) out.push({ model: parent.model, x: cx, y: cy - ry, r: 42, role: "parent" });
    const slots = [0, 180, 38, 142, -38, 218, 68, 112];
    rest.forEach((ring, i) => {
      const a = (i < slots.length ? slots[i] : -90 + (i + 1) * 360 / (rest.length + 1)) * Math.PI / 180;
      out.push({ model: ring.model, x: cx + Math.cos(a) * rx, y: cy + Math.sin(a) * ry, r: 42, role: ring.role });
    });
    return out;
  }

  function focusScene(data, f, width, height) {
    const ix = data.models ? index(data) : data;
    return sceneFor(ix, focusBubbles(ix, f, width, height), f, { w: width, h: height });
  }

  function levelScene(data, level, width, height) {
    const ix = data.models ? index(data) : data;
    return sceneFor(ix, levelBubbles(ix, level, width, height));
  }

  /* Rows of the model tree, in display order: the root first, each model's submodels indented
   * beneath it. `open` is a Set of model ids whose submodels are shown, or null to show all. */
  function treeRows(data, open) {
    const ix = data.models ? index(data) : data;
    const rows = [];
    const add = (mid, depth) => {
      const m = ix.M.get(mid), isOpen = !open || open.has(mid);
      rows.push({ model: mid, name: m.name, level: m.level, depth, entities: m.entities.length,
                  children: m.children.length, open: m.children.length > 0 && isOpen });
      if (isOpen) m.children.forEach(c => add(c, depth + 1));
    };
    ix.data.models.filter(m => !m.parent).forEach(m => add(m.id, 0));
    return rows;
  }

  /* Ids of a model and all its ancestors, the model first. */
  /* {model id: folder} with each model's folder relative to the orgModel ("01", "01/03"), from its diagram path.
   * The Process Navigator names its scenes by the same folders, so the two pages can link to each other. */
  function modelFolders(data) {
    const models = data.models || [...data.M.values()];
    const proc = models.find(m => m.level === 1 && m.diagram);
    const out = {};
    if (!proc) return out;
    const prefix = proc.diagram.split("/").slice(0, -2).join("/");  // <orgModel>/<process>/collaboration.md
    for (const m of models) {
      if (!m.diagram || !m.diagram.startsWith(prefix + "/")) continue;
      out[m.id] = m.diagram.slice(prefix.length + 1).replace(/\/collaboration\.md$/, "");
    }
    return out;
  }

  /* The model whose folder is `folder`, or null. */
  function modelForFolder(data, folder) {
    const folders = modelFolders(data);
    return Object.keys(folders).find(id => folders[id] === folder) || null;
  }

  function ancestors(data, mid) {
    const ix = data.models ? index(data) : data;
    const out = [];
    for (let id = mid; id; id = ix.M.get(id).parent) out.push(id);
    return out;
  }

  const relsOf = (ix, line) => line.relationships.map(id => ix.R.get(id));
  const boxName = (ix, e) => (e.boundary ? ix.B.get(e.boundary).label : null);

  /* What selecting a line highlights (R-014, R-015): the boxes holding the two entities of each
   * relationship on it that crosses a boundary, and a ring or submodel standing for a far end.
   * A line whose relationships all stay inside one box highlights nothing. */
  function highlightFor(ix, line) {
    const boxes = new Set(), models = new Set();
    for (const r of relsOf(ix, line)) {
      if (!r.cross_boundary) continue;
      for (const eid of [r.source_entity, r.target_entity]) {
        const b = ix.E.get(eid).boundary;
        if (b) boxes.add(b);
      }
      for (const end of [line.a, line.b]) if (end.kind === "model") models.add(end.key);
    }
    return { boxes: [...boxes], models: [...models] };
  }

  const relText = (ix, r) => ({
    source: r.source_entity ? ix.E.get(r.source_entity).name : words(r.source_class),
    label: r.label ? String(r.label).replace(/_/g, " ") : "related to",
    target: r.target_entity ? ix.E.get(r.target_entity).name : words(r.target_class),
  });

  /* Relationships in words, each said once: the same relationship stated in several domain models
   * (a parent's and a child's) reads the same and is listed only once. */
  function relTexts(ix, rels) {
    const seen = new Set();
    return rels.map(r => relText(ix, r)).filter(t => {
      const k = `${t.source}\u0000${t.label}\u0000${t.target}`;
      return !seen.has(k) && seen.add(k);
    });
  }

  /* Contents of an entity's card (R-013): its domain-model class attributes and its relationships. */
  function entityCard(ix, eid) {
    const e = ix.E.get(eid);
    return {
      title: e.name,
      boundary: boxName(ix, e),
      model: ix.M.get(e.model).name,
      owner: e.placed_under ? (ix.M.get(e.placed_under) || ix.P.get(e.placed_under)).name : e.owner || null,
      masterData: e.owner === "Organization" && !e.placed_under,
      properties: e.properties.map(p => ({ name: p.name, type: p.type || "", typeLabel: typeWords(p.type) })),
      relationships: relTexts(ix, ix.data.relationships.filter(r => r.source_entity === eid || r.target_entity === eid)),
    };
  }

  /* Contents of a line's card: every relationship on it, and which boxes it highlights. */
  function lineCard(ix, line, focus) {
    const name = end => (end.kind === "entity" ? ix.E.get(end.key).name : ix.M.get(end.key).name);
    const rels = relsOf(ix, line), crossing = new Set();
    for (const r of rels) if (r.cross_boundary) for (const eid of [r.source_entity, r.target_entity]) {
      const e = ix.E.get(eid), b = boxName(ix, e) || "no boundary";
      crossing.add(!focus || e.model === focus ? b : `${b} (in ${ix.M.get(e.model).name})`);
    }
    const first = ix.E.get(rels[0].source_entity);
    return {
      title: `${name(line.a)} ↔ ${name(line.b)}`,
      relationships: relTexts(ix, rels),
      crossing: [...crossing],
      sameBoundary: crossing.size ? null : boxName(ix, first) || "no boundary",
    };
  }

  /* Contents of a ghost chip's card: the related class, where it is defined (when it is), the relationships,
   * and why it has no place. */
  function ghostCard(ix, ghost) {
    return {
      title: ghost.name,
      home: ghost.home || null,
      entity: ix.E.get(ghost.entity).name,
      relationships: relTexts(ix, ghost.relationships.map(id => ix.R.get(id))),
    };
  }

  /* Contents of a planned placeholder's card: the control, where it is, and why it waits. */
  function placeholderCard(ix, pid) {
    const p = ix.P.get(pid);
    return {
      title: p.name,
      boundary: p.boundary ? ix.B.get(p.boundary).label : null,
      model: ix.M.get(p.model).name,
      rationale: p.rationale,
      owned: ix.data.entities.filter(e => e.placed_under === pid).map(e => e.name),
    };
  }

  /* The map data (2.2 shape) a level page draws, from that level's data (level data format 3.0) and the model index
   * (every model's folder, id, name, level, parent and children). Other models become stubs with a name and a place
   * in the tree but no inside, so the focus view draws them as rings; entities at the far end of a relationship are
   * stubs in their own model, so a line to them ends at that model's ring. */
  function levelDocument(level, modelIndex) {
    const byFolder = {};
    for (const m of modelIndex.models) byFolder[m.folder] = m;
    const idOf = folder => (folder === null || folder === undefined || !byFolder[folder] ? null : byFolder[folder].id);
    const own = level.model, childBoxes = own.child_boundaries || {};
    const models = modelIndex.models.map(m => (m.id === own.id ? Object.assign({}, own) : {
      id: m.id, name: m.name, process: m.parent === null ? null : m.id.split("/")[0], level: m.level, parent: idOf(m.parent),
      children: m.children.map(idOf).filter(Boolean), boundary: childBoxes[m.id] || null, diagram: null, domain_model: null,
      boundaries: [], entities: [], placeholders: [], linked_models: [],
    }));
    const far = level.far_entities.map(f => ({ id: f.id, model: f.model, boundary: null, name: f.name, participant: f.id.split("/").pop(),
      class: f.class, class_source: null, properties: [], operations: [], owner: null, placed_under: null, home: null, far: true }));
    const levels = {};
    for (const m of models) (levels[m.level] = levels[m.level] || []).push(m.id);
    return {
      format: "org-model-map", format_version: "2.2", generated_at: "", sources: [], models,
      levels: Object.keys(levels).map(Number).sort((a, b) => a - b).map(l => ({ level: l, models: levels[l] })),
      boundaries: level.boundaries, entities: level.entities.concat(far), relationships: level.relationships,
      placeholders: level.placeholders, class_homes: level.class_homes || [], warnings: level.warnings,
    };
  }

  const api = { levelDocument, modelFolders, modelForFolder, PALETTE, words, typeWords, ghostCard, placeholderCard, index, interior, levelBubbles, sceneFor, levelScene, treeRows, ancestors,
                targetFor, ringsFor, focusBubbles, focusScene, highlightFor, relTexts, entityCard, lineCard };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MapScene = api;
})(typeof window !== "undefined" ? window : globalThis);
