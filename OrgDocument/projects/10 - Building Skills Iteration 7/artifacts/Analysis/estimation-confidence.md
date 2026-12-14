# Estimation Confidence — PRJ-10

## Basis

These estimates are made **without historical data**. Earlier projects recorded estimates but not actual effort, so nothing can be calibrated. The confidence intervals are widened by a factor of 1.5 for that reason.

## Confidence by Task

| Task | Confidence | Main source of uncertainty |
|---|---|---|
| T01 | 75% | Some content fits no child cleanly |
| T02 | 72% | The child split needs rework once drafted |
| T03 | 70% | Decomposition and documentation-automation stubs need manual repair |
| T04 | 68% | Overlap between children takes rework |
| T05 | 68% | Overlap with model 03's maintenance cycle |
| T06 | 60% | Branch needs more children than expected |
| T07 | 70% | A skill rejects a pointer-only model folder |
| T08 | 72% | Old name appears in many project records |
| T09 | 62% | Many findings across the new folders |
| T10 | 75% | The walkthrough asks for structural changes |

## Lowest-Confidence Tasks

- **T04 Model the Initialization, Requirements, Domain and Planning Children** (68%): Four children, about 1.25 days each for six model files and test cases; content partly exists in model 01 today.
- **T05 Model the Change, Compliance and Orchestration Children** (68%): Three children at the same rate as T04; the change and compliance skills are well documented.
- **T06 Model the Design and Visualization Child** (60%): Fifteen skills, the UI prototyping content folded in from model 02, and likely its own children (each a full folder). The largest and least certain task.
- **T09 Validate the Whole Model Tree** (62%): Running five checks is quick; fixing what they find across about 15 folders is the uncertain part.

## What Would Raise Confidence

- T01's inventory: once every item has a destination, re-estimate T04 to T06 from the actual item counts.
- T02's depth decision: the number of Design and Visualization children drives T06, the largest task.
- Record actual effort per task as work proceeds, so the next iteration can calibrate.

## Project Total

Expected 29.82 person-days; 80% interval 26.19 to 33.45; 95% interval 24.27 to 35.37.
