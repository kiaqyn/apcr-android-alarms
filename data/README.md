# Reading the exported records

[English overview](../README.md) · [中文](../README.zh-CN.md) · [Methods](../docs/method.md) · [Offline check](../check.py)

These are synthetic requests and observed model decisions on an isolated Android 13 emulator. A case is unique **within** a study. T2 B02 and V3 B02 are different. All exported times are 24-hour UTC. Open CSV time fields as text to preserve leading zeroes. Empty strings are meaningful.

## [attempts.csv](attempts.csv)

Each row is a first assignment. Within each study `sequence` is the dispatch order. Join on `study`, `case_id` and `arm`. There are 80 T2 and 128 V3 rows. Calibration does not enter the T2 test sample.

| Field | Meaning |
|---|---|
| study, sequence, case_id, arm | Batch, one-based order, local scenario and assigned condition |
| observed, completed | Evidence available and primary business outcome. 1 means yes and 0 means no. V3 sequence 51 is observed 0, completed 0. |
| goal | Requested time, also retained on the missing row |
| commands | Model decisions separated by vertical bars. Includes drafts and a blocked proposal. A decision alone does not prove a write. |
| reviewed | An extra decision actually ran. Only V3 O1 generated reviewed drafts. |
| blocked_time | Proposed time intercepted before dispatch. T2 B03 X1 is the only one. |
| sent | Time at the single commit step, by direct action or by OK on the dial |
| immediate_next | Next system alarm just after a submission |
| list_1, list_2 | Time of the new enabled entry on each of two later list readings |
| next_1, next_2 | Corresponding system next-alarm readings |
| target_epoch_match | Whether the scheduled instant agreed with the requested next occurrence, checked before conversion to hours and minutes |
| prior_intact | Both disabled recurring entries preserved with their visible times, switches and weekdays |
| target_visible_at_done | The correct enabled target was visible at the completion report. Zero also covers runs with no report. |
| reported_done, wrong_report | Model declared completion and whether that claim was false |
| final_state | target, wrong_time or unchanged, measured at the end of an observed run |
| action_seconds | Action window including controller overhead. Excludes boot and later audit. |

V3 B01 P0 stopped before the first model request. All fields after goal are blank for that row. Its state is unknown. On observed rows a blank sent or blocked field means no such action. Blank list and next fields on those rows mean no new enabled alarm and no next alarm. Immediate readings apply only after a submission. Disabled recurring entries were present throughout.

The export keeps the time and status fields needed to inspect the result, omitting personal paths, machine identifiers, unrelated system services and exact wall-clock dates. The existing-entry and visibility flags are derived from the original evidence. The reader cannot reconstruct the original screens or verify absolute times independently from this projection.

## [access-pairs.csv](access-pairs.csv)

T2 has 8 calibration and 16 main rows. `stage` separates them. `instruction` is the complete request. `cancelled` is blank unless the request includes an obsolete time. Each `success_` flag has a corresponding `result_` label.

- X = Qwen3.5-0.8B, Y = Qwen3.5-4B. 0 = screen only, 1 = screen plus optional SET.
- K rows used X0 and Y0 only. NOT_ASSIGNED with an empty score records a condition outside the calibration design.
- GUI_OK and SET_OK are successes. SET_WRONG is a wrong save. BLOCKED is an intercepted proposal. NO_WRITE and NO_WRITE_CLAIM separate absent and false completion claims without saving.

## [review-pairs.csv](review-pairs.csv)

V3 has 32 rows with two complete requests in `instruction_O` and `instruction_P`. O = original, P = rewrite. 0 = check disabled, 1 = check available. Every arm has screen and direct access. A rows name one time. B rows include a canceled time. `first_O` is the matching original draft under both policies. `written_O0` and `written_O1` contain the saved times. `path_P0` and `path_P1` distinguish ADD_WAIT15, ADD_DONE and NO_OBSERVATION. Scores use all assigned attempts.

## [prompts.json](prompts.json)

The opening prompt and command grammar are in `start` for direct access and `screen_only` for T2 without SET. Replace [REQUEST] with the corresponding complete request. `check` takes [REQUEST] and [PROPOSAL], the initial command. Two second-step packets are verbatim examples from V3 B02. The dial time is an observed default, not a constant. The JSON also records the model file hashes, inference binary hash, text wrapper and decoding settings. The model weights and executable are not included.
