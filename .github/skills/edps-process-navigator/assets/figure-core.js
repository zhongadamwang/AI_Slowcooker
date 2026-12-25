/* Process Navigator — figure core (pure functions, no DOM).
 *
 * The parts of the drawing set every organization shares: drawing helpers, colour tokens, the badges an item
 * travels in, message tokens, the "new" badge and the step-inside sign. An organization's own figures and item
 * icons come from a figure set (references/figure-set.md): `load(set)` checks the set and returns the drawing
 * functions the page and the figure sheet use. Markup is returned as strings, so tests can check it with Node.
 *
 * Figures are drawn upward from (0, 0), the point where they stand on the floor: at most 130 units tall and
 * 96 wide. Item icons are drawn around (0, 0) in a 24-unit square; badges are 36 units across.
 */
(function (root) {
  "use strict";

  const FIGURE_KINDS = ["person", "team", "boundary", "control", "entity"];
  const ROLES = ["in", "out", "carry"];

  /* Colour tokens: name -> [light, dark]. A set may override any of them in `tokens`. */
  const TOKENS = {
    actor: ["#FF8FA3", "#FF8FA3"], team: ["#FFB86B", "#FFB86B"], desk: ["#6FC3F7", "#6FC3F7"],
    worker: ["#8E9BFF", "#8E9BFF"], entity: ["#7FD6A8", "#7FD6A8"], skin: ["#FFD9B8", "#F2C9A5"],
    dark: ["#3A3F63", "#4E5584"], glass: ["#DFF3FF", "#2E4D63"], paper: ["#FFFFFF", "#E9ECFA"],
    panel: ["#FFFFFF", "#21253A"], ink: ["#2B2F4A", "#E8EAF8"], input: ["#23875A", "#5FD39A"],
    deliv: ["#C2561C", "#FF9E6B"], "on-deliv": ["#FFFFFF", "#1B1E2E"],
  };
  const C = {};
  for (const name in TOKENS) C[name.replace(/-(\w)/g, (m, c) => c.toUpperCase())] = `var(--${name}, ${TOKENS[name][0]})`;

  /* Drawing helpers, passed to every figure and icon function of a set. */
  const H = {
    C,
    rect: (x, y, w, h, rx, fill, extra) =>
      `<rect x="${x}" y="${y}" width="${w}" height="${h}"${rx ? ` rx="${rx}"` : ""} fill="${fill}"${extra || ""}/>`,
    circle: (cx, cy, rad, fill, extra) => `<circle cx="${cx}" cy="${cy}" r="${rad}" fill="${fill}"${extra || ""}/>`,
    path: (d, fill, extra) => `<path d="${d}" fill="${fill}"${extra || ""}/>`,
    stroke: (w, colour) => ` stroke="${colour || C.dark}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`,
    group: (transform, body) => `<g transform="${transform}">${body}</g>`,
    text: (x, y, size, fill, body) =>
      `<text x="${x}" y="${y}" text-anchor="middle" font-size="${size}" font-weight="800" fill="${fill}" font-family="system-ui, sans-serif">${body}</text>`,
  };

  /* CSS for the token values, light and dark, with a set's overrides. */
  function tokenCss(set) {
    const over = (set && set.tokens) || {};
    const value = (name, k) => ((k ? over.dark : over.light) || {})[name] || TOKENS[name][k];
    const block = k => Object.keys(TOKENS).map(n => `--${n}: ${value(n, k)};`).join(" ");
    return `:root { ${block(0)} }\n` +
      `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ${block(1)} } }\n` +
      `:root[data-theme="dark"] { ${block(1)} }\n`;
  }

  /* Problems with a figure set, as sentences; empty when the set can be used. */
  function problems(set) {
    const out = [];
    if (!set || typeof set !== "object") return ["the figure set is not an object"];
    if (set.format !== "navigator-figure-set") out.push(`format must be "navigator-figure-set", not ${JSON.stringify(set.format)}`);
    if (!set.name) out.push("name is missing");
    const figures = set.figures || {};
    for (const k of FIGURE_KINDS) if (typeof figures[k] !== "function") out.push(`figures.${k} is missing`);
    const icons = set.icons || {};
    const kinds = Object.keys(icons);
    if (!kinds.length) out.push("icons is empty");
    for (const k of kinds) if (typeof icons[k] !== "function") out.push(`icons.${k} is not a function`);
    if (!icons[set.defaultIcon]) out.push(`defaultIcon ${JSON.stringify(set.defaultIcon)} is not one of the icons`);
    for (const [name, k] of Object.entries(set.entityIcons || {})) {
      if (!icons[k]) out.push(`entityIcons["${name}"] names icon "${k}", which the set does not draw`);
    }
    for (const rule of set.iconRules || []) {
      if (!Array.isArray(rule) || !icons[rule[0]]) out.push(`iconRules entry ${JSON.stringify(rule)} names no icon of the set`);
      else try { new RegExp(rule[1], "i"); } catch (e) { out.push(`iconRules pattern ${JSON.stringify(rule[1])} is not a valid regular expression`); }
    }
    for (const name of Object.keys(set.tokens && set.tokens.light || {}).concat(Object.keys(set.tokens && set.tokens.dark || {}))) {
      if (!TOKENS[name]) out.push(`tokens names "${name}", which is not a navigator colour token`);
    }
    return out;
  }

  function load(set) {
    const found = problems(set);
    if (found.length) throw new Error("figure set cannot be used: " + found.join("; "));
    const rules = (set.iconRules || []).map(([kind, re]) => [kind, new RegExp(re, "i")]);
    const icon = kind => set.icons[set.icons[kind] ? kind : set.defaultIcon](H);

    /* How an entity's icon was chosen: "listed" in entityIcons, by a "rule", or the "default". */
    function iconChoice(name) {
      const n = String(name || "");
      if (set.entityIcons && set.entityIcons[n]) return { kind: set.entityIcons[n], by: "listed" };
      for (const [kind, re] of rules) if (re.test(n)) return { kind, by: "rule" };
      return { kind: set.defaultIcon, by: "default" };
    }

    function figure(kind, iconKind) {
      if (!FIGURE_KINDS.includes(kind)) throw new Error(`unknown figure kind '${kind}'`);
      return set.figures[kind](H, kind === "entity" ? icon(iconKind) : undefined);
    }

    /* The shape tells input from deliverable without colour: an input rides in a circle, a deliverable in a
     * rounded square with a "+" tab (something new), and what a reply carries in a dashed rounded square. */
    function itemBadge(iconKind, role) {
      const ic = icon(iconKind);
      if (role === "in") return H.circle(0, 0, 18, C.panel, ` stroke="${C.input}" stroke-width="3"`) + ic;
      if (role === "out") {
        return H.rect(-17, -17, 34, 34, 8, C.panel, ` stroke="${C.deliv}" stroke-width="3"`) + ic +
          H.circle(15, -15, 7, C.deliv) + H.path("M12 -15 h6 M15 -18 v6", "none", ` stroke="${C.onDeliv}" stroke-width="2" stroke-linecap="round"`);
      }
      if (role === "carry") return H.rect(-17, -17, 34, 34, 8, C.panel, ` stroke="${C.ink}" stroke-width="2.5" stroke-dasharray="5 4"`) + ic;
      throw new Error(`unknown item role '${role}'`);
    }

    return {
      name: set.name, FIGURE_KINDS, ROLES, ICON_KINDS: Object.keys(set.icons), defaultIcon: set.defaultIcon,
      figure, icon, iconChoice, iconFor: name => iconChoice(name).kind, itemBadge,
      messageToken, newBadge, stepInsideSign, tokenCss: () => tokenCss(set),
    };
  }

  /* A message that moves no item: a request ("!") or a reply with nothing written yet (a tick). */
  function messageToken(kind) {
    const mark = kind === "reply" ? H.path("M-6 0 l4 4 l8 -8", "none", H.stroke(3, C.ink))
      : kind === "request" ? H.rect(-1.75, -8, 3.5, 10, 1.5, C.ink) + H.circle(0, 6, 2, C.ink) : null;
    if (!mark) throw new Error(`unknown message kind '${kind}'`);
    return H.circle(0, 0, 16, C.panel, ` stroke="${C.ink}" stroke-width="3"`) + mark;
  }

  /* The "new" badge an entity keeps once it has received a deliverable. */
  function newBadge() {
    return H.rect(-17, -9, 34, 18, 9, C.deliv) + H.text(0, 4, 11, C.onDeliv, "new");
  }

  /* The sign over a decomposed control: its sub-model can be entered. */
  function stepInsideSign() {
    return H.rect(-30, -11, 60, 22, 6, C.dark) + H.path("M-20 -4 h8 v-4 l7 8 l-7 8 v-4 h-8 Z", C.paper) +
      H.text(9, 4, 10, C.paper, "inside");
  }

  const api = { FIGURE_KINDS, ROLES, TOKENS, H, tokenCss, problems, load, messageToken, newBadge, stepInsideSign };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.FigureCore = api;
})(typeof window !== "undefined" ? window : globalThis);
