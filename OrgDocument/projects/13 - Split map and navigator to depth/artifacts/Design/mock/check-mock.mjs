/* Check the T01 mock in Chrome, driven over its DevTools protocol like a user: links between levels on the map,
 * and stepping inside and back in the navigator with the page's button and the browser's back button.
 * Run: node check-mock.mjs "<Chrome executable>" "<absolute path to Model navigation>" */
import { spawn } from "node:child_process";
const [chrome, root] = process.argv.slice(2);
const proc = spawn(chrome, ["--headless=new", "--disable-gpu", "--no-first-run", "--force-prefers-reduced-motion", "--window-size=1280,860",
  "--remote-debugging-port=9333", `--user-data-dir=${process.env.TMPDIR || "/tmp"}/mock-cdp-profile`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws, id = 0; const pending = {}, errors = [];
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending[i] = res; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = expr => send("Runtime.evaluate", { expression: expr, returnByValue: true }).then(r => r.result.result && r.result.result.value);
const page = folder => `file://${encodeURI(root)}/${folder ? folder + "/" : ""}`;
const where = `decodeURI(location.pathname).split("Model navigation/")[1] + location.hash`;
const click = sel => ev(`(() => { const n = document.querySelector(${JSON.stringify(sel)}); if (!n) return false;
  n.dispatchEvent(new MouseEvent("click", { bubbles: true })); return true; })()`);
const checks = [];
const check = (name, ok, got) => checks.push({ name, ok: !!ok, got });
try {
  let targets;
  for (let k = 0; k < 50; k++) { try { targets = await (await fetch("http://127.0.0.1:9333/json")).json(); break; } catch { await sleep(200); } }
  ws = new WebSocket(targets.find(t => t.type === "page").webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  ws.onmessage = m => {
    const d = JSON.parse(m.data);
    if (d.id && pending[d.id]) { pending[d.id](d); delete pending[d.id]; }
    if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text);
  };
  await send("Page.enable"); await send("Runtime.enable");
  const go = async url => { await send("Page.navigate", { url }); await sleep(900); };

  // map
  await go(page("01/05") + "org-model-map.html");
  check("map opens on its own level", (await ev(`window.__orgModelMap.state.selected`)) === window_level("01/05"), await ev(`window.__orgModelMap.state.selected`));
  await click(`[data-entity$="/OrgModel"]`); await sleep(200);
  const card = await ev(`document.getElementById("cardBody").textContent`);
  check("cross-level entity card names its home", /Defined at\s*Organisation/.test(card), card.slice(0, 120));
  await click(`[data-role="parent"]`); await sleep(900);
  check("parent ring opens the parent's map", (await ev(where)).startsWith("01/org-model-map.html"), await ev(where));
  await click(`[data-submodel$="/DesignVisualization"]`); await sleep(900);
  check("sub-model icon opens its map", (await ev(where)).startsWith("01/05/org-model-map.html"), await ev(where));
  await click(`[data-role="sibling"]`); await sleep(900);
  check("sibling ring opens the sibling's map", /^01\/0[1-8]\/org-model-map\.html/.test(await ev(where)), await ev(where));

  // navigator
  await go(page("01/05") + "process-navigator.html");
  const say = `document.getElementById("stepno").textContent + " | " + document.getElementById("say").textContent`;
  for (let k = 0; k < 2; k++) await click("#next");
  const before = await ev(say);
  await click(`#stage .inside[data-sub="01/05/01"]`); await sleep(900);
  check("step inside opens the child's navigator", (await ev(where)).startsWith("01/05/01/process-navigator.html#from="), await ev(where));
  check("child's breadcrumb shows the full path", (await ev(`document.getElementById("crumbs").textContent`)) === "Organisation›EDPS Skill Development Process›Design and Visualization Boundary›Process Modeling and Hierarchy Boundary", await ev(`document.getElementById("crumbs").textContent`));
  await click("#next");
  const h = await send("Page.getNavigationHistory");
  await send("Page.navigateToHistoryEntry", { entryId: h.result.entries[h.result.currentIndex - 1].id }); await sleep(900);
  check("browser back returns to the step left", (await ev(say)) === before, await ev(say));
  await click(`#stage .inside[data-sub="01/05/01"]`); await sleep(900);
  await click("#up"); await sleep(900);
  check("Back to parent returns to the step left", (await ev(say)) === before, await ev(say));
  await go(page("01/05/01") + "process-navigator.html");
  await click("#up"); await sleep(900);
  check("Back to parent, opened directly, opens the parent", (await ev(where)).startsWith("01/05/process-navigator.html"), await ev(where));

  // organization level
  await go(page("") + "process-navigator.html");
  check("root navigator offers the processes", (await ev(`document.querySelectorAll("#scenepane a").length`)) === 3, await ev(`document.querySelectorAll("#scenepane a").length`));
  await go(page("") + "org-model-map.html");
  check("root map opens on the organisation", (await ev(`window.__orgModelMap.state.selected`)) === "organisation", await ev(`window.__orgModelMap.state.selected`));

  check("no script errors", errors.length === 0, errors.slice(0, 3));
  for (const c of checks) console.log(`${c.ok ? "PASS" : "FAIL"} ${c.name}${c.ok ? "" : ` (got ${JSON.stringify(c.got)})`}`);
  console.log(`${checks.filter(c => c.ok).length} of ${checks.length} checks passed`);
} finally { proc.kill(); process.exit(0); }

function window_level(folder) { return folder === "01/05" ? "edps-skill-development-process/DesignVisualization" : null; }
