/* Org Model Map — scene layout (pure functions, no DOM).
 *
 * Turns map data (format 2.0, references/map-data-format.md) into a scene: positioned model
 * bubbles, box boundaries, entities, submodel icons and relationship lines. The page renders a
 * scene to SVG; tests check scenes directly with Node.
 *
 * Coordinates are in pixels of a view of the given width and height.
 */
(function (root) {
  "use strict";

  const PALETTE = [["#FFD9E4", "#F08AA8"], ["#CCF3E4", "#53C29A"], ["#D9E6FF", "#6E95E8"],
                   ["#FFF1C4", "#E0B53D"], ["#E9DDFF", "#9A7BE0"], ["#FFE3C7", "#E8995A"]];

  function index(data) {
    return {
      data,
      M: new Map(data.models.map(m => [m.id, m])),
      B: new Map(data.boundaries.map(b => [b.id, b])),
      E: new Map(data.entities.map(e => [e.id, e])),
      R: new Map(data.relationships.map(r => [r.id, r])),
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
    for (const eid of m.entities) (byId.get(ix.E.get(eid).boundary) || outside).items.push({ kind: "entity", id: eid });
    for (const cid of m.children) (byId.get(ix.M.get(cid).boundary) || outside).items.push({ kind: "model", id: cid });
    if (outside.items.length) regions.push(outside);
    const n = Math.max(regions.length, 1), cols = Math.ceil(Math.sqrt(n)), rows = Math.ceil(n / cols);
    const side = 1.44, cw = side / cols, ch = (side * (rows === 1 ? 0.62 : 0.94)) / rows, top = -(ch * rows) / 2 + 0.11;
    regions.forEach((r, i) => {
      const c = i % cols, row = Math.floor(i / cols);
      const inRow = row === rows - 1 ? n - cols * (rows - 1) : cols;
      r.x = -(cw * inRow) / 2 + c * cw + 0.03; r.y = top + row * ch + 0.03; r.w = cw - 0.06; r.h = ch - 0.06;
      const k = Math.max(r.items.length, 1), pillish = r.items.some(x => x.kind === "entity") ? 3 : 1;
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
   * With `focus`, only the focused model's entities, its submodel icons and the rings end lines. */
  function sceneFor(ix, bubbles, focus) {
    const scene = { focus: focus || null, bubbles: [], boxes: [], entities: [], submodels: [], lines: [] };
    const shown = new Set(bubbles.map(b => b.model));
    const entityAt = new Map(), modelAt = new Map();
    for (const b of bubbles) {
      const m = ix.M.get(b.model), big = b.r >= 150;
      scene.bubbles.push({ model: b.model, name: m.name, level: m.level, x: b.x, y: b.y, r: b.r, big,
                           role: b.role || (focus ? null : "level") });
      modelAt.set(b.model, { x: b.x, y: b.y });
      for (const reg of interior(ix, b.model).regions) {
        const box = reg.id ? { id: reg.id, model: b.model, label: reg.label, color: reg.color,
                               x: b.x + reg.x * b.r, y: b.y + reg.y * b.r, w: reg.w * b.r, h: reg.h * b.r, labelled: b.r >= 110 } : null;
        if (box) scene.boxes.push(box);
        for (const it of reg.items) {
          const x = b.x + it.u * b.r, y = b.y + it.v * b.r, cw = it.cw * b.r, ch = it.ch * b.r;
          if (it.kind === "entity") {
            const e = ix.E.get(it.id);
            const w = big ? Math.min(cw * 0.9, 150) : 0, h = big ? Math.min(28, ch * 0.66) : 0;
            scene.entities.push({ id: it.id, name: e.name, model: b.model, boundary: reg.id, color: reg.color,
                                  x, y, w, h, dot: !big, dotR: Math.max(2.5, b.r / 30) });
            if (!focus || b.model === focus) entityAt.set(it.id, { x, y });
          } else if (!shown.has(it.id)) {
            const r = Math.max(3, Math.min(cw, ch) * (big ? 0.36 : 0.3));
            const sm = ix.M.get(it.id);
            scene.submodels.push({ model: it.id, name: sm.name, level: sm.level, parent: b.model, x, y, r, labelled: big, cw });
            if (!focus || b.model === focus) modelAt.set(it.id, { x, y });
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
        groups.set(key, { key, a: ends[0], b: ends[1], from: pos(ends[0]), to: pos(ends[1]), relationships: [] });
      }
      groups.get(key).relationships.push(r.id);
    }
    scene.lines = [...groups.values()];
    return scene;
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
    return sceneFor(ix, focusBubbles(ix, f, width, height), f);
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
    source: r.source_entity ? ix.E.get(r.source_entity).name : r.source_class,
    label: r.label || "related to",
    target: r.target_entity ? ix.E.get(r.target_entity).name : r.target_class,
  });

  /* Contents of an entity's card (R-013): its domain-model class attributes and its relationships. */
  function entityCard(ix, eid) {
    const e = ix.E.get(eid);
    return {
      title: e.name,
      boundary: boxName(ix, e),
      model: ix.M.get(e.model).name,
      properties: e.properties.map(p => ({ name: p.name, type: p.type || "" })),
      relationships: ix.data.relationships.filter(r => r.source_entity === eid || r.target_entity === eid).map(r => relText(ix, r)),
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
      relationships: rels.map(r => relText(ix, r)),
      crossing: [...crossing],
      sameBoundary: crossing.size ? null : boxName(ix, first) || "no boundary",
    };
  }

  const api = { PALETTE, index, interior, levelBubbles, sceneFor, levelScene, treeRows, ancestors,
                targetFor, ringsFor, focusBubbles, focusScene, highlightFor, entityCard, lineCard };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MapScene = api;
})(typeof window !== "undefined" ? window : globalThis);
