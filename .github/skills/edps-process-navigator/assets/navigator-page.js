/* Process Navigator — page.
 *
 * Starts the page from the scene data (references/scene-data-format.md) and a loaded figure set
 * (figure-core.js `load`): applies the set's colour tokens, fills the process picker, and shows the chosen
 * scene's name, path and stage. `sceneIndex` and `pathTo` are pure and tested with Node; `start` needs a DOM.
 */
(function (root) {
  "use strict";

  /* {scene id: scene} for the document. */
  function sceneIndex(data) {
    const out = {};
    for (const s of data.scenes) out[s.id] = s;
    return out;
  }

  /* The scenes from the process's top scene down to `id`, following each scene's parent. */
  function pathTo(scenes, id) {
    const path = [];
    for (let cur = scenes[id]; cur; cur = cur.parent ? scenes[cur.parent.scene] : null) path.unshift(cur);
    return path;
  }

  function start(data, figures, doc) {
    const $ = id => doc.getElementById(id);
    const scenes = sceneIndex(data);
    const state = { scene: null };
    $("figure-tokens").textContent = figures.tokenCss();

    const picker = $("process");
    for (const p of data.processes) {
      const opt = doc.createElement("option");
      opt.value = p.scene;
      opt.textContent = `${p.id} · ${p.name}`;
      picker.appendChild(opt);
    }
    picker.onchange = () => show(picker.value);
    $("up").onclick = () => {
      const s = scenes[state.scene];
      if (s && s.parent) show(s.parent.scene);
    };
    $("theme").onclick = () => {
      const html = doc.documentElement;
      const dark = html.dataset.theme ? html.dataset.theme === "dark"
        : root.matchMedia && root.matchMedia("(prefers-color-scheme: dark)").matches;
      html.dataset.theme = dark ? "light" : "dark";
    };
    $("footer").textContent = `${data.processes.length} processes · ${data.scenes.length} scenes · figures: ${figures.name}` +
      ` · built ${data.generated_at}`;

    function show(id) {
      const scene = scenes[id];
      if (!scene) return;
      state.scene = id;
      picker.value = pathTo(scenes, id)[0].id;
      $("up").disabled = !scene.parent;
      const crumbs = $("crumbs");
      crumbs.textContent = "";
      pathTo(scenes, id).forEach((s, i, all) => {
        if (i) {
          const sep = doc.createElement("span");
          sep.className = "sep";
          sep.textContent = "›";
          crumbs.appendChild(sep);
        }
        if (i < all.length - 1) {
          const b = doc.createElement("button");
          b.type = "button";
          b.textContent = s.name;
          b.onclick = () => show(s.id);
          crumbs.appendChild(b);
        } else {
          crumbs.appendChild(doc.createTextNode(s.name));
        }
      });
      root.NavigatorPage.renderScene(scene, figures, doc);
    }

    show(data.processes.length ? data.processes[0].scene : null);
    return { show, state };
  }

  /* The stage for a scene. Replaced by the stage renderer; until then the scene is described in words. */
  function renderScene(scene, figures, doc) {
    const $ = id => doc.getElementById(id);
    const stage = $("stage");
    stage.textContent = "";
    $("stepno").textContent = "";
    $("say").textContent = scene.name;
    $("who").textContent = scene.steps.length
      ? `${scene.participants.length} participants · ${scene.steps.length} steps`
      : "This model has no flow yet";
    $("item").textContent = "";
    stage.setAttribute("aria-label", `Stage for ${scene.name}`);
  }

  const api = { sceneIndex, pathTo, start, renderScene };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorPage = api;
})(typeof window !== "undefined" ? window : globalThis);
