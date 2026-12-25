/* Process Navigator — figure and icon set (pure functions, no DOM).
 *
 * Flat, side-on SVG drawings, returned as markup strings so the page can place them and tests can check them
 * with Node. Colours are CSS custom properties with a fallback, so a figure follows the page's light or dark
 * tokens and still renders on its own.
 *
 * Figures are drawn upward from (0, 0), the point where they stand on the floor: about 120 units tall and at
 * most 96 wide. Item icons are drawn around (0, 0) in a 24-unit square; badges are 36 units across.
 */
(function (root) {
  "use strict";

  const C = {
    actor: "var(--actor, #FF8FA3)", team: "var(--team, #FFB86B)", desk: "var(--desk, #6FC3F7)",
    worker: "var(--worker, #8E9BFF)", entity: "var(--entity, #7FD6A8)", skin: "var(--skin, #FFD9B8)",
    dark: "var(--dark, #3A3F63)", glass: "var(--glass, #DFF3FF)", paper: "var(--paper, #FFFFFF)",
    panel: "var(--panel, #FFFFFF)", onDeliv: "var(--on-deliv, #FFFFFF)", input: "var(--input, #23875A)", deliv: "var(--deliv, #C2561C)",
    ink: "var(--ink, #2B2F4A)",
  };

  /* Participant kinds: the stereotype, with actors split by role (person or the parent process calling down). */
  const FIGURE_KINDS = ["person", "team", "boundary", "control", "entity"];

  /* Item icon kinds, and the words in an entity's name that choose each, tried in this order. */
  const ICON_RULES = [
    ["page", /\b(page|mockup|layout|screen flow)\b/i],
    ["report", /\b(report|analysis)\b/i],
    ["list", /\b(task|tasks|schedule|estimate|breakdown|inventory|registry|requirements|backlog|checklist)\b/i],
    ["ticket", /\b(issue|ticket|feedback|change|request)\b/i],
    ["folder", /\b(folder|record|state|metadata|index|archive)\b/i],
    ["skill", /\b(skill|tool|toolkit)\b/i],
    ["document", /\b(plan|proposal|spec|script|document)\b/i],
    ["diagram", /\b(model|diagram|flow|concepts|alignment|map)\b/i],
  ];
  const ICON_KINDS = ["document", "report", "list", "diagram", "page", "folder", "skill", "ticket"];

  function iconKind(name) {
    const n = String(name || "");
    for (const [kind, re] of ICON_RULES) if (re.test(n)) return kind;
    return "document";
  }

  const r = (x, y, w, h, rx, fill, extra) =>
    `<rect x="${x}" y="${y}" width="${w}" height="${h}"${rx ? ` rx="${rx}"` : ""} fill="${fill}"${extra || ""}/>`;
  const circle = (cx, cy, rad, fill, extra) => `<circle cx="${cx}" cy="${cy}" r="${rad}" fill="${fill}"${extra || ""}/>`;
  const path = (d, fill, extra) => `<path d="${d}" fill="${fill}"${extra || ""}/>`;
  const stroke = (w) => ` stroke="${C.dark}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const g = (transform, body) => `<g transform="${transform}">${body}</g>`;

  function gear(cx, cy, rad, fill, hole) {
    let teeth = "";
    for (let a = 0; a < 8; a++) teeth += r(-2.2, -rad - 3.5, 4.4, 6, 1, fill, ` transform="rotate(${a * 45})"`);
    return g(`translate(${cx} ${cy})`, teeth + circle(0, 0, rad, fill) + circle(0, 0, rad / 2.4, hole));
  }

  /* --- Figures ------------------------------------------------------------------------------------------ */

  function personBody(shirt) {
    return r(-12, -38, 9, 38, 4, C.dark) + r(3, -38, 9, 38, 4, C.dark) +
      r(-29, -70, 9, 32, 4.5, shirt) + r(20, -70, 9, 32, 4.5, shirt) +
      circle(-24.5, -37, 4.5, C.skin) + circle(24.5, -37, 4.5, C.skin) +
      path("M-21 -32 Q-23 -76 0 -76 Q23 -76 21 -32 Z", shirt) +
      r(-3, -76, 6, 10, 2, C.skin) +
      circle(0, -90, 15, C.skin) +
      circle(-5, -91, 1.8, C.dark) + circle(5, -91, 1.8, C.dark) +
      path("M-4 -84 Q0 -81 4 -84", "none", ` stroke="${C.dark}" stroke-width="1.8" stroke-linecap="round"`);
  }

  const FIGURES = {
    person() {
      return personBody(C.actor) +
        path("M-15 -92 Q-15 -108 0 -108 Q15 -108 15 -92 Q8 -99 -15 -92 Z", C.dark);
    },
    team() {
      let body = r(-40, -94, 80, 94, 6, C.team) + path("M-46 -92 L0 -122 L46 -92 Z", C.dark) +
        r(-14, -116, 28, 10, 3, C.paper) + r(-10, -112.5, 20, 3, 1.5, C.dark);
      [-22, 0, 22].forEach(x => {
        body += r(x - 9, -82, 18, 22, 3, C.glass) + circle(x, -72, 5, C.skin) + r(x - 6.5, -66, 13, 6, 2.5, C.dark);
      });
      return body + r(-11, -36, 22, 36, 3, C.dark) + circle(6, -18, 1.8, C.team) + r(-40, -48, 80, 5, 0, C.dark, ' opacity=".25"');
    },
    boundary() {
      return r(-28, -96, 56, 38, 6, C.dark) + r(-24, -92, 48, 30, 4, C.glass) +
        path("M-12 -86 h22 a4 4 0 0 1 4 4 v8 a4 4 0 0 1 -4 4 h-12 l-7 6 v-6 h-3 a4 4 0 0 1 -4 -4 v-8 a4 4 0 0 1 4 -4 Z", C.desk) +
        circle(-5, -78, 1.6, C.paper) + circle(0, -78, 1.6, C.paper) + circle(5, -78, 1.6, C.paper) +
        r(-4, -58, 8, 12, 0, C.dark) + r(-14, -48, 28, 4, 2, C.dark) +
        r(-46, -44, 92, 10, 4, C.dark) + r(-42, -34, 84, 34, 3, C.desk) +
        r(-30, -26, 24, 4, 2, C.paper, ' opacity=".6"');
    },
    control() {
      return personBody(C.worker) +
        path("M-17 -94 Q-16 -114 0 -114 Q16 -114 17 -94 Z", C.team) + r(-22, -97, 44, 6, 3, C.team) +
        r(-38, -42, 76, 9, 3, C.dark) + r(-34, -33, 6, 33, 0, C.dark) + r(28, -33, 6, 33, 0, C.dark) +
        gear(0, -57, 7.5, C.paper, C.worker);
    },
    entity(icon) {
      let body = r(-27, -80, 54, 80, 5, C.entity);
      [-75, -50, -25].forEach(y => {
        body += r(-22, y, 44, 21, 3, C.paper, ' opacity=".35"') + r(-7, y + 8.5, 14, 4, 2, C.dark);
      });
      return body + g("translate(12 -94)", ICONS[ICON_KINDS.includes(icon) ? icon : "document"]());
    },
  };

  /* --- Item icons (24-unit square around 0, 0) ------------------------------------------------------------ */

  const PAGE = path("M-9 -12 h12 l6 6 v18 h-18 Z", C.paper, stroke(2)) + path("M3 -12 v6 h6", "none", stroke(2));

  const ICONS = {
    document() {
      return PAGE + path("M-5 -1 h10 M-5 4 h10 M-5 -6 h5", "none", stroke(2));
    },
    report() {
      return PAGE + r(-5, 1, 3, 7, 0, C.dark) + r(-1, -3, 3, 11, 0, C.dark) + r(3, 3, 3, 5, 0, C.dark);
    },
    list() {
      return PAGE + path("M-6 -5 l1.5 1.5 l3 -3 M-6 1 l1.5 1.5 l3 -3 M-6 7 l1.5 1.5 l3 -3 M0 -4 h5 M0 2 h5 M0 8 h5", "none", stroke(1.6));
    },
    diagram() {
      return PAGE + path("M-4 -3 L4 2 M-4 -3 L-4 7", "none", stroke(1.6)) +
        r(-7, -6, 6, 6, 1, C.dark) + r(1, -1, 6, 6, 1, C.dark) + r(-7, 4, 6, 6, 1, C.dark);
    },
    page() {
      return r(-12, -10, 24, 20, 3, C.paper, stroke(2)) + path("M-12 -4 h24", "none", stroke(2)) +
        circle(-8, -7, 1.2, C.dark) + circle(-4.5, -7, 1.2, C.dark) + r(-8, 0, 9, 6, 1, C.dark) + path("M4 1 h4 M4 5 h4", "none", stroke(1.6));
    },
    folder() {
      return path("M-12 -9 h8 l3 3 h13 v15 h-24 Z", C.paper, stroke(2)) + path("M-12 -3 h24", "none", stroke(2));
    },
    skill() {
      return path("M-5 -6 v-4 h10 v4", "none", stroke(2)) + r(-12, -6, 24, 16, 3, C.paper, stroke(2)) +
        path("M-12 1 h24", "none", stroke(2)) + r(-3, -1, 6, 5, 1, C.dark);
    },
    ticket() {
      return path("M-12 -8 h24 v5 a3 3 0 0 0 0 6 v5 h-24 v-5 a3 3 0 0 0 0 -6 Z", C.paper, stroke(2)) +
        path("M4 -8 v16", "none", ` stroke="${C.dark}" stroke-width="1.6" stroke-dasharray="2 2"`) + path("M-7 -2 h7 M-7 2 h5", "none", stroke(1.6));
    },
  };

  /* --- Badges an item travels in ---------------------------------------------------------------------------
   * The shape tells input from deliverable without colour: an input rides in a circle, a deliverable in a
   * rounded square with a "+" tab (something new), and what a reply carries in a dashed rounded square. */

  function itemBadge(icon, role) {
    const ic = ICONS[ICON_KINDS.includes(icon) ? icon : "document"]();
    if (role === "in") return circle(0, 0, 18, C.panel, ` stroke="${C.input}" stroke-width="3"`) + ic;
    if (role === "out") {
      return r(-17, -17, 34, 34, 8, C.panel, ` stroke="${C.deliv}" stroke-width="3"`) + ic +
        circle(15, -15, 7, C.deliv) + path("M12 -15 h6 M15 -18 v6", "none", ` stroke="${C.onDeliv}" stroke-width="2" stroke-linecap="round"`);
    }
    if (role === "carry") return r(-17, -17, 34, 34, 8, C.panel, ` stroke="${C.ink}" stroke-width="2.5" stroke-dasharray="5 4"`) + ic;
    throw new Error(`unknown item role '${role}'`);
  }

  /* A message that moves no item: a request ("!") or a reply with nothing written yet ("✓"). */
  function messageToken(kind) {
    const mark = kind === "reply" ? path("M-6 0 l4 4 l8 -8", "none", ` stroke="${C.ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"`)
      : kind === "request" ? r(-1.75, -8, 3.5, 10, 1.5, C.ink) + circle(0, 6, 2, C.ink) : null;
    if (!mark) throw new Error(`unknown message kind '${kind}'`);
    return circle(0, 0, 16, C.panel, ` stroke="${C.ink}" stroke-width="3"`) + mark;
  }

  /* The "new" badge an entity keeps once it has received a deliverable. */
  function newBadge() {
    return r(-17, -9, 34, 18, 9, C.deliv) +
      `<text x="0" y="4" text-anchor="middle" font-size="11" font-weight="800" fill="${C.onDeliv}" font-family="system-ui, sans-serif">new</text>`;
  }

  /* The sign over a decomposed control: its sub-model can be entered. */
  function stepInsideSign() {
    return r(-30, -11, 60, 22, 6, C.dark) + path("M-20 -4 h8 v-4 l7 8 l-7 8 v-4 h-8 Z", C.paper) +
      `<text x="9" y="4" text-anchor="middle" font-size="10" font-weight="800" fill="${C.paper}" font-family="system-ui, sans-serif">inside</text>`;
  }

  function figure(kind, icon) {
    if (!FIGURES[kind]) throw new Error(`unknown figure kind '${kind}'`);
    return FIGURES[kind](icon);
  }

  function icon(kind) {
    return ICONS[ICON_KINDS.includes(kind) ? kind : "document"]();
  }

  const api = { FIGURE_KINDS, ICON_KINDS, ICON_RULES, iconKind, figure, icon, itemBadge, messageToken, newBadge, stepInsideSign };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorFigures = api;
})(typeof window !== "undefined" ? window : globalThis);
