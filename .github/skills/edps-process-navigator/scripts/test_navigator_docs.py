"""Tests for assets/navigator-docs.js (Markdown and links) and navigator-page.js's docsMarkup (the model tabs).

They run under Node.js and skip when `node` is not installed. Documents come from small orgModels the tests
write; nothing depends on this repository's orgModel.
"""
import json
import shutil
import subprocess
import unittest

from build_navigator_page import ASSETS
from test_scene_data import OrgModel

NODE = shutil.which("node")

RUN_JS = r"""
const D = require(process.argv[1]), P = require(process.argv[2]);
const req = JSON.parse(require("fs").readFileSync(0, "utf8"));
const out = {};
for (const [name, [fn, ...args]] of Object.entries(req.calls)) {
  if (fn === "docsMarkup") {
    const scenes = P.sceneIndex(req.data);
    const ctx = { repoBase: "../..", sceneByFolder: P.sceneByFolder(req.data) };
    out[name] = P.docsMarkup(scenes[args[0]], args[1], scenes, ctx, D);
  } else if (fn === "sceneByFolder") {
    out[name] = P.sceneByFolder(req.data);
  } else {
    out[name] = D[fn](...args);
  }
}
console.log(JSON.stringify(out));
"""

CTX = {"repoBase": "../..", "sceneByFolder": {"OrgDocument/orgModel/01": "01", "OrgDocument/orgModel/01/01": "01/01"}}


@unittest.skipUnless(NODE, "node is not installed")
class DocsTest(OrgModel, unittest.TestCase):
    def run_js(self, data=None, **calls):
        res = subprocess.run([NODE, "-e", RUN_JS, str(ASSETS / "navigator-docs.js"), str(ASSETS / "navigator-page.js")],
                             input=json.dumps({"data": data, "calls": calls}), capture_output=True, text=True, timeout=60)
        if res.returncode != 0:
            raise AssertionError(res.stderr)
        return json.loads(res.stdout)

    def test_paths_and_links_resolve(self):
        doc = "OrgDocument/orgModel/01/01/process.md"
        got = self.run_js(n=["normalize", "a/b/../c/./d"],
                          scene=["resolve", "../domain-model.md", doc, CTX],
                          flow=["resolve", "process.md#step-2", "OrgDocument/orgModel/01/domain-model.md", CTX],
                          file=["resolve", "test-cases/tc-1.md#x", doc, CTX],
                          up=["resolve", "../../../projects/12%20-%20Nav/plan.md", doc, CTX],
                          web=["resolve", "https://example.org/a", doc, CTX], here=["resolve", "#top", doc, CTX])
        self.assertEqual(got["n"], "a/c/d")
        self.assertEqual(got["scene"], {"scene": "01", "tab": "domain"})
        self.assertEqual(got["flow"], {"scene": "01", "tab": "flow"})
        self.assertEqual(got["file"], {"href": "../../OrgDocument/orgModel/01/01/test-cases/tc-1.md#x"})
        self.assertEqual(got["up"], {"href": "../../OrgDocument/projects/12%20-%20Nav/plan.md"})
        self.assertEqual(got["web"], {"href": "https://example.org/a"})
        self.assertEqual(got["here"], {"href": "#top"})

    def test_markdown_renders(self):
        md = ("<!-- Identifier: P-01 -->\n# Order Flow\n\n**Level**: 1 and *more* with `[not](a link)`\n\n"
              "| Class | What |\n|---|---|\n| Order | An [order](../01/domain-model.md) |\n\n- one\n- two\n  continued\n\n1. first\n\n"
              "```mermaid\nflowchart TD\n  A --> B\n```\n\n> a quote\n\nA <b>tag</b> & more\n")
        html = self.run_js(h=["render", md, "OrgDocument/orgModel/01/process.md", CTX])["h"]
        self.assertNotIn("Identifier", html)
        self.assertIn("<h2>Order Flow</h2>", html)
        self.assertIn("<strong>Level</strong>", html)
        self.assertIn("<em>more</em>", html)
        self.assertIn("<code>[not](a link)</code>", html)
        self.assertIn("<th>Class</th>", html)
        self.assertIn('<a href="#" data-scene="01" data-tab="domain">order</a>', html)
        self.assertIn("<li>two continued</li>", html)
        self.assertIn("<ol><li>first</li></ol>", html)
        self.assertIn('<details class="diagram"><summary>Diagram (flowchart)', html)
        self.assertIn("A --&gt; B", html)
        self.assertIn("<blockquote>a quote</blockquote>", html)
        self.assertIn("A &lt;b&gt;tag&lt;/b&gt; &amp; more", html)

    def test_scenes_by_folder(self):
        got = self.run_js(self.build(), m=["sceneByFolder"])["m"]
        self.assertEqual(got, {"OrgDocument/orgModel/01": "01", "OrgDocument/orgModel/01/01": "01/01"})

    def test_tabs_show_the_models_documents_and_link_to_each_other(self):
        self.write("01/process.md", "# Order Handling — Process Flow\n\nSee [Intake](01/main.md).\n")
        self.write("01/domain-model.md", "# Domain\n\n| Class | What it is |\n|---|---|\n| OrderBook | Orders |\n")
        got = self.run_js(self.build(), flow=["docsMarkup", "01", "flow"], domain=["docsMarkup", "01", "domain"],
                          missing=["docsMarkup", "01/01", "flow"])
        self.assertIn('href="../../OrgDocument/orgModel/01/process.md"', got["flow"])
        self.assertIn('<a href="#" data-scene="01/01" data-tab="scene">Intake</a>', got["flow"])
        for tab in ("scene", "domain", "subs"):
            self.assertIn(f'data-scene="01" data-tab="{tab}"', got["flow"])
        self.assertIn("<td>OrderBook</td>", got["domain"])
        self.assertIn("This model has no process.md", got["missing"])

    def test_sub_processes_tab_plays_each_sub_scene(self):
        got = self.run_js(self.build(), top=["docsMarkup", "01", "subs"], leaf=["docsMarkup", "01/01", "subs"])
        self.assertIn('<a href="#" data-scene="01/01" data-tab="scene">▶ Intake</a>', got["top"])
        self.assertIn("No sub-processes", got["leaf"])
        self.assertIn('Part of <a href="#" data-scene="01" data-tab="scene">Order Handling</a>', got["leaf"])


if __name__ == "__main__":
    unittest.main()
