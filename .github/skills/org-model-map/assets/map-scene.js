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
   * An entity that is not drawn is represented by the nearest drawn model that contains it. */
  function sceneFor(ix, bubbles) {
    const scene = { bubbles: [], boxes: [], entities: [], submodels: [], lines: [] };
    const shown = new Set(bubbles.map(b => b.model));
    const entityAt = new Map(), modelAt = new Map();
    for (const b of bubbles) {
      const m = ix.M.get(b.model), big = b.r >= 150;
      scene.bubbles.push({ model: b.model, name: m.name, level: m.level, x: b.x, y: b.y, r: b.r, big });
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
            entityAt.set(it.id, { x, y });
          } else if (!shown.has(it.id)) {
            const r = Math.max(3, Math.min(cw, ch) * (big ? 0.36 : 0.3));
            const sm = ix.M.get(it.id);
            scene.submodels.push({ model: it.id, name: sm.name, level: sm.level, parent: b.model, x, y, r, labelled: big, cw });
            modelAt.set(it.id, { x, y });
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

  const api = { PALETTE, index, interior, levelBubbles, sceneFor, levelScene, treeRows, ancestors };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MapScene = api;
})(typeof window !== "undefined" ? window : globalThis);
