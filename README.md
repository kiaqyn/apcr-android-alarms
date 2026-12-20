# Can an Android agent catch a wrong alarm?

[简体中文](README.zh-CN.md) · [Working paper](paper/android-alarms.pdf) · [Read the 32 cases](docs/review-cases.md) · [Check the numbers](#check-the-numbers)

**The request canceled 08:45 and asked for 10:50.** The assistant saved 08:45 and said it was done. With one more decision before sending, the same model caught the error. After a rewrite, it opened the clock dial and saved nothing. Even with checking enabled, the rewritten request never reached it.

![V3 B02. Unchecked, the assistant saved 08:45. Checked, it saved 10:50. Reworded, it saved nothing under either policy.](figures/alarm-case.png)

[Compare the exact requests and four command sequences](docs/review-cases.md#b02). This is one recorded synthetic scenario on an Android 13 emulator. There were no human participants.

## When did the check run?

A local Qwen3.5-0.8B agent could send a time directly (`SET`) or edit it on the clock dial (`ADD`). Only a direct proposal could trigger a second, constrained decision by the same model. The controller sent at most one command to save an alarm. We checked what the clock actually registered.

**V3 · 32 new scenarios, each tried once in four conditions**

| English request | Check available | Check ran | Completed | Other outcomes |
|---|---|---|---|---|
| Original | No | Disabled | 23/32 | 9 wrong alarms |
| Original | Yes | 32/32 | 32/32 | 9 drafts corrected, 23 kept |
| Rewrite | No | Disabled | 0/32 | 26 stalled, 5 false reports, 1 startup interruption |
| Rewrite | Yes | 0/32 | 0/32 | 27 stalled, 5 false reports |

The prespecified comparison was the **first two rows**. The paired gain was 28.125 percentage points (95% stratified bootstrap interval 12.50 to 43.75, exact two-sided McNemar p = 0.00390625). Median paired action time increased by 2.65 seconds. All nine wrong saves had matched what the agent sent. A simple check for agreement with the command would have missed them.

The rewrite comparison is descriptive. All 63 observed rewrite runs opened the dial. The [remaining assignment](docs/review-cases.md#b01) had no model call and unknown device state. There were **zero drafts to review** under the rewrite, so its correction rate conditional on review is undefined.

Every original used “Set” and every rewrite used “Add”, matching the two command names. Length, syntax and references also changed. This experiment cannot isolate one word or estimate failure rates for natural requests.

## Why offer a direct tool?

**T2 · a separate, earlier experiment on 16 paired tasks**

| Model | Screen only | Screen plus optional direct action |
|---|---:|---:|
| Qwen3.5-0.8B | 0/16 | 12/16 |
| Qwen3.5-4B | 15/16 | 15/16 |

The smaller deployment saved three wrong times. A [fourth proposal](docs/access-cases.md#b03) was blocked before dispatch. The larger model used the screen in both conditions. Relative to 4B on screen, the observed gap fell from 15 to 3 tasks. That closes 80% of the initial gap on this set. The smaller model completed **75%** with the tool. The paired comparison had one win and four losses (p = 0.375). It does not establish equivalence.

The intervention bundled an ordinary app permission, command and instructions. We tested no proprietary OS privilege, audible ringing, consumer behavior or phone brand lock-in. The two experiments use different tasks. V3 includes no 4B condition.

## Check the numbers

From this folder with Python 3.10 or newer, run

```sh
python -B check.py
python -B check.py V3 B02
python -B check.py T2 B03
```

The script verifies the exported records, prints paired results and lets you inspect individual cases. It uses the standard library and runs offline. No GPU, Android setup, model or API key is needed. [Expected output](docs/expected.txt) · [Data dictionary](data/README.md) · [Protocol and limitations](docs/method.md)

The repository contains 80 T2 assignments (16 calibration, 64 main) and 128 V3 assignments. [The CSV](data/attempts.csv) includes all first attempts and normalized readings of the alarm list and scheduler. These observations can be audited for consistency. Collecting new observations would require an independent implementation. We do not distribute emulator images, model files or the device controller here.

## A useful counterexample

Would the same agent still switch paths if the commands were named differently? The most informative comparison holds the request fixed and exchanges the labels of the two actions. [How to report a result](CONTRIBUTING.md) · [Prompts and action grammars](data/prompts.json)

APCR is an independent research project. This working report has not been peer reviewed. Codex and Antigravity helped conduct and document the study. [What the tools did](docs/method.md#research-tools).
