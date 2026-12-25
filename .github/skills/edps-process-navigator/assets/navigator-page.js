/* Process Navigator — page.
 *
 * Starts the page from the scene data (references/scene-data-format.md) and a loaded figure set
 * (figure-core.js `load`): applies the set's colour tokens, fills the process picker, and shows the chosen
 * scene's path and stage, laid out by navigator-stage.js. `sceneIndex`, `pathTo` and `stageMarkup` are pure and
 * tested with Node; `start` and `renderScene` need a DOM.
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
      root.NavigatorPage.renderScene(scene, figures, doc, show);
    }

    show(data.processes.length ? data.processes[0].scene : null);
    return { show, state };
  }

  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const FIGURE_WORDS = { person: "person", team: "the parent process", boundary: "boundary", control: "control", entity: "entity" };

  /* SVG markup for a scene's stage, and its layout: rooms, lifelines, floor, figures with their names. */
  function stageMarkup(scene, figures, Stage) {
    const L = Stage.layout(scene);
    const lane = {};
    for (const l of L.lanes) lane[l.id] = l;
    let svg = "";
    for (const r of L.rooms) {
      const signW = Math.min(r.width - 16, r.label.length * 8.6 + 36);
      svg += `<g class="room"><rect x="${r.x}" y="40" width="${r.width}" height="${L.floor - 40}" rx="14" fill="var(--wall)" ` +
        `stroke="var(--wall-edge)" stroke-width="3"/>` +
        `<rect x="${r.x + r.width / 2 - signW / 2}" y="26" width="${signW}" height="30" rx="10" fill="var(--dark)"/>` +
        `<text x="${r.x + r.width / 2}" y="46" text-anchor="middle" fill="var(--paper)" font-size="15" font-weight="800">${esc(r.label)}</text></g>`;
    }
    for (const l of L.lanes) {
      svg += `<line class="lifeline" x1="${l.x}" y1="64" x2="${l.x}" y2="${L.floor - 4}" stroke="var(--line)" stroke-width="2" stroke-dasharray="4 6"/>`;
    }
    svg += `<rect class="floor" x="0" y="${L.floor}" width="${L.width}" height="14" fill="var(--floor)"/><g id="spots"></g>`;
    const chars = Math.max(6, Math.floor(L.lane / (L.fontSize * 0.56)));
    for (const p of scene.participants) {
      const l = lane[p.id];
      const words = `${p.label}, ${FIGURE_WORDS[p.figure]}` + (p.sub_scene ? ", has its own scene" : "");
      svg += `<g class="fig" id="fig-${esc(p.id)}" data-id="${esc(p.id)}" tabindex="0" role="img" aria-label="${esc(words)}">` +
        `<title>${esc(words)}</title>` +
        `<g transform="translate(${l.x} ${L.floor}) scale(${L.scale})">` +
        `<rect class="ring" x="-52" y="-134" width="104" height="140" rx="14" fill="none" stroke="var(--accent)" stroke-width="4"/>` +
        figures.figure(p.figure, p.figure === "entity" ? figures.iconFor(p.label) : undefined) +
        `<g class="newdoc" transform="translate(-16 -100)" visibility="hidden">${figures.newBadge()}</g></g>`;
      Stage.wrap(p.label, chars).forEach((line, k) => {
        svg += `<text class="name" x="${l.x}" y="${Stage.labelY(L, l) + k * L.lineHeight}" text-anchor="middle" ` +
          `font-size="${L.fontSize}" font-weight="700" fill="var(--ink)">${esc(line)}</text>`;
      });
      svg += `</g>`;
      if (p.sub_scene) {
        svg += `<g class="inside" data-sub="${esc(p.sub_scene)}" tabindex="0" role="button" aria-label="Step inside ${esc(p.label)}" ` +
          `transform="translate(${l.x} ${L.floor - 136 * L.scale - 16}) scale(${Math.max(L.scale, 0.8)})">` +
          `<title>Step inside ${esc(p.label)}</title>${figures.stepInsideSign()}</g>`;
      }
    }
    if (!scene.participants.length) {
      svg += `<text x="${L.width / 2}" y="${L.floor / 2}" text-anchor="middle" font-size="20" fill="var(--muted)">This model has no flow yet</text>`;
    }
    svg += `<g id="msg"></g>`;
    return { svg, layout: L };
  }

  /* Draw a scene on the stage; `open` shows another scene (a sub-scene's sign calls it). */
  function renderScene(scene, figures, doc, open) {
    const $ = id => doc.getElementById(id);
    const stage = $("stage");
    const { svg, layout } = stageMarkup(scene, figures, root.NavigatorStage);
    stage.setAttribute("viewBox", `0 0 ${layout.width} ${layout.height}`);
    stage.style.width = layout.scrolls ? `${(layout.width / root.NavigatorStage.VIEW_WIDTH) * 100}%` : "100%";
    stage.innerHTML = svg;
    stage.setAttribute("aria-label", `Stage for ${scene.name}: ${scene.participants.length} participants`);
    stage.querySelectorAll(".inside").forEach(sign => {
      const enter = () => open && open(sign.getAttribute("data-sub"));
      sign.addEventListener("click", enter);
      sign.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); enter(); } });
    });
    $("stepno").textContent = "";
    $("say").textContent = scene.name;
    $("who").textContent = scene.steps.length
      ? `${scene.participants.length} participants · ${scene.steps.length} steps`
      : "This model has no flow yet";
    $("item").textContent = "";
    return layout;
  }

  const api = { sceneIndex, pathTo, start, stageMarkup, renderScene };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.NavigatorPage = api;
})(typeof window !== "undefined" ? window : globalThis);
