# Mock

## Purpose
A working mock of the per-level pages for T01, generated from today's single-file pages: the skills' own templates and scripts, fed each level's slice of the real map and scene data. Open any page under [`Model navigation/`](Model%20navigation/org-model-map.html) from disk.

## Contents
- [`build_mock.py`](build_mock.py) — Writes `Model navigation/` from the repository's orgModel and the skills' current assets. The page scripts get a few marked changes (`MOCK-PATCH`) so that moving to another model opens that level's page. Run: `python3 build_mock.py`
- `Model navigation/` — The generated mock: every level of the orgModel, with `shared/` scripts and one `level-data.js` per level
- [`check-mock.mjs`](check-mock.mjs) — Drives Chrome over its DevTools protocol like a user and checks the links between levels and stepping inside and back (13 checks). Run: `node check-mock.mjs "<Chrome executable>" "<absolute path to Model navigation>"`
