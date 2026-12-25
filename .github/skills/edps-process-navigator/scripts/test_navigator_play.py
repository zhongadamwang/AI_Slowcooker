"""Tests for assets/navigator-play.js (frames, choices, what each frame shows) and navigator-page.js's frameMarkup.

They run under Node.js and skip when `node` is not installed. Scenes come from small orgModels the tests write;
nothing depends on this repository's orgModel.
"""
import json
import shutil
import subprocess
import unittest

import check_figures
from build_navigator_page import ASSETS
from test_scene_data import OrgModel

NODE = shutil.which("node")
PLAY = ASSETS / "navigator-play.js"

RUN_JS = r"""
const [play, core, set, stage, page] = process.argv.slice(1);
const P = require(play);
const req = JSON.parse(require("fs").readFileSync(0, "utf8"));
const out = {};
for (const [name, call] of Object.entries(req.calls)) {
  const [fn, ...args] = call;
  if (fn === "frameMarkup") {
    const F = require(core).load(require(set));
    const S = require(stage);
    const v = P.view(req.scene, args[0], args[1]);
    out[name] = require(page).frameMarkup(v, S.layout(req.scene), F, req.scene);
  } else if (fn === "dwell" || fn === "pointOn") {
    out[name] = P[fn](...args);
  } else {
    out[name] = P[fn](req.scene, ...args);
  }
}
console.log(JSON.stringify(out));
"""


@unittest.skipUnless(NODE, "node is not installed")
class PlayTest(OrgModel, unittest.TestCase):
    def run_js(self, scene, **calls):
        res = subprocess.run([NODE, "-e", RUN_JS, str(PLAY), str(check_figures.CORE), str(check_figures.DEFAULT_SET),
                              str(ASSETS / "navigator-stage.js"), str(ASSETS / "navigator-page.js")],
                             input=json.dumps({"scene": scene, "calls": calls}), capture_output=True, text=True, timeout=60)
        if res.returncode != 0:
            raise AssertionError(res.stderr)
        return json.loads(res.stdout)

    def setUp(self):
        super().setUp()
        self.scene = self.scene_of(self.build(), "01")

    def scene_of(self, doc, sid):
        return next(s for s in doc["scenes"] if s["id"] == sid)

    @staticmethod
    def names(frames):
        return [f"c{f['block']}" if f["type"] == "choice" else f"s{f['n']}" for f in frames]

    def test_defaults_take_the_else_branch_and_play_options(self):
        got = self.run_js(self.scene, d=["defaults"])["d"]
        self.assertEqual(got, {"b1": 1, "b2": 0})

    def test_frames_follow_the_choices(self):
        got = self.run_js(self.scene, default=["frames", {}], first=["frames", {"b1": 0}], skip=["frames", {"b1": 0, "b2": -1}])
        self.assertEqual(self.names(got["default"]), ["s0", "s1", "cb1", "s4", "s5", "s6"])
        self.assertEqual(self.names(got["first"]), ["s0", "s1", "cb1", "s2", "cb2", "s3", "s5", "s6"])
        self.assertEqual(self.names(got["skip"]), ["s0", "s1", "cb1", "s2", "cb2", "s5", "s6"])

    def test_every_message_can_be_reached(self):
        for n in range(len(self.scene["steps"])):
            choices = self.run_js(self.scene, c=["choicesFor", n])["c"]
            frames = self.run_js(self.scene, f=["frames", choices])["f"]
            self.assertIn(f"s{n}", self.names(frames), (n, choices))

    def test_choice_frame_offers_the_branches(self):
        got = self.run_js(self.scene, alt=["view", {}, 2], opt=["view", {"b1": 0}, 4])
        self.assertEqual(got["alt"]["kind"], "choice")
        self.assertEqual([(o["label"], o["steps"], o["chosen"]) for o in got["alt"]["options"]],
                         [("Order is complete", 2, False), ("Something is missing", 1, True)])
        self.assertEqual([(o["label"], o["branch"], o["chosen"]) for o in got["opt"]["options"]],
                         [("Rush order: play it", 0, True), ("Skip", -1, False)])

    def test_item_shown_is_the_one_in_the_scene_data(self):
        frames = self.run_js(self.scene, f=["frames", {"b1": 0}])["f"]
        for i, f in enumerate(frames):
            if f["type"] != "step":
                continue
            step = self.scene["steps"][f["n"]]
            v = self.run_js(self.scene, v=["view", {"b1": 0}, i])["v"]
            moved = [it for it in step["items"] if it["role"] in ("in", "out")]
            if moved:
                self.assertEqual(v["items"], moved)
                self.assertEqual(v["kind"], moved[0]["role"])

    def test_reply_carries_only_what_was_played(self):
        taken = self.run_js(self.scene, v=["view", {"b1": 0}, 7])["v"]
        self.assertEqual((taken["text"], [it["entity"] for it in taken["items"]]), ("Order taken", ["OrderBook"]))
        other = self.run_js(self.scene, v=["view", {}, 5])["v"]
        self.assertEqual((other["text"], other["items"]), ("Order taken", []))

    def test_new_badges_and_loop_badge(self):
        got = self.run_js(self.scene, before=["view", {"b1": 0}, 2], after=["view", {"b1": 0}, 3],
                          loop=["view", {"b1": 0}, 6])
        self.assertEqual(got["before"]["written"], [])
        self.assertEqual(got["after"]["written"], ["OrderBook"])
        self.assertEqual(got["loop"]["loops"], ["Each line"])
        self.assertEqual(got["after"]["loops"], [])

    def test_forward_then_back_returns_to_the_first_state(self):
        n = len(self.run_js(self.scene, f=["frames", {"b1": 0}])["f"])
        calls = {f"v{i}": ["view", {"b1": 0}, i] for i in range(n)}
        forward = self.run_js(self.scene, **calls)
        back = self.run_js(self.scene, **{k: calls[k] for k in reversed(list(calls))})
        self.assertEqual(back["v0"], forward["v0"])
        self.assertEqual([forward[f"v{i}"] for i in range(n)], [back[f"v{i}"] for i in range(n)])

    def test_input_arrow_starts_at_the_entity(self):
        # step 5 "Read the line": Billing reads OrderBook, so the item travels from OrderBook to Billing
        got = self.run_js(self.scene, v=["view", {}, 4], m=["frameMarkup", {}, 4])
        self.assertEqual(got["v"]["travel"], ["OrderBook", "Billing"])
        self.assertIn('stroke="var(--input)"', got["m"]["msg"])
        self.assertEqual(got["m"]["spots"].count("<ellipse"), 2)

    def test_items_travel_along_the_arc(self):
        arc = {"x1": 100, "y1": 300, "cx": 200, "cy": 100, "x2": 300, "y2": 300}
        got = self.run_js(self.scene, a=["pointOn", arc, 0], b=["pointOn", arc, 0.5], c=["pointOn", arc, 1])
        self.assertEqual(got["a"], {"x": 100, "y": 300})
        self.assertEqual(got["b"], {"x": 200, "y": 200})  # the top of the arc, where the item rests
        self.assertEqual(got["c"], {"x": 300, "y": 300})
        markup = self.run_js(self.scene, m=["frameMarkup", {}, 4])["m"]
        self.assertEqual(set(markup["arc"]), {"x1", "y1", "cx", "cy", "x2", "y2"})
        self.assertIn('class="moving"', markup["msg"])

    def test_dwell_follows_speed_and_caption(self):
        step = {"kind": "in", "text": "Read the line"}
        long = {"kind": "in", "text": "Read every line of the order and check each one against the price list"}
        got = self.run_js(self.scene, one=["dwell", step, 1], two=["dwell", step, 2], long=["dwell", long, 1],
                          choice=["dwell", {"kind": "choice"}, 1], none=["dwell", {"kind": "none"}, 1])
        self.assertEqual(got["two"] * 2, got["one"])
        self.assertGreater(got["long"], got["one"])
        self.assertGreater(got["choice"], 0)
        self.assertEqual(got["none"], 0)

    def test_empty_scene_has_no_frames(self):
        self.write("01/01/collaboration.md", "# 01 - Intake\n\nNo diagram yet.\n")
        scene = self.scene_of(self.build(), "01/01")
        got = self.run_js(scene, f=["frames", {}], v=["view", {}, 0])
        self.assertEqual((got["f"], got["v"]["kind"]), ([], "none"))


if __name__ == "__main__":
    unittest.main()
