# Testing

## Purpose
Test plans, test results and validation reports.

## Contents
- [`process-navigator.html`](process-navigator.html) — the navigator page built from the orgModel with this organization's figure set (T24); `edps-process-navigator`'s gate checks it and the scene data below
- [`scene-data.json`](scene-data.json) — scene data (format 1.3, with each model's flow and domain model) built from the orgModel by `edps-process-navigator`'s `build_scene_data.py` (T13, T14): 3 processes, 14 scenes, 268 steps, 14 blocks, 213 items (53 inputs, 66 deliverables, 94 carried); one warning (model 02 has no diagram yet). Refresh with `build_scene_data.py --out` and check with `--check`
