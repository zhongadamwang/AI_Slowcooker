/* Process Navigator — stage layout (pure functions, no DOM).
 *
 * Places a scene's participants in lanes, in declaration order: participants outside every box stand in the
 * open, each box is a room around its lanes, and rooms stand side by side. Every lane has the same width;
 * figures scale to it, so no two figures overlap. When the lanes would be too narrow for figures at 60 %, the
 * stage grows wider than its view and scrolls. Tested with Node.
 *
 * Coordinates are stage units; the page draws them in an SVG whose viewBox is 0 0 width height.
 */
(function (root) {
  "use strict";

  const VIEW_WIDTH = 1200;
  const HEIGHT = 460;
  const FLOOR = 330;
  const MARGIN = 16;
  const ROOM_GAP = 16;        // between two rooms, and between the open and a room
  const ROOM_PAD = 8;         // between a room's wall and its outer lanes
  const MAX_LANE = 120;       // few participants do not spread across the whole stage
  const FIGURE_WIDTH = 96;    // the widest a figure may be at full size (figure-set contract)
  const FIGURE_GAP = 4;
  const MIN_SCALE = 0.6;
  const MIN_LANE = FIGURE_WIDTH * MIN_SCALE + FIGURE_GAP;

  /* Runs of consecutive participants: {box: label or null, ids: [...]}. */
  function groups(scene) {
    const out = [];
    for (const p of scene.participants) {
      const last = out[out.length - 1];
      if (last && last.box === p.box) last.ids.push(p.id);
      else out.push({ box: p.box, ids: [p.id] });
    }
    return out;
  }

  function layout(scene) {
    const gs = groups(scene);
    const n = scene.participants.length;
    const gaps = Math.max(0, gs.length - 1) * ROOM_GAP;
    const pads = gs.filter(g => g.box).length * 2 * ROOM_PAD;
    const usable = VIEW_WIDTH - 2 * MARGIN - gaps - pads;
    const lane = n ? Math.min(MAX_LANE, Math.max(MIN_LANE, usable / n)) : MAX_LANE;
    const content = n * lane + gaps + pads;
    const width = Math.max(VIEW_WIDTH, content + 2 * MARGIN);
    const scale = Math.min(1, (lane - FIGURE_GAP) / FIGURE_WIDTH);
    const crowded = lane < 85;

    const lanes = [], rooms = [];
    let x = (width - content) / 2;
    gs.forEach((g, i) => {
      if (i) x += ROOM_GAP;
      const start = x;
      if (g.box) x += ROOM_PAD;
      for (const id of g.ids) {
        lanes.push({ id, x: x + lane / 2, width: lane, row: lanes.length % 2 && crowded ? 1 : 0 });
        x += lane;
      }
      if (g.box) {
        x += ROOM_PAD;
        rooms.push({ label: g.box, x: start, width: x - start });
      }
    });
    return {
      width, height: HEIGHT, floor: FLOOR, lane, scale, scrolls: width > VIEW_WIDTH,
      fontSize: crowded ? 12 : 14, lineHeight: crowded ? 15 : 17, stagger: crowded,
      lanes, rooms,
    };
  }

  /* A label split into at most two lines of about `chars` characters, at a space nearest the middle. */
  function wrap(label, chars) {
    const words = String(label).split(" ");
    if (label.length <= chars || words.length === 1) return [label];
    let best = 1, diff = Infinity;
    for (let k = 1; k < words.length; k++) {
      const d = Math.abs(words.slice(0, k).join(" ").length - words.slice(k).join(" ").length);
      if (d < diff) { diff = d; best = k; }
    }
    return [words.slice(0, best).join(" "), words.slice(best).join(" ")];
  }

  /* The y of a participant's first name line: below the floor, a further two lines down on staggered lanes. */
  function labelY(stage, laneInfo) {
    return stage.floor + 30 + laneInfo.row * stage.lineHeight * 2.2;
  }

  const api = { VIEW_WIDTH, HEIGHT, FLOOR, FIGURE_WIDTH, MIN_SCALE, MIN_LANE, groups, layout, wrap, labelY };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorStage = api;
})(typeof window !== "undefined" ? window : globalThis);
