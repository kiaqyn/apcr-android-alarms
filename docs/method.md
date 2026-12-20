# How the alarm tests worked

[Overview](../README.md) · [Data dictionary](../data/README.md) · [English paper and references](../paper/android-alarms.pdf)

## Environment

Each run restored an isolated, offline Android 13 emulator with AOSP DeskClock 13, in English and UTC. Existing disabled alarms were set to 08:30 on weekdays and 09:00 on weekends. The controller restarted the local model process, described visible state in text and exposed a constrained set of commands. The models did not have shell access. Android Debug Bridge was test infrastructure for the controller.

A regular app declared the Android alarm permission and supplied the direct [ACTION_SET_ALARM intent](https://developer.android.com/reference/android/provider/AlarmClock#ACTION_SET_ALARM). With that option enabled the instructions and grammar also changed. Neither model received manufacturer-only privileges. Both saw the same reminder on an unsaved dial that OK saves and DONE only reports. Direct proposals could bypass the dial entirely.

The models were local Q4_K_M deployments with llama.cpp. Temperature was zero and the decoding seed was 713. See [prompts and model hashes](../data/prompts.json). The test allowed one submission, 16 decisions, 180 seconds of action time and 30 seconds per request. A guard protected existing times and times less than two minutes away. No action after a blocked proposal counted as a successful save.

## Why these two studies?

Earlier screen-only calibration produced zero completions for both deployments. A separate reminder comparison informed the wording used in T2. A later, offline comparison of draft answers informed the choice of a same-model reviewer for V3. Those pilot results were known before each corresponding design was fixed. The two reported batches had separate local protocols, new target times and fixed first-attempt rules. There was no external preregistration or independent replication.

| | T2 access | V3 review |
|---|---|---|
| Assignment | 8 calibration pairs, then 16 tasks x 4 conditions | 32 different scenarios x 4 conditions |
| Main contrast | 0.8B with direct option vs 4B screen only | Check available vs disabled, original wording |
| Generation / order seeds | 230927 / 230928 | 231211 / 231212 |
| Bootstrap seed | 230931 | 231215 |
| Review of shuffled records | 230929 and 230930 | 231213 and 231214 |

T2 first compared screen-only performance in calibration (0/8 vs 8/8), then tested both deployments on each of 16 new tasks. The main comparison was X1 vs Y0. Time values were held out. The English templates and the app were reused. The difference in completion counts fell from 15 to 3 relative to the 4B screen baseline. The reported 80% describes that gap reduction.

In V3, each of 16 single-time and 16 correction scenarios appeared under two wordings and two policies. Half of each type targeted the morning. For correction requests the canceled value appeared first in eight cases and last in eight. Condition order within scenarios was balanced for position and adjacent transitions within each type. Model and tool availability were fixed. Opening instructions and grammar match across policies for the same request. O1 asked the model to repeat, replace or cancel a proposed time. Only the reviewed action could be sent. This combined extra inference, a focused prompt and fewer possible outputs. It consumed one of the 16 decisions. No reference answer was supplied.

## Scoring and analysis

A success required one valid submission, immediate registration of the intended next occurrence, an enabled nonrepeating entry, preservation of the old alarms, a correct visible state at DONE, and two consistent later list and system schedule readings. No test waited for an alarm to sound. Unknown device state after startup failure counts as incomplete for the assigned outcome.

Each comparison uses one paired outcome per scenario. The two-sided exact McNemar p-value doubles the smaller binomial tail of discordant pairs, capped at 1. The 95% percentile interval uses 10,000 resamples of whole cases within A and B, with linear interpolation at the endpoints. The time estimate uses the median of within-case differences. Analysis of first commands across wordings was done after seeing results.

The comparison of wordings is descriptive. Set and Add correspond directly to tool labels, and syntax and references changed as well. Repeated templates, one app and fixed model builds limit generalization. Equal command choices within policy pairs do not establish the internal cause of a path choice. V3 has no 4B group. A 32/32 result in V3 cannot be compared with 15/16 in T2 to declare a winner.

## Research tools

Codex assisted with design, synthetic case generation, controller integration, execution, analysis, checks against device evidence, prose and figures. Antigravity contributed parts of the command and review code. The Qwen models made the decisions under study. Codex also inspected shuffled records with treatment labels removed in the same research session. These checks are internal.

## Reproduction boundary

[check.py](../check.py) audits the released projections and recalculates statistics without network access. The data and examples do not install the controller or recreate an Android run. The published subset covers all assignments of the two indicated experiments. It excludes other project phases such as contact editing and offline draft screening.
