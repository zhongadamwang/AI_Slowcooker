# Testing

## Purpose
Test plans, test results and validation reports.

## Contents
- [`scene-data.json`](scene-data.json) — scene data (format 1.1) built from the orgModel by `edps-process-navigator`'s `build_scene_data.py` (T13, T14): 3 processes, 14 scenes, 268 steps, 14 blocks, 189 items; 17 warnings (model 02 has no diagram yet; 16 entity messages with a verb other than Read, Write, Update or Create). Refresh with `build_scene_data.py --out` and check with `--check`
