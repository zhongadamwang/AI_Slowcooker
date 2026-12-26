/* Org Model Map — scene layout (pure functions, no DOM).
 *
 * Turns map data (format 2.2, references/map-data-format.md; 2.0 and 2.1 are read too) into a scene: positioned
 * model outlines (rounded rectangles), box boundaries, entities, submodel icons, planned placeholders and
 * relationship lines.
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

  /* A model's outline is a rounded rectangle {x, y, w, h} around its centre; `r` (half the shorter side) is its size.
   * A model drawn this large shows its boxes, entities and submodels with their names; smaller, they are dots. */
  const BIG = 260;
  const ITEM = { entity: [160, 30], model: [160, 36], placeholder: [160, 36] };  // a labelled item's width and height
  const GAP_X = 30, GAP_Y = 20;  // room between labelled items, for the lines between them
  const MIN_W = 130;  // a labelled item may narrow to this to make room for another column

  const segHitsRect = (a, b, o) => {  // does segment a-b pass through rectangle o (centre x, y, half sizes hw, hh)?
    let t0 = 0, t1 = 1;
    const dx = b.x - a.x, dy = b.y - a.y;
    for (const [p, q] of [[-dx, a.x - (o.x - o.hw)], [dx, o.x + o.hw - a.x], [-dy, a.y - (o.y - o.hh)], [dy, o.y + o.hh - a.y]]) {
      if (p === 0) { if (q < 0) return false; continue; }
      const t = q / p;
      if (p < 0) t0 = Math.max(t0, t); else t1 = Math.min(t1, t);
      if (t0 > t1) return false;
    }
    return true;
  };
  const segsCross = (a, b, c, d) => {
    const s = (p, q, r) => Math.sign((q.x - p.x) * (r.y - p.y) - (q.y - p.y) * (r.x - p.x));
    return s(a, b, c) * s(a, b, d) < 0 && s(c, d, a) * s(c, d, b) < 0;
  };

  /* Where a line from the centre of rectangle {x, y, w, h} towards point p leaves it. */
  function edgePoint(rect, p) {
    const dx = p.x - rect.x, dy = p.y - rect.y;
    if (!rect.w || !rect.h || (!dx && !dy)) return { x: rect.x, y: rect.y };
    const t = Math.min(dx ? rect.w / 2 / Math.abs(dx) : Infinity, dy ? rect.h / 2 / Math.abs(dy) : Infinity);
    return t >= 1 ? { x: rect.x, y: rect.y } : { x: rect.x + dx * t, y: rect.y + dy * t };
  }

  /* The items of a model's inside: one region per box boundary (plus one for items outside every box), each holding
   * its entities and the submodels drawn in it; an entity placed under its owner goes with the owner's item. */
  function regionsOf(ix, mid) {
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
    return regions;
  }

  /* Pairs of items joined by a relationship, as [item, item] (each pair once), from the entities at its ends. */
  function itemLinks(ix, regions) {
    const itemOf = new Map();
    for (const r of regions) for (const it of r.items) {
      if (it.kind === "entity") itemOf.set(it.id, it);
      for (const eid of it.owned || []) itemOf.set(eid, it);
    }
    const seen = new Set(), out = [];
    for (const rel of ix.data.relationships) {
      const a = itemOf.get(rel.source_entity), b = itemOf.get(rel.target_entity);
      if (!a || !b || a === b) continue;
      const key = [a.id, b.id].sort().join("|");
      if (!seen.has(key) && seen.add(key)) out.push([a, b]);
    }
    return out;
  }

  /* A labelled item's size: an owner's icon with its owned entities stacked beneath it is one taller item. */
  function itemSize(it) {
    const [w, h] = ITEM[it.kind];
    return [w, h + (it.owned && it.owned.length ? it.owned.length * (ITEM.entity[1] + 8) + 8 : 0)];
  }

  /* Labelled items of one region in a grid: the number of columns that fits them, and the cell of each item, chosen so
   * that lines between items are short and do not run through another item or cross each other (a column of
   * entities linked to each other would send every line down the middle). Swaps of two cells are tried until none
   * helps; the result is deterministic. Sets each item's u, v (centre, relative to the model's centre), cw, ch (its
   * cell) and iw, ih (its drawn size). */
  function placeItems(reg, links, others) {
    const k = reg.items.length, mine = new Set(reg.items);
    const inner = links.filter(([a, b]) => mine.has(a) && mine.has(b));
    const outer = links.filter(([a, b]) => mine.has(a) !== mine.has(b)).map(([a, b]) => (mine.has(a) ? [a, b] : [b, a]));
    const W = reg.w - 20, H = reg.h - 26 - 10, x0 = reg.x + 10, y0 = reg.y + 26;
    const sizes = new Map(reg.items.map(it => [it, itemSize(it)]));
    const wMax = Math.max(...[...sizes.values()].map(s => s[0])), hMax = Math.max(...[...sizes.values()].map(s => s[1]));
    const ideal = Math.sqrt(k * (W / (wMax + GAP_X)) / Math.max(H / (hMax + GAP_Y), 0.01));
    let best = null;
    for (let ic = 1; ic <= k; ic++) {
      const ir = Math.ceil(k / ic), fit = Math.min(W / ic / (Math.min(wMax, MIN_W) + GAP_X), H / ir / (hMax + GAP_Y));
      if (best && best.fit >= 1 && fit < 1) continue;  // a grid that fits beats one that does not
      // cells no larger than an item and a lane for lines, so related items stay close; the grid sits in the middle
      const cw = Math.min(W / ic, wMax + 3 * GAP_X), ch = Math.min(H / ir, hMax + 4 * GAP_Y);
      const gx = x0 + (W - cw * ic) / 2, gy = y0 + (H - ch * ir) / 2, cells = [];
      for (let j = 0; j < ic * ir; j++) cells.push({ x: gx + (j % ic + 0.5) * cw, y: gy + (Math.floor(j / ic) + 0.5) * ch });
      const iw = it => Math.min(sizes.get(it)[0], cw - 12), ih = it => Math.min(sizes.get(it)[1], ch - 6);
      const slot = reg.items.map((it, i) => i);  // item i sits in cell slot[i]
      const cost = () => {
        const at = new Map(reg.items.map((it, i) => [it, cells[slot[i]]]));
        const rects = reg.items.map(it => ({ it, x: at.get(it).x, y: at.get(it).y, hw: iw(it) / 2 + 4, hh: ih(it) / 2 + 3 }));
        let c = 0;
        const segs = inner.map(([a, b]) => [at.get(a), at.get(b), a, b]);
        for (const [p, q, a, b] of segs) {
          c += Math.hypot(p.x - q.x, p.y - q.y);
          for (const o of rects) if (o.it !== a && o.it !== b && segHitsRect(p, q, o)) c += 2000;
        }
        for (let i = 0; i < segs.length; i++) for (let j = i + 1; j < segs.length; j++) {
          const [p, q, a, b] = segs[i], [r, s, cc, d] = segs[j];
          if (a !== cc && a !== d && b !== cc && b !== d && segsCross(p, q, r, s)) c += 60;
        }
        for (const [a, b] of outer) {  // towards the region the other end is in
          const o = others.get(b);
          if (o) c += 0.4 * Math.hypot(at.get(a).x - o.x, at.get(a).y - o.y);
        }
        return c;
      };
      let now = cost();
      for (let pass = 0, better = true; better && pass < 12; pass++) {
        better = false;
        for (let a = 0; a < cells.length; a++) for (let b = a + 1; b < cells.length; b++) {
          const ia = slot.indexOf(a), ib = slot.indexOf(b);
          if (ia < 0 && ib < 0) continue;
          if (ia >= 0) slot[ia] = b;
          if (ib >= 0) slot[ib] = a;
          const c = cost();
          if (c < now - 1e-6) { now = c; better = true; } else { if (ia >= 0) slot[ia] = a; if (ib >= 0) slot[ib] = b; }
        }
      }
      const score = now + 40 * Math.abs(ic - ideal);  // with nothing to separate, the grid closest to the region's shape
      if (!best || (fit >= 1 && best.fit < 1) || score < best.score) {
        best = { fit, score, place: reg.items.map((it, i) => ({ it, cell: cells[slot[i]], cw, ch, iw: iw(it), ih: ih(it) })) };
      }
    }
    for (const p of best.place) Object.assign(p.it, { u: p.cell.x, v: p.cell.y, cw: p.cw, ch: p.ch, iw: p.iw, ih: p.ih });
  }

  /* The ring (one of `rings`, by model id) a line from the focused model f to entity `other` ends at, or null. */
  function ringOf(ix, f, other, rings) {
    if (!ix.E.has(other)) return null;
    for (let m = ix.E.get(other).model; m; m = ix.M.get(m).parent) if (rings.has(m)) return m;
    const t = targetFor(ix, f, other);
    return rings.has(t.key) ? t.key : null;
  }

  /* Layout of a model's inside for an outline of w x h: the regions in a grid below the model's title, each with its
   * items. Coordinates are pixels relative to the model's centre. `rings` (optional, {model: {x, y}} relative to the
   * centre) are the rings drawn around it: an entity with a line to one is drawn towards it. Without them, an entity
   * related to an enclosing model's is drawn towards the top, where the parent's ring is. */
  function interior(ix, mid, w, h, big, rings) {
    const near = rings ? Object.keys(rings).sort().map(m => `${m}@${Math.round(rings[m].x)},${Math.round(rings[m].y)}`).join(";") : "";
    const key = `${mid}|${Math.round(w)}|${Math.round(h)}|${big ? 1 : 0}|${near}`;
    if (ix.interiors.has(key)) return ix.interiors.get(key);
    const regions = regionsOf(ix, mid);
    const head = big ? 60 : 24, pad = big ? 18 : 6, gap = big ? 16 : 5;
    const W = w - 2 * pad, H = h - head - pad, left = -w / 2 + pad, top = -h / 2 + head;
    const n = Math.max(regions.length, 1);
    const cols = n <= 3 ? n : Math.min(n, Math.max(2, Math.round(Math.sqrt(n * W / Math.max(H, 1) / 1.4))));
    const rows = Math.ceil(n / cols);
    // one row of regions shares the width by what each holds (a labelled entity takes more room than an icon), so a
    // box of many entities beside a few sub-models is not squeezed into half; several rows keep equal cells
    const weight = r => Math.max(1, r.items.reduce((s, it) => s + (it.kind === "entity" || (it.owned && it.owned.length) ? 1.6 : 1), 0));
    const total = regions.reduce((s, r) => s + weight(r), 0);
    const clamped = regions.map(r => Math.min(Math.max(W * weight(r) / total, W * 0.22), W * 0.78));
    const widths = clamped.map(x => x * W / clamped.reduce((s, y) => s + y, 0));  // back to the full width
    let x = left;
    regions.forEach((r, i) => {
      const c = i % cols, row = Math.floor(i / cols), inRow = row === rows - 1 ? n - cols * (rows - 1) : cols;
      const cw = W / inRow, ch = H / rows;
      r.x = left + c * cw + gap / 2; r.y = top + row * ch + gap / 2; r.w = cw - gap; r.h = ch - gap;
      if (rows === 1 && n > 1) { r.x = x + gap / 2; r.w = widths[i] - gap; x += widths[i]; }
    });
    if (big) {
      const links = itemLinks(ix, regions), centre = new Map();
      for (const r of regions) for (const it of r.items) centre.set(it, { x: r.x + r.w / 2, y: r.y + r.h / 2 });
      const want = new Set(Object.keys(rings || {})), above = new Set(ancestors(ix, mid).slice(1)), pseudo = new Map();
      const toward = (it, name, at) => {  // a link from an item to a point outside the model
        if (!pseudo.has(name)) { pseudo.set(name, { id: "\u0000" + name }); centre.set(pseudo.get(name), at); }
        const p = pseudo.get(name);
        if (!links.some(([a, b]) => a === it && b === p)) links.push([it, p]);
      };
      const inside = new Set(regions.flatMap(r => r.items.flatMap(it => (it.kind === "entity" ? [it.id] : []).concat(it.owned || []))));
      for (const r of regions) for (const it of r.items) for (const eid of it.kind === "entity" ? [it.id] : it.owned || []) {
        for (const rel of ix.data.relationships) {
          const other = rel.source_entity === eid ? rel.target_entity : rel.target_entity === eid ? rel.source_entity : null;
          if (!other || inside.has(other) || !ix.E.has(other)) continue;
          if (rings) {
            const ring = ringOf(ix, mid, other, want);
            if (ring) toward(it, ring, rings[ring]);
          } else if (above.has(ix.E.get(other).model)) {
            toward(it, "up", { x: 0, y: -h / 2 - 60 });
          }
        }
      }
      for (const r of regions) if (r.items.length) placeItems(r, links, centre);
    } else {
      for (const r of regions) {  // dots, in a grid of the region's shape
        const k = Math.max(r.items.length, 1), ic = Math.min(k, Math.max(1, Math.round(Math.sqrt(k * r.w / Math.max(r.h, 1))))),
              ir = Math.ceil(k / ic), y0 = r.y + 4, ih = r.h - 4;
        r.items.forEach((it, j) => {
          Object.assign(it, { u: r.x + (j % ic + 0.5) * r.w / ic, v: y0 + (Math.floor(j / ic) + 0.5) * ih / ir, cw: r.w / ic, ch: ih / ir });
          it.iw = it.ih = Math.max(4, Math.min(it.cw, it.ch) * 0.5);
        });
      }
    }
    const out = { regions };
    if (ix.interiors.size > 300) ix.interiors.clear();
    ix.interiors.set(key, out);
    return out;
  }

  /* Outlines of one level's overview: every model at that level, in a grid. */
  function levelBubbles(ix, level, width, height) {
    const lv = ix.data.levels.find(l => l.level === level);
    const ids = lv ? lv.models : [];
    const n = ids.length, cols = Math.min(Math.max(n, 1), 3), rows = Math.ceil(n / cols), gap = 22;
    const cw = (width - 32 - (cols - 1) * gap) / cols, ch = (height - 40 - 30 - (rows - 1) * gap) / rows;
    const w = Math.max(40, Math.min(cw, ch * 1.9)), h = Math.max(40, Math.min(ch, cw * 1.1));
    return ids.map((id, i) => {
      const c = i % cols, row = Math.floor(i / cols), inRow = row === rows - 1 ? n - cols * (rows - 1) : cols;
      return { model: id, x: width / 2 + (c - (inRow - 1) / 2) * (cw + gap), y: 40 + (height - 70) / 2 + (row - (rows - 1) / 2) * (ch + gap),
               w, h, r: Math.min(w, h) / 2 };
    });
  }

  /* Draw the given outlines: boxes, entities and submodel icons inside each, then the lines.
   * Lines follow DD-011: one line per pair of drawn ends, listing every relationship it stands for.
   * An entity that is not drawn is represented by the nearest drawn model that contains it.
   * A line is `inside` when both its ends are drawn in the same outline (the focused model and the
   * submodels under it); a line to another outline is not. A line runs between the edges of its ends.
   * With `focus`, only the focused model's inside is drawn; the rings around it show their names.
   * `view` ({w, h}, optional) keeps ghost chips inside the view. */
  function sceneFor(ix, bubbles, focus, view) {
    const scene = { focus: focus || null, bubbles: [], boxes: [], entities: [], submodels: [], placeholders: [], owned: [],
                    lines: [], ghosts: [] };
    const shown = new Set(bubbles.map(b => b.model));
    const entityAt = new Map(), modelAt = new Map(), pillAt = new Map();
    for (const b of bubbles) {
      const m = ix.M.get(b.model), big = Math.min(b.w, b.h) >= BIG;
      scene.bubbles.push({ model: b.model, name: m.name, level: m.level, x: b.x, y: b.y, w: b.w, h: b.h, r: Math.min(b.w, b.h) / 2, big,
                           role: b.role || (focus ? null : "level") });
      modelAt.set(b.model, { x: b.x, y: b.y, w: b.w, h: b.h });
      if ((focus && b.model !== focus) || b.w < 30 || b.h < 30) continue;  // a ring shows its name only
      const rings = focus && big ? Object.fromEntries(bubbles.filter(o => o.model !== focus).map(o => [o.model, { x: o.x - b.x, y: o.y - b.y }]))
        : undefined;
      for (const reg of interior(ix, b.model, b.w, b.h, big, rings).regions) {
        const box = reg.id ? { id: reg.id, model: b.model, label: reg.label, color: reg.color,
                               x: b.x + reg.x, y: b.y + reg.y, w: reg.w, h: reg.h, labelled: big } : null;
        if (box) scene.boxes.push(box);
        const addEntity = (eid, x, y, w, h, under) => {
          const e = ix.E.get(eid);
          scene.entities.push({ id: eid, name: e.name, model: b.model, boundary: reg.id, color: reg.color,
                                x, y, w, h, dot: !big, dotR: Math.max(2.5, Math.min(b.w, b.h) / 60), under: under || null });
          if (!focus || b.model === focus) entityAt.set(eid, { x, y, w, h });
          if (focus && b.model === focus && big) pillAt.set(eid, { x, y, w, h, box, center: { x: b.x, y: b.y } });
        };
        for (const it of reg.items) {
          const x = b.x + it.u;
          let y = b.y + it.v, ih = it.ih;
          const owned = it.owned || [];
          if (owned.length) {
            // owner icon at the top of the item, its entities stacked beneath it
            const top = y - it.ih / 2, oh = big ? ITEM[it.kind][1] : it.ih * 0.5, rest = it.ih - oh, n = owned.length;
            const iy = top + oh / 2;
            owned.forEach((eid, j) => {
              const ey = big ? top + oh + 8 + (j + 0.5) * (rest - 8) / n : top + oh + rest / 2;
              const ex = big ? x : x + (j - (n - 1) / 2) * Math.max(6, it.iw / 3);
              addEntity(eid, ex, ey, big ? it.iw : 0, big ? Math.min(ITEM.entity[1], (rest - 8) / n - 8) : 0, it.id);
              scene.owned.push({ entity: eid, owner: it.id, from: { x, y: iy }, to: { x: ex, y: ey } });
            });
            y = iy; ih = oh;
          }
          if (it.kind === "entity") {
            addEntity(it.id, x, y, big ? it.iw : 0, big ? it.ih : 0);
          } else if (it.kind === "placeholder") {
            const p = ix.P.get(it.id);
            scene.placeholders.push({ id: it.id, name: p.name, model: b.model, rationale: p.rationale, x, y, w: it.iw, h: ih, r: ih / 2,
                                      labelled: big, cw: it.cw });
          } else if (!shown.has(it.id)) {
            const sm = ix.M.get(it.id);
            scene.submodels.push({ model: it.id, name: sm.name, level: sm.level, parent: b.model, x, y, w: it.iw, h: ih, r: ih / 2,
                                   labelled: big, cw: it.cw });
            if (!focus || b.model === focus) modelAt.set(it.id, { x, y, w: it.iw, h: ih });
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
    // the outline an end is drawn in: an entity's own model, an outline itself, or a submodel icon's parent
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
        const ra = pos(ends[0]), rb = pos(ends[1]);
        groups.set(key, { key, a: ends[0], b: ends[1], from: edgePoint(ra, rb), to: edgePoint(rb, ra),
                          inside: bubbleOf(ends[0]) === bubbleOf(ends[1]), relationships: [] });
      }
      groups.get(key).relationships.push(r.id);
    }
    scene.lines = [...groups.values()];
    const rectOf = o => ({ x: o.x - o.w / 2, y: o.y - o.h / 2, w: o.w, h: o.h });
    const obstacles = scene.boxes.map(x => ({ x: x.x, y: x.y, w: x.w, h: x.h }))
      .concat(scene.entities.filter(e => !e.dot).map(rectOf))
      .concat(scene.placeholders.map(rectOf), scene.submodels.map(rectOf))
      .concat(scene.bubbles.filter(b => b.model !== focus).map(rectOf))
      .concat(scene.bubbles.filter(b => b.big).map(b => {  // a large outline's title and level
        const tw = b.name.length * 11 + 10;
        return { x: b.x - tw / 2, y: b.y - b.h / 2 + 8, w: tw, h: 46 };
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

  /* For each ring, the average place (relative to the focused model's centre) of the focused model's entities its
   * lines start from, with the focused model drawn as `outline`; a ring with no line has none. */
  function ringAnchors(ix, f, rings, outline) {
    const out = new Map(), big = Math.min(outline.w, outline.h) >= BIG;
    if (!big || !rings.length) return out;
    const pos = new Map();
    for (const reg of interior(ix, f, outline.w, outline.h, big).regions) for (const it of reg.items) {
      if (it.kind === "entity") pos.set(it.id, { x: it.u, y: it.v });
      for (const eid of it.owned || []) pos.set(eid, { x: it.u, y: it.v });
    }
    const want = new Set(rings.map(r => r.model)), sums = new Map();
    for (const r of ix.data.relationships) {
      if (!r.source_entity || !r.target_entity) continue;
      for (const [mine, other] of [[r.source_entity, r.target_entity], [r.target_entity, r.source_entity]]) {
        if (!pos.has(mine) || pos.has(other)) continue;
        const ring = ringOf(ix, f, other, want);
        if (!ring) continue;
        const s = sums.get(ring) || { x: 0, y: 0, n: 0 };
        s.x += pos.get(mine).x; s.y += pos.get(mine).y; s.n += 1;
        sums.set(ring, s);
      }
    }
    for (const [ring, s] of sums) out.set(ring, { x: s.x / s.n, y: s.y / s.n });
    return out;
  }

  /* Outlines with model f focused: f a large rounded rectangle filling the view, its parent ring above it, the other
   * rings in a column on each side, beside the entities their lines start from, and below it when the sides are full. A ring is a small rounded
   * rectangle holding its name. */
  function focusBubbles(ix, f, width, height) {
    const rings = ringsFor(ix, f), parent = rings.find(r => r.role === "parent"), rest = rings.filter(r => r.role !== "parent");
    const RW = Math.max(110, Math.min(170, width * 0.15)), RH = 40, M = 14, G = 12;
    const top = 34 + (parent ? RH + 16 : 0);
    let bottom = height - 40;
    const fits = b => Math.max(1, Math.floor((b - top + G) / (RH + G)));
    let per = fits(bottom), under;
    if (rest.length > 2 * per) {  // the sides are full: a row along the bottom
      bottom -= RH + 16;
      per = fits(bottom);
    }
    const inset = rest.length ? M + RW + 22 : M;
    const out = [{ model: f, x: width / 2, y: (top + bottom) / 2, w: width - 2 * inset, h: bottom - top, role: "focus" }];
    // each ring goes on the side, and at the height, of the entities its lines start from, so lines run short and
    // straight; rings with no line keep the remaining places
    const at = ringAnchors(ix, f, rest, out[0]);
    const order = rest.slice().sort((p, q) => (at.get(p.model) ? at.get(p.model).x : 0) - (at.get(q.model) ? at.get(q.model).x : 0));
    const nRight = Math.min(per, Math.ceil(Math.min(rest.length, 2 * per) / 2));
    const byY = list => list.sort((p, q) => (at.get(p.model) ? at.get(p.model).y : 0) - (at.get(q.model) ? at.get(q.model).y : 0));
    const right = byY(order.slice(Math.max(0, order.length - nRight)));
    const remaining = byY(order.slice(0, Math.max(0, order.length - nRight)));
    const left = remaining.slice(0, per);
    under = remaining.slice(per);
    if (parent) out.push({ model: parent.model, x: width / 2, y: 34 + RH / 2, w: Math.min(RW + 60, width - 2 * M), h: RH, role: "parent" });
    const column = (list, x) => list.forEach((ring, j) => {
      const step = Math.min(RH + 40, (bottom - top) / list.length);
      out.push({ model: ring.model, x, y: (top + bottom) / 2 + (j - (list.length - 1) / 2) * step, w: RW, h: RH, role: ring.role });
    });
    column(right, width - M - RW / 2);
    column(left, M + RW / 2);
    const uw = Math.min(RW, (width - 2 * M) / Math.max(under.length, 1) - G);
    under.forEach((ring, j) => out.push({ model: ring.model, x: width / 2 + (j - (under.length - 1) / 2) * (uw + G),
                                          y: bottom + 16 + RH / 2, w: uw, h: RH, role: ring.role }));
    for (const b of out) b.r = Math.min(b.w, b.h) / 2;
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

  const api = { edgePoint, levelDocument, modelFolders, modelForFolder, PALETTE, words, typeWords, ghostCard, placeholderCard, index, interior, levelBubbles, sceneFor, levelScene, treeRows, ancestors,
                targetFor, ringsFor, focusBubbles, focusScene, highlightFor, relTexts, entityCard, lineCard };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MapScene = api;
})(typeof window !== "undefined" ? window : globalThis);
