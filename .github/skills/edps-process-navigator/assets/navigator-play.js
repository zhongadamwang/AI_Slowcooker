/* Process Navigator — playback (pure functions, no DOM).
 *
 * A scene is played as a list of frames: one per message on the path being played, and a choice frame where an
 * alt or opt block begins. The path follows the viewer's choices, or the defaults: an alt takes its last branch
 * (the else branch), an opt or break is played, a par or critical plays every branch in turn, and a loop plays
 * once with a badge. What the stage shows at a frame depends only on the scene, the choices and the frame, so
 * going back shows exactly what was shown before. Tested with Node.
 */
(function (root) {
  "use strict";

  const SKIP = -1;  // the choice that skips an opt or break

  function blockIndex(scene) {
    const out = {};
    for (const b of scene.blocks) out[b.id] = b;
    return out;
  }

  /* [[block, branch], ...] from the step's innermost block out to the top. */
  function chain(scene, step, blocks) {
    const out = [];
    let id = step.block, branch = step.branch;
    while (id) {
      out.push([blocks[id], branch]);
      branch = blocks[id].parent_branch;
      id = blocks[id].parent;
    }
    return out;
  }

  function asksChoice(block) {
    return block.kind === "alt" || block.kind === "opt" || block.kind === "break";
  }

  /* The choices taken when the viewer does not pick: {block id: branch index}. */
  function defaults(scene) {
    const out = {};
    for (const b of scene.blocks) {
      if (b.kind === "alt") {
        let k = b.branches.length - 1;
        while (k > 0 && b.branches[k].first === null) k--;
        out[b.id] = k;
      } else if (asksChoice(b)) {
        out[b.id] = 0;
      }
    }
    return out;
  }

  function onPath(links, choices) {
    return links.every(([b, branch]) => !asksChoice(b) || choices[b.id] === branch);
  }

  /* The frames for these choices: {type: "choice", block} or {type: "step", n}, in playing order. */
  function frames(scene, choices) {
    const blocks = blockIndex(scene);
    const chosen = Object.assign(defaults(scene), choices || {});
    const out = [], asked = new Set();
    for (const step of scene.steps) {
      const links = chain(scene, step, blocks);
      // a choice frame where each enclosing block that asks begins, outermost first, if the path reaches it
      for (let i = links.length - 1; i >= 0; i--) {
        const [b] = links[i];
        if (!asksChoice(b) || asked.has(b.id)) continue;
        if (!onPath(links.slice(i + 1), chosen)) break;
        asked.add(b.id);
        out.push({ type: "choice", block: b.id });
      }
      if (onPath(links, chosen)) out.push({ type: "step", n: step.n });
    }
    return out;
  }

  /* Choices that put step n on the path. */
  function choicesFor(scene, n) {
    const blocks = blockIndex(scene);
    const out = {};
    for (const [b, branch] of chain(scene, scene.steps[n], blocks)) if (asksChoice(b)) out[b.id] = branch;
    return out;
  }

  /* The options a choice frame offers: [{branch, label, steps, default}] (opt and break add Skip). */
  function options(scene, blockId, choices) {
    const b = blockIndex(scene)[blockId];
    const chosen = Object.assign(defaults(scene), choices || {});
    const count = br => br.first === null ? 0 : br.last - br.first + 1;
    const out = b.branches.map((br, k) => ({ branch: k, label: br.label || (k ? "Otherwise" : "Yes"), steps: count(br) }));
    if (b.kind === "alt") return out.map(o => Object.assign(o, { chosen: chosen[b.id] === o.branch }));
    return [Object.assign(out[0], { label: `${out[0].label}: play it`, chosen: chosen[b.id] !== SKIP }),
            { branch: SKIP, label: "Skip", steps: 0, chosen: chosen[b.id] === SKIP }];
  }

  const VERB = { in: "takes this from", out: "puts this into", reply: "answers", request: "asks", async: "tells" };

  /* What the stage and caption show at frame i. */
  function view(scene, choices, i) {
    const fs = frames(scene, choices);
    const blocks = blockIndex(scene);
    const byId = {};
    for (const p of scene.participants) byId[p.id] = p;
    const frame = fs[i];
    const played = new Set(fs.slice(0, i + 1).filter(f => f.type === "step").map(f => f.n));
    const written = [];
    for (const n of played) {
      for (const it of scene.steps[n].items) if (it.role === "out" && !written.includes(it.entity)) written.push(it.entity);
    }
    const base = { index: i, count: fs.length, frame, written, loops: [], stepNumber: fs.slice(0, i + 1).filter(f => f.type === "step").length,
                   steps: fs.filter(f => f.type === "step").length };
    if (!frame) return Object.assign(base, { kind: "none" });
    if (frame.type === "choice") {
      const b = blocks[frame.block];
      const outer = b.parent ? chain(scene, { block: b.parent, branch: b.parent_branch }, blocks) : [];
      return Object.assign(base, {
        kind: "choice", block: b.id, blockKind: b.kind, options: options(scene, b.id, choices),
        question: b.kind === "alt" ? "Which way does it go?" : (b.branches[0].label || "Optional steps"),
        loops: outer.filter(([x]) => x.kind === "loop").map(([x]) => x.branches[0].label || "repeats"),
      });
    }
    const step = scene.steps[frame.n];
    const links = chain(scene, step, blocks);
    const items = step.items.filter(it => it.role !== "carry" || played.has(it.written_at));
    const role = items.length && items[0].role !== "carry" ? items[0].role : null;
    const kind = role || (step.kind === "reply" ? "reply" : step.kind === "async" ? "async" : "request");
    const name = id => byId[id].label;
    return Object.assign(base, {
      kind, step: step.n, from: step.from, to: step.to, text: step.text, reply: step.kind === "reply", items,
      // the arrow shows where the item travels: out of the entity on an input
      travel: role === "in" ? [step.to, step.from] : [step.from, step.to],
      who: `${name(step.from)} ${VERB[kind]} ${name(step.to)}`,
      loops: links.filter(([b]) => b.kind === "loop").map(([b]) => b.branches[0].label || "repeats"),
    });
  }

  /* How long a frame stays when the scene plays by itself, in milliseconds: long enough to read the caption. */
  const BASE_DWELL = { step: 2400, choice: 3000, none: 0 };
  const TRAVEL = 700;  // the item's travel along its arrow at 1x
  function dwell(v, speed) {
    const s = speed > 0 ? speed : 1;
    const words = v.kind === "choice" ? 0 : String(v.text || "").split(/\s+/).length;
    const base = v.kind === "choice" ? BASE_DWELL.choice : v.kind === "none" ? 0 : BASE_DWELL.step + Math.max(0, words - 6) * 120;
    return Math.round((base + (v.kind === "choice" || v.kind === "none" ? 0 : TRAVEL)) / s);
  }

  /* The point at t (0..1) on a quadratic arc {x1, y1, cx, cy, x2, y2}. */
  function pointOn(arc, t) {
    const u = 1 - t;
    return { x: u * u * arc.x1 + 2 * u * t * arc.cx + t * t * arc.x2, y: u * u * arc.y1 + 2 * u * t * arc.cy + t * t * arc.y2 };
  }

  const api = { SKIP, TRAVEL, defaults, frames, choicesFor, options, view, dwell, pointOn };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorPlay = api;
})(typeof window !== "undefined" ? window : globalThis);
