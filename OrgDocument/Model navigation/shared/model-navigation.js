/* Model navigation — where a page sits and how it reaches the other levels.
 *
 * Every level's pages load this from shared/, after shared/model-index.js (which sets ModelNavigation.index) and the
 * level's own level-data.js (which adds to ModelNavigation.levels). A page names its level with <body data-folder>
 * ("" for the organization level, "01/05" for a model). The functions below are pure, apart from `load`, which adds
 * a <script> tag for another level's data (allowed from file://, unlike fetch). Tested with Node.
 */
(function (root) {
  "use strict";

  const depth = folder => (folder ? folder.split("/").length : 0);

  /* Address of `page` in level `to`, from a page in level `from`. */
  function href(from, to, page) {
    return "../".repeat(depth(from)) + (to ? to.split("/").map(encodeURIComponent).join("/") + "/" : "") + page;
  }

  function byFolder(index) {
    const out = {};
    for (const m of index.models) out[m.folder] = m;
    return out;
  }

  function byId(index) {
    const out = {};
    for (const m of index.models) out[m.id] = m;
    return out;
  }

  /* The levels from the organization down to `folder`: [{folder, id, name, level}, ...], the level itself last. */
  function trail(index, folder) {
    const F = byFolder(index), out = [];
    for (let m = F[folder]; m; m = m.parent === null ? null : F[m.parent]) out.unshift(m);
    return out;
  }

  const api = { depth, href, byFolder, byId, trail };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
    return;
  }

  const MN = root.ModelNavigation = root.ModelNavigation || {};
  MN.levels = MN.levels || {};
  const waiting = {};
  Object.assign(MN, api, {
    /* This page's level, from <body data-folder>; null on a page that is not a level page. */
    here() {
      const f = root.document && root.document.body && root.document.body.dataset.folder;
      return f === undefined ? null : f;
    },
    /* Another level's data: calls back with it, loading its level-data.js first if needed; null if it cannot. */
    load(folder, done) {
      if (MN.levels[folder]) return done(MN.levels[folder]);
      if (waiting[folder]) return waiting[folder].push(done);
      waiting[folder] = [done];
      const s = root.document.createElement("script");
      s.src = href(MN.here() || "", folder, "level-data.js");
      const finish = () => { const list = waiting[folder] || []; delete waiting[folder]; list.forEach(f => f(MN.levels[folder] || null)); };
      s.onload = finish;
      s.onerror = finish;
      root.document.head.appendChild(s);
    },
  });
})(typeof window !== "undefined" ? window : globalThis);
