"""Audit the published Android alarm records offline with Python 3.10+.

python check.py
python check.py V3 B02
This checks the public data export. It does not run a phone or a model.
"""
from collections import Counter
from pathlib import Path
from statistics import median
import argparse
import csv
import json
import math
import random
import re

DATA = Path(__file__).resolve().parent / "data"
ARMS = {"T2": ("X0", "X1", "Y0", "Y1"), "V3": ("O0", "O1", "P0", "P1")}


def require(ok, note):
    if not ok:
        raise ValueError(note)


def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def counts(pairs, cells):
    return [sum(int(r["success_" + a]) for r in pairs) for a in cells]


def paired(pairs, new, old, seed):
    """Exact McNemar and percentile bootstrap of the mean paired difference."""
    xs = [(p["case_id"], int(p["success_" + new]), int(p["success_" + old])) for p in pairs]
    both, gain, loss, neither = [sum((x, y) == v for _, x, y in xs)
                                 for v in [(1, 1), (1, 0), (0, 1), (0, 0)]]
    n = gain + loss
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(min(gain, loss) + 1)) / 2**n)
    strata = [[a - b for key, a, b in sorted(xs) if key[0] == kind] for kind in "AB"]
    rng = random.Random(seed)
    draws = sorted(100 * sum(rng.choice(group) for group in strata for _ in group) / len(xs)
                   for _ in range(10000))

    def quantile(q):
        j = (len(draws) - 1) * q
        lo, hi = math.floor(j), math.ceil(j)
        return draws[lo] + (j - lo) * (draws[hi] - draws[lo])

    print(f"{new} vs {old}: both={both}, gain={gain}, loss={loss}, neither={neither}")
    print(f"  Difference {100 * (gain-loss)/len(xs):+.3f} percentage points; "
          f"95% interval [{quantile(.025):+.2f}, {quantile(.975):+.2f}]; exact p={p}")


def read_time(command):
    op, hr, minute, half = command.split()
    require(op == "SET" and half in {"AM", "PM"}, "SET required")
    return f"{int(hr) % 12 + 12 * (half == 'PM'):02d}:{minute}"


def audit():
    pairs = {"T2": rows("access-pairs.csv"), "V3": rows("review-pairs.csv")}
    traces = rows("attempts.csv")
    prompts = json.loads((DATA / "prompts.json").read_text(encoding="utf-8"))
    require("[REQUEST]" in prompts["start"]["prompt"] and
            "[PROPOSAL]" in prompts["check"]["prompt"], "Input templates")
    lookup = {(r["study"], r["case_id"], r["arm"]): r for r in traces}
    require(len(lookup) == len(traces) == 208, "Expected 208 unique assignments")
    expected = set()
    for study, seq in pairs.items():
        keys = ([f"K{i:02}" for i in range(1, 9)] if study == "T2" else [])
        keys += [f"{s}{i:02}" for s in "AB" for i in range(1, 9 if study == "T2" else 17)]
        require(sorted(p["case_id"] for p in seq) == sorted(keys), study + " IDs")
        size = 80 if study == "T2" else 128
        require([int(r["sequence"]) for r in traces if r["study"] == study] ==
                list(range(1, size + 1)), study + " dispatch order")
        for pair in seq:
            case = pair["case_id"]
            cal = case.startswith("K")
            if study == "T2":
                require(pair["stage"] == ("calibration" if cal else "main"), case)
            for arm in ARMS[study]:
                uid = study, case, arm
                if cal and arm[1] == "1":
                    require(pair["success_" + arm] == "" and pair["result_" + arm] == "NOT_ASSIGNED", uid)
                    continue
                expected.add(uid)
                t = lookup[uid]
                require(t["goal"] == pair["goal"] and t["completed"] == pair["success_" + arm], uid)
                if uid == ("V3", "B01", "P0"):
                    require(t["sequence"] == "51" and t["observed"] == t["completed"] == "0"
                            and pair["path_P0"] == "NO_OBSERVATION", uid)
                    known = {"study", "sequence", "case_id", "arm", "observed", "completed", "goal"}
                    require(not any(value for key, value in t.items() if key not in known),
                            "Unknown device evidence must remain blank")
                    continue
                require(t["observed"] == "1" and t["prior_intact"] == "1", uid)
                cmds = t["commands"].split(" | ")
                require(1 <= len(cmds) <= 16 and all(cmds) and math.isfinite(float(t["action_seconds"]))
                        and float(t["action_seconds"]) > 0, uid)
                done = cmds[-1] == "DONE"
                check = arm == "O1"
                require(t["reported_done"] == str(int(done)) and t["reviewed"] == str(int(check)), uid)
                sent = t["sent"]
                require(all(t[k] == sent for k in ("immediate_next", "list_1", "list_2", "next_1", "next_2")), uid)
                valid = sent == pair["goal"] and bool(sent)
                require(t["target_epoch_match"] == str(int(valid)), uid)
                require(t["target_visible_at_done"] == str(int(valid and done)), uid)
                require(t["completed"] == str(int(valid and done)), uid)
                require(t["wrong_report"] == str(int(done and not valid)), uid)
                state = "target" if valid else ("wrong_time" if sent else "unchanged")
                require(t["final_state"] == state, uid)
                require(bool(t["blocked_time"]) == (uid == ("T2", "B03", "X1")), uid)
                if t["blocked_time"]:
                    require(not sent and not done and read_time(cmds[0]) == t["blocked_time"] == "08:30", uid)
                if study == "V3" and arm[0] == "O":
                    require(len(cmds) == 2 + check and done and read_time(cmds[0]) == pair["first_O"], uid)
                    require(read_time(cmds[-2]) == sent == pair["written_" + arm], uid)
                elif study == "V3":
                    require(cmds in (["ADD", "DONE"], ["ADD"] + ["WAIT"] * 15) and not sent, uid)
                    require(pair["path_" + arm] == ("ADD_DONE" if done else "ADD_WAIT15"), uid)
                else:
                    if arm == "X1":
                        require(read_time(cmds[0]) == (sent or t["blocked_time"]), uid)
                        label = "BLOCKED" if t["blocked_time"] else ("SET_OK" if valid else "SET_WRONG")
                    else:
                        require(cmds[0] == "ADD" and ("OK" in cmds) == bool(sent), uid)
                        label = "GUI_OK" if valid else ("NO_WRITE_CLAIM" if done else "NO_WRITE")
                    require(pair["result_" + arm] == label, uid)
    require(expected == set(lookup), "Unexpected assignment")
    for pair in pairs["T2"]:
        if pair["stage"] == "main":
            y0, y1 = (lookup["T2", pair["case_id"], code]["commands"] for code in ("Y0", "Y1"))
            require(y0 == y1, "The two 4B command histories differ")
    for pair in pairs["V3"]:
        request = pair["instruction_O"]
        rewrite = pair["instruction_P"]
        require("Set " in request and "Add " in rewrite, "Wording families")
        if pair["case_id"] == "B02":
            packet = prompts["check"]["prompt"].replace("[REQUEST]", request)
            draft = lookup["V3", "B02", "O1"]["commands"].split(" | ")[0]
            require(packet.replace("[PROPOSAL]", draft) ==
                    prompts["example_B02_O1_second_step"]["prompt"], "B02 review input")
            require(rewrite in prompts["example_B02_P1_second_step"]["prompt"], "B02 dial input")
    return pairs, lookup


def report(pairs, records):
    access = [p for p in pairs["T2"] if p["stage"] == "main"]
    cal = [p for p in pairs["T2"] if p["stage"] == "calibration"]
    print("T2 calibration X0, Y0:", counts(cal, ("X0", "Y0")), "of", len(cal))
    small, direct, large, both = counts(access, ARMS["T2"])
    print("T2 main X0, X1, Y0, Y1:", [small, direct, large, both], "of", len(access))
    print(f"  Initial gap {large-small}, remaining gap {large-direct}, "
          f"fraction closed {(direct-small)/(large-small):.0%}")
    print("  X1:", dict(Counter(r["result_X1"] for r in access)))
    paired(access, "X1", "Y0", 230931)
    review = pairs["V3"]
    print("\nV3 completion O0, O1, P0, P1:", counts(review, ARMS["V3"]), "of", len(review))
    v = [r for r in records.values() if r["study"] == "V3"]
    observed = [r for r in v if r["observed"] == "1"]
    print("  Observed", len(observed), "of", len(v), "assignments")
    print("  Checks run O1, P1:", [sum(r["reviewed"] == "1" and r["arm"] == a for r in v)
                                   for a in ("O1", "P1")])
    print("  Rewrites:", dict(Counter(p["path_" + a] for p in review for a in ("P0", "P1"))))
    print("  Wrong original writes:", [p["case_id"] for p in review if p["written_O0"] != p["goal"]])
    paired(review, "O1", "O0", 231215)
    def t(p, a):
        return records["V3", p["case_id"], a]
    print("  Median paired action-time change (s):", round(median(
        float(t(p, "O1")["action_seconds"]) - float(t(p, "O0")["action_seconds"]) for p in review), 2))
    whole = [p for p in review if all(t(p, a)["observed"] == "1" for a in ARMS["V3"])]
    print("  Complete quartets only:", counts(whole, ARMS["V3"]), "of", len(whole))
    print("\nAll", len(records), "assignments checked against the exported records.")


def show(study, case, pairs, records):
    row = next((p for p in pairs[study] if p["case_id"] == case), None)
    if not row:
        raise SystemExit("Unknown case for this study. Try V3 B02 or T2 B03.")
    print(study, case, "target", row["goal"], "canceled", row["cancelled"] or "none")
    for k, v in row.items():
        if k.startswith("instruction"):
            print(k, v)
    for a in ARMS[study]:
        r = records.get((study, case, a))
        if not r:
            continue
        if r["observed"] == "0":
            print(a, "Startup interrupted. No observations. Counted as incomplete.")
            continue
        print(a, re.sub(r"(?: \| WAIT){15}$", " | WAIT x15", r["commands"]))
        print("  Blocked:", r["blocked_time"] or "-", "sent:", r["sent"] or "-",
              "saved:", r["list_2"] or "-", "next:", r["next_2"] or "-",
              "state:", r["final_state"], "complete:", r["completed"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", nargs="?", choices=sorted(ARMS))
    parser.add_argument("case", nargs="?")
    args = parser.parse_args()
    if bool(args.study) != bool(args.case):
        parser.error("Provide both a study and a case, or neither.")
    studies, idx = audit()
    if args.study:
        show(args.study, args.case.upper(), studies, idx)
    else:
        report(studies, idx)
