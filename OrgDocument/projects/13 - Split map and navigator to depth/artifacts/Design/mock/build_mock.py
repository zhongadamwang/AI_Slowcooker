#!/usr/bin/env python3
"""Build the T01 mock of the per-level pages from the current single-file pages.

For every model in the orgModel (and the organization level), writes into "Model navigation/<folder>/":
  org-model-map.html, process-navigator.html  the skills' own page templates, with their inline scripts replaced
                                               by <script src> tags to shared/ and to this folder's level-data.js
  level-data.js                                this level's slice of the real map data and scene data
and into "Model navigation/shared/" the skills' page scripts and the organization's figure set.

The map and navigator scripts are the skills' current ones with a few marked changes (MOCK-PATCH) so that a click
on another model, stepping inside, Up and the breadcrumb open that level's page instead of switching in the page.
This is a mock for review, not the implementation (T02-T08 build the real thing).

Usage: python3 build_mock.py   (from anywhere; reads the repository's orgModel)
"""
import json
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[5]
SKILLS = REPO / ".github" / "skills"
ORGMODEL = REPO / "OrgDocument" / "orgModel"
OUT = HERE / "Model navigation"
MAP = SKILLS / "edps-org-model-map"
NAV = SKILLS / "edps-process-navigator"
sys.path[:0] = [str(MAP / "scripts"), str(NAV / "scripts")]
import build_map_data  # noqa: E402
import build_scene_data  # noqa: E402
import check_figures  # noqa: E402


def patch(text, old, new, label):
    if text.count(old) != 1:
        raise SystemExit(f"patch {label}: expected the text once, found {text.count(old)}")
    return text.replace(old, new)


def map_script():
    s = (MAP / "assets" / "map-page.js").read_text(encoding="utf-8")
    s = patch(s, 'const DATA = JSON.parse(document.getElementById("org-model-map-data").textContent);',
              "const DATA = window.LEVEL.map;  // MOCK-PATCH: this level's slice, from level-data.js", "data")
    s = patch(s, 'const CONFIG = JSON.parse((document.getElementById("org-model-map-config") || {}).textContent || "{}");',
              'const CONFIG = { navigator: "process-navigator.html" };  // MOCK-PATCH', "config")
    s = patch(s, "const open = new Set(DATA.models.map(m => m.id));",
              "const open = new Set(window.LEVEL.open);  // MOCK-PATCH: the path down to this level", "tree")
    s = patch(s, "  function select(mid) {\n    if (state.selected === mid) return;",
              "  function select(mid) {\n    // MOCK-PATCH: another model opens its own level's map\n"
              "    if (mid !== window.LEVEL.model) { if (window.LEVEL.maps[mid]) location.href = window.LEVEL.maps[mid]; return; }\n"
              "    if (state.selected === mid) return;", "select")
    s = patch(s, "    else if (state.selected) goLevel(IX.M.get(state.selected).level);",
              "    else if (window.LEVEL.up) location.href = window.LEVEL.up;  // MOCK-PATCH: Esc goes up a level", "esc")
    s = patch(s, "  if (asked) select(asked); else goLevel(0);",
              "  select(window.LEVEL.model);  // MOCK-PATCH: the page opens on its own level", "start")
    s = patch(s, '    if (c.relationships.length) h += "<h2>Relationships</h2>" + c.relationships.map(relRow).join("");\n    showCard(h);',
              '    if (c.relationships.length) h += "<h2>Relationships</h2>" + c.relationships.map(relRow).join("");\n'
              "    const home = window.LEVEL.homes[eid];  // MOCK-PATCH: an entity defined at another level links to its home\n"
              '    if (home) h += `<h2>Defined at</h2><div class="rel"><a href="${home.href}">${esc(home.name)}</a> (this level uses it)</div>`;\n'
              "    showCard(h);", "home")
    s = patch(s, "Esc for the level overview", "Esc to go up a level", "hint")  # MOCK-PATCH
    return s


def navigator_script():
    s = (NAV / "assets" / "navigator-page.js").read_text(encoding="utf-8")
    s = patch(s, '      if (s && s.parent) show(s.parent.scene);',
              "      if (s && s.parent) root.LEVEL.goUp();  // MOCK-PATCH: Up opens the parent level's page", "up")
    s = patch(s, "    function enter(child, tab) {\n",
              "    function enter(child, tab) {\n"
              "      // MOCK-PATCH: stepping inside opens the child level's page; this page keeps its step in its address\n"
              "      if (!scenes[child]) { root.LEVEL.leave(state.player, child); return; }\n", "enter")
    s = patch(s, "      if (!scene) return;\n      state.scene = id;",
              "      if (!scene) { if (root.LEVEL.pages[id]) root.location.href = root.LEVEL.pages[id]; return; }  // MOCK-PATCH\n"
              "      state.scene = id;", "show")
    s = patch(s, "      pathTo(scenes, id).forEach((s, i, all) => {",
              "      root.LEVEL.trail.forEach((s, i, all) => {  // MOCK-PATCH: the full path, from the model index", "crumbs")
    s = patch(s, "          b.onclick = () => show(s.id);", "          b.onclick = () => { root.location.href = s.href; };  // MOCK-PATCH", "crumb click")
    s = patch(s, "      state.player = root.NavigatorPage.renderScene(scene, figures, doc, enter, shared).player;\n",
              "      state.player = root.NavigatorPage.renderScene(scene, figures, doc, enter, shared).player;\n"
              "      if (root.LEVEL.initial) { state.player.restore(root.LEVEL.initial); root.LEVEL.initial = null; }  // MOCK-PATCH\n", "restore")
    s = patch(s, '      if (root.history && root.history.replaceState) root.history.replaceState(null, "", `#scene=${id}`);\n',
              "      // MOCK-PATCH: the address keeps the step instead (see LEVEL.leave)\n", "address")
    return s


LEVEL_NAV = r"""
/* MOCK: page addresses for the navigator. #at=<frame>&c=<choices> is where this page was left; #from=<folder>@<frame>
 * says the page was opened by stepping inside. The browser's back button returns to the parent at the step left. */
(function (L) {
  const h = {};
  location.hash.replace(/^#/, "").split("&").filter(Boolean).forEach(p => { const i = p.indexOf("="); h[p.slice(0, i)] = decodeURIComponent(p.slice(i + 1)); });
  L.from = h.from || null;
  if (h.at) L.initial = { i: +h.at, choices: h.c ? JSON.parse(h.c) : {} };
  L.leave = (player, child) => {
    const st = player ? player.state : { i: 0, choices: {} };
    history.replaceState(null, "", `#at=${st.i}&c=${encodeURIComponent(JSON.stringify(st.choices || {}))}` + (L.from ? `&from=${encodeURIComponent(L.from)}` : ""));
    location.href = L.pages[child] + `#from=${encodeURIComponent(L.folder + "@" + st.i)}`;
  };
  L.goUp = () => {
    if (L.from && L.from.split("@")[0] === L.parentFolder && history.length > 1) return history.back();
    location.href = L.upPage;
  };
})(window.LEVEL);
"""

CHOOSER = r"""
<script>
/* MOCK: the organization level has no flow; it offers the top processes, each opening its own navigator. */
(function (L) {
  const pane = document.getElementById("scenepane");
  pane.innerHTML = `<div style="padding:18px 6px"><div class="say" style="margin-bottom:4px">Where do you want to start?</div>` +
    `<div class="who" style="margin-bottom:16px">The organization's processes. Each opens its own navigator.</div>` +
    `<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px">` +
    L.processes.map(p => `<a href="${p.href}" class="chipbtn" style="display:block;padding:16px;text-decoration:none;border-radius:16px">` +
      `<b style="font-size:16px">${p.name}</b><br><span style="opacity:.7">Process ${p.folder}</span></a>`).join("") + `</div></div>`;
  document.querySelectorAll("#tabs button:not([data-tab=scene])").forEach(b => { b.hidden = true; });
})(window.LEVEL);
</script>
"""


def folders_of(doc):
    """{model id: folder relative to the orgModel} ("" for the organization)."""
    out = {}
    for m in doc["models"]:
        if m["diagram"]:
            rel = Path(m["diagram"]).relative_to("OrgDocument/orgModel").parent.as_posix()
            out[m["id"]] = rel
        elif m["parent"] is None:
            out[m["id"]] = ""
    return out


def rel(frm, to_folder, page):
    """Address of `page` in to_folder, from a page in frm."""
    a = Path("/x") / frm if frm else Path("/x")
    b = Path("/x") / to_folder if to_folder else Path("/x")
    r = os.path.relpath(b / page, a)
    return Path(r).as_posix().replace(" ", "%20")


def map_slice(doc, mid, folders, scene):
    """This level's map data: every model as a stub (names and tree only), this model in full, its entities (including
    the ones its diagram uses that are defined at another level), and the relationships that touch them."""
    M = {m["id"]: m for m in doc["models"]}
    E = {e["id"]: e for e in doc["entities"]}
    me = M[mid]
    models = []
    for m in doc["models"]:
        if m["id"] == mid:
            models.append(dict(m))
        else:
            models.append(dict(m, boundaries=[], entities=[], placeholders=[], linked_models=[]))
    boundaries = [dict(b) for b in doc["boundaries"] if b["model"] == mid]
    entities = {eid: dict(E[eid]) for eid in me["entities"]}
    homes = {}
    if scene and me["process"]:
        box_of = {b["label"]: b for b in boundaries}
        for p in scene["participants"]:
            eid = f"{me['process']}/{p['id']}"
            if p["type"] != "entity" or eid in entities or eid not in E:
                continue
            e = dict(E[eid], model=mid, placed_under=None)
            box = box_of.get(p["box"])
            e["boundary"] = box["id"] if box else None
            if box:
                box["entities"] = box["entities"] + [eid]
            entities[eid] = e
            # its home is where its class is defined: the organization for master data, else the class's home model
            cls_home = {(h["process"], h["class"]): h["model"] for h in doc.get("class_homes", [])}
            homes[eid] = ("organisation" if E[eid].get("owner") == "Organization"
                          else cls_home.get((me["process"], E[eid].get("class")), E[eid]["model"]))
        me_full = next(m for m in models if m["id"] == mid)
        me_full["entities"] = me["entities"] + [e for e in homes]
    # an entity defined at another level keeps only the relationships that stay within this level; the rest show on its home
    if me["parent"] is None:  # organization level: the organization's master data, one entity per class (new in T08)
        box = {"id": f"{mid}#Organization master data", "model": mid, "label": "Organization master data", "color": None,
               "entities": [], "participant_count": 0}
        seen = {}
        for e in doc["entities"]:
            if e.get("owner") == "Organization" and e.get("class") and e["class"] not in seen:
                seen[e["class"]] = dict(e, id=f"{mid}/{e['class']}", model=mid, boundary=box["id"], placed_under=None,
                                        name=e["name"], participant=e["class"])
        for cls in sorted(seen):
            entities[seen[cls]["id"]] = seen[cls]
            box["entities"].append(seen[cls]["id"])
        box["participant_count"] = len(box["entities"])
        boundaries.append(box)
        me_full = next(m for m in models if m["id"] == mid)
        me_full["entities"] = list(box["entities"])
        me_full["boundaries"] = [box["id"]]
    rels = [r for r in doc["relationships"] if r.get("source_entity") in entities or r.get("target_entity") in entities]
    rels = [r for r in rels if not ({r.get("source_entity"), r.get("target_entity")} & set(homes))
            or {r.get("source_entity"), r.get("target_entity")} <= set(entities)]
    for r in rels:  # the other end of a relationship, so the line can end at that level's ring
        for end in (r.get("source_entity"), r.get("target_entity")):
            if end and end not in entities and end in E:
                entities[end] = dict(E[end], properties=[], operations=[])
    levels = {}
    for m in models:
        levels.setdefault(m["level"], []).append(m["id"])
    data = dict(doc, models=models, boundaries=boundaries, entities=sorted(entities.values(), key=lambda e: e["id"]),
                relationships=rels, placeholders=[p for p in doc.get("placeholders", []) if p["model"] == mid],
                levels=[{"level": k, "models": v} for k, v in sorted(levels.items())], sources=[], warnings=[])
    return data, homes


def ancestors(M, mid):
    out = []
    while mid:
        out.insert(0, mid)
        mid = M[mid]["parent"]
    return out


def main():
    map_doc, warnings = build_map_data.build(str(ORGMODEL), str(REPO))
    scene_doc = build_scene_data.build(str(ORGMODEL), str(REPO))
    folders = folders_of(map_doc)
    M = {m["id"]: m for m in map_doc["models"]}
    scenes = {s["id"]: s for s in scene_doc["scenes"]}
    if OUT.exists():
        shutil.rmtree(OUT)
    shared = OUT / "shared"
    shared.mkdir(parents=True)
    (shared / "map-scene.js").write_text((MAP / "assets" / "map-scene.js").read_text(encoding="utf-8"), encoding="utf-8")
    (shared / "map-page.js").write_text(map_script(), encoding="utf-8")
    (shared / "figure-core.js").write_text(check_figures.CORE.read_text(encoding="utf-8"), encoding="utf-8")
    figure_set = ORGMODEL / "navigator-figure-set.js"
    shutil.copyfile(figure_set if figure_set.exists() else check_figures.DEFAULT_SET, shared / "navigator-figure-set.js")
    for name in ("navigator-stage.js", "navigator-play.js", "navigator-docs.js"):
        shutil.copyfile(NAV / "assets" / name, shared / name)
    (shared / "navigator-page.js").write_text(navigator_script(), encoding="utf-8")
    (shared / "level-navigation.js").write_text(LEVEL_NAV, encoding="utf-8")

    map_tpl = (MAP / "assets" / "org-model-map.html").read_text(encoding="utf-8")
    nav_tpl = (NAV / "assets" / "navigator-page.html").read_text(encoding="utf-8")
    written = 0
    for mid, folder in sorted(folders.items(), key=lambda kv: kv[1]):
        d = OUT / folder if folder else OUT
        d.mkdir(parents=True, exist_ok=True)
        up = "../" * (len(folder.split("/")) if folder else 0)
        scene = scenes.get(folder)
        mdata, homes = map_slice(map_doc, mid, folders, scene)
        chain = ancestors(M, mid)
        trail = [{"name": M[a]["name"], "href": rel(folder, folders[a], "process-navigator.html")} for a in chain]
        parent = M[mid]["parent"]
        level = {
            "model": mid, "folder": folder, "parentFolder": folders.get(parent) if parent else None,
            "open": chain,
            "maps": {m: rel(folder, f, "org-model-map.html") for m, f in folders.items()},
            "pages": {f: rel(folder, f, "process-navigator.html") for f in folders.values()},
            "homes": {e: {"name": M[h]["name"], "href": rel(folder, folders[h], "org-model-map.html")} for e, h in homes.items()},
            "up": rel(folder, folders[parent], "org-model-map.html") if parent else None,
            "upPage": rel(folder, folders[parent], "process-navigator.html") if parent else None,
            "trail": trail,
            "processes": [{"name": M[c]["name"], "folder": folders[c], "href": rel(folder, folders[c], "process-navigator.html")}
                          for c in M[mid]["children"]] if not folder else [],
            "map": mdata,
        }
        sdoc = dict(scene_doc, scenes=[scene] if scene else [], processes=[{"id": folder, "name": M[mid]["name"], "scene": folder}] if scene else [])
        repo_base = Path(os.path.relpath(REPO, ORGMODEL.parent / "Model navigation" / folder)).as_posix()
        level["scene_doc"] = sdoc
        level["config"] = {"repo_base": repo_base, "map": "org-model-map.html"}
        (d / "level-data.js").write_text("/* MOCK level data: this level's map and scene data (T01). */\nwindow.LEVEL = "
                                         + json.dumps(level, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
        # map page: the skill's template, scripts loaded from shared/ and the level's data file
        crumbs = " › ".join(f'<a href="{rel(folder, folders[a], "org-model-map.html")}">{M[a]["name"]}</a>' for a in chain[:-1])
        crumbs = (crumbs + " › " if crumbs else "") + f"<b>{M[mid]['name']}</b>"
        hdr = (f'<nav class="crumbs" style="font-size:14px;font-weight:700">{crumbs}</nav>'
               + (f'<a class="navlink" style="background:#E8EBFF;color:#2B2F4A" href="{level["up"]}">↑ Up a level</a>' if parent else "")
               + '<nav class="levels" id="levels" style="display:none"></nav>')
        page = map_tpl.replace('<nav class="levels" id="levels" aria-label="Levels"></nav>', hdr)
        page = page.replace('<title>Org Model Map</title>', f'<title>Map · {M[mid]["name"]}</title>')
        page = page.replace('<script type="application/json" id="org-model-map-data">__MAP_DATA__</script>\n', "")
        page = page.replace('<script type="application/json" id="org-model-map-config">__MAP_CONFIG__</script>\n', "")
        page = page.replace("<script>\n/*__MAP_SCENE__*/\n</script>", f'<script src="level-data.js"></script>\n<script src="{up}shared/map-scene.js"></script>')
        page = page.replace("<script>\n/*__MAP_PAGE__*/\n</script>", f'<script src="{up}shared/map-page.js"></script>')
        page = page.replace("</style>", "  .crumbs a { color: var(--edge); text-decoration: none; }\n</style>", 1)
        (d / "org-model-map.html").write_text(page, encoding="utf-8")
        # navigator page
        page = nav_tpl.replace('<label class="picker">', '<label class="picker" style="display:none">')
        page = page.replace("<title>Process Navigator</title>", f"<title>Navigator · {M[mid]['name']}</title>")
        page = page.replace('<script type="application/json" id="navigator-scene-data">__SCENE_DATA__</script>\n', "")
        page = page.replace('<script type="application/json" id="navigator-config">__PAGE_CONFIG__</script>\n', "")
        for marker, src in (("__FIGURE_CORE__", "figure-core.js"), ("__FIGURE_SET__", "navigator-figure-set.js"),
                            ("__NAVIGATOR_STAGE__", "navigator-stage.js"), ("__NAVIGATOR_PLAY__", "navigator-play.js"),
                            ("__NAVIGATOR_DOCS__", "navigator-docs.js"), ("__NAVIGATOR_PAGE__", "navigator-page.js")):
            page = patch(page, f"<script>\n/*{marker}*/\n</script>", f'<script src="{up}shared/{src}"></script>', marker)
        page = patch(page, '<script src="' + up + 'shared/figure-core.js"></script>',
                     f'<script src="level-data.js"></script>\n<script src="{up}shared/level-navigation.js"></script>\n<script src="{up}shared/figure-core.js"></script>', "data")
        page = patch(page, 'NavigatorPage.start(JSON.parse(document.getElementById("navigator-scene-data").textContent),',
                     "NavigatorPage.start(window.LEVEL.scene_doc,", "start data")
        page = patch(page, 'JSON.parse(document.getElementById("navigator-config").textContent));', "window.LEVEL.config);", "start config")
        if parent is None:
            page = page.replace("</body>", CHOOSER + "</body>", 1)
        (d / "process-navigator.html").write_text(page, encoding="utf-8")
        written += 1
    total = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"WROTE {written} levels into {OUT} ({total // 1024} KB)")


if __name__ == "__main__":
    main()
