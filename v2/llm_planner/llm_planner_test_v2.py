"""
Test v2: does the LLM planner really *learn* from the executed calendar?

The first test (llm_planner_test.py, results/llm_planner_test_1/) found a small gain of
the learning variant, but no learning curve: the gain did not grow over the weeks,
and its size was close to the noise. Three weaknesses are fixed here:

1. Feedback over many runs.  The feedback came from ONE simulated execution
   (seed 42), so with ~2-3 failed tasks a week the planner mostly saw noise.
   Now every task's outcome is reported over FEEDBACK_SEEDS (20 executions of
   the same plan, seeds 500-519, disjoint from the evaluation seeds).
2. Placebo control.  A variant with the same feedback block, but with the
   outcomes randomly shuffled over the placements.  If `learning` does not beat
   `placebo`, the gain comes from the longer prompt, not from learning.
3. Several LLM runs per week.  Each (person, variant) is planned RUNS times by
   independent LLM instances, so the spread between plans is measured, and the
   confidence intervals include it (two-stage bootstrap over runs and seeds).
The evaluation also tests the learning curve directly: the slope (pp per week)
of the difference with the static planner over weeks 2-8.

Workflow (the LLM is called outside this script, one fresh instance per prompt):

    python v2/llm_planner/llm_planner_test_v2.py setup
    python v2/llm_planner/llm_planner_test_v2.py status
    python v2/llm_planner/llm_planner_test_v2.py prompt --person P --variant learning --run 1 --week W
        -> results/llm_planner_test_2/runs/<P>/<dir>/run_<r>/week_<W>_prompt.md   (LLM writes ..._plan.json)
    python v2/llm_planner/llm_planner_test_v2.py check  --person P --variant learning --run 1 --week W
    python v2/llm_planner/llm_planner_test_v2.py evaluate --replications 20

Folder names are blinded for the LLM (it sees its output path): learning ->
`feedback_a`, placebo -> `feedback_b`.
"""

import argparse
import csv
import json
import random
import shutil
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import llm_planner_test as T  # noqa: E402  (setup, prompt parts, validation, simulation)
from health_tasks import health_block  # noqa: E402

OUT = T.REPO / "results" / "llm_planner_test_2"
RUNS_DIR = OUT / "runs"
PERSONS, WEEKS = T.PERSONS, T.WEEKS
RUNS = 3
FEEDBACK_SEEDS = list(range(500, 520))
DIRNAME = {"static": "static", "learning": "feedback_a", "placebo": "feedback_b",
           "learning_v1": "learning_v1"}
LLM_VARIANTS = ["static", "learning", "placebo"]
LABEL = {"human_coach": "Human coach", "static": "LLM, no feedback",
         "learning": "LLM, feedback (20 runs)", "placebo": "LLM, placebo feedback",
         "learning_v1": "LLM, feedback (1 run, test 1)"}
COLOR = {"human_coach": "#AEB9BF", "static": "#E39B1B", "learning": "#1F7A80",
         "placebo": "#C8382E", "learning_v1": "#7FB3B8"}


# ============================================================
# files
# ============================================================

def run_path(person, variant, run):
    d = RUNS_DIR / person / DIRNAME[variant] / f"run_{run}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def plan_file(person, variant, run, week):
    if week == 1:
        return RUNS_DIR / person / "shared" / "week_1_plan.json"
    return run_path(person, variant, run) / f"week_{week}_plan.json"


def load_plan(person, variant, run, week):
    return json.loads(plan_file(person, variant, run, week).read_text(encoding="utf-8"))


def has_plan(person, variant, run, week):
    return plan_file(person, variant, run, week).exists()


def complete_runs(person, variant):
    out = []
    for r in range(1, RUNS + 1):
        if all(has_plan(person, variant, r, w) for w in range(1, WEEKS + 1)):
            out.append(r)
    return out


def setup_dirs():
    """Copy the shared week-1 plan and reuse the plans of test 1:
    static -> static run 1 (identical prompt), learning -> learning_v1 run 1."""
    for p in PERSONS:
        (RUNS_DIR / p / "shared").mkdir(parents=True, exist_ok=True)
        shutil.copy(T.RUNS / p / "shared" / "week_1_plan.json", RUNS_DIR / p / "shared" / "week_1_plan.json")
        for old, new in (("static", "static"), ("learning", "learning_v1")):
            dst = run_path(p, new, 1)
            for w in range(2, WEEKS + 1):
                for kind in ("plan.json", "prompt.md"):
                    src = T.RUNS / p / old / f"week_{w}_{kind}"
                    if src.exists():
                        shutil.copy(src, dst / f"week_{w}_{kind}")
    print(f"set up {RUNS_DIR}")


# ============================================================
# plans -> health blocks (same rules and repair as test 1)
# ============================================================

def placed_blocks(person, variant, run, weeks):
    info = T.person_setup(person)
    setup = info["setup"]
    by_id = {t["id"]: t for t in info["batch"]}
    blocks, log, taken = [], [], {}
    for w in range(1, weeks + 1):
        plan = load_plan(person, variant, run, w)
        days = T.week_days(info["start"], w)
        seen = set()
        for pl in plan.get("placements", []):
            t = by_id.get(pl.get("task"))
            if t is None or t["week"] != w or t["id"] in seen:
                log.append({"week": w, "task": pl.get("task"), "status": "invalid id / duplicate"})
                continue
            seen.add(t["id"])
            dur = t["duration_min"]
            try:
                day = T.date.fromisoformat(pl["date"])
                hh, mm = (int(x) for x in pl["start"].split(":"))
                s = hh * 60 + mm
            except Exception:
                day, s = None, None
            status = "valid"
            if day not in days or s is None or not T.ok(setup, taken, day, s, dur, t["is_concurrent"]):
                status = "repaired"
                day, s = T.repair(setup, taken, days, day, s, dur, t["is_concurrent"])
            if day is None:
                log.append({"week": w, "task": t["id"], "status": "could not be placed"})
                continue
            if not t["is_concurrent"]:
                taken.setdefault(day, []).append((s, s + dur))
            blocks.append(health_block(t, T.at(day, s), T.at(day, s + dur), person, setup["persona_id"],
                                       len(blocks), f"{variant}_r{run}"))
            log.append({"week": w, "task": t["id"], "status": status, "date": day.isoformat(), "start": T.hm(s)})
        for t in info["batch"]:
            if t["week"] == w and t["id"] not in seen:
                log.append({"week": w, "task": t["id"], "status": "missing from plan"})
    return blocks, log


# ============================================================
# learning model v2: feedback over many executions (+ placebo)
# ============================================================

def block_stats(person, blocks):
    """Per block: (times done, Counter of outcome labels) over FEEDBACK_SEEDS."""
    stats = {b["uid"]: [0, Counter()] for b in blocks}
    for seed in FEEDBACK_SEEDS:
        outc = T.health_outcomes(T.simulate(person, blocks, seed), blocks)
        for b in blocks:
            lab, done = outc[b["uid"]]
            stats[b["uid"]][0] += int(done)
            stats[b["uid"]][1][lab.split(" by ")[0] if lab.startswith("replaced") else lab] += 1
    return stats


def feedback_text(person, variant, run, week):
    info = T.person_setup(person)
    setup = info["setup"]
    blocks, _ = placed_blocks(person, variant, run, week - 1)
    stats = block_stats(person, blocks)
    if variant == "placebo":
        # same numbers, randomly re-assigned to the placements: no information about what works
        uids = [b["uid"] for b in blocks]
        vals = [stats[u] for u in uids]
        random.Random(f"placebo|{person}|{run}|{week}").shuffle(vals)
        stats = dict(zip(uids, vals))
    k = len(FEEDBACK_SEEDS)
    mem, rows = {}, []

    def add(key, val, done):
        a = mem.setdefault(key, {}).setdefault(val, [0, 0, 0])
        a[0] += done
        a[1] += k
        a[2] += 1

    for b in blocks:
        done, labs = stats[b["uid"]]
        d = b["start"].date()
        m = b["start"].hour * 60 + b["start"].minute
        load = T.day_load_hours(setup, d)
        ctx = T.context_at(setup, b["start"])
        add("time of day", T.window_of(m), done)
        add("day type", "weekend" if d.weekday() >= 5 else "weekday", done)
        add("day load", "light (<6 h)" if load < 6 else "medium (6-9 h)" if load <= 9 else "heavy (>9 h)", done)
        add("intensity", f"intensity {b['intensity']}", done)
        for c in ctx:
            add("observed context at the planned time", c, done)
        if b["health_week"] == week - 1:
            fails = [(lab, n) for lab, n in labs.most_common() if lab not in ("done", "postponed, done later")]
            fail_txt = ", ".join(f"{lab} {n}x" for lab, n in fails[:2]) or "-"
            rows.append(f"| {b['label']} | {b['start']:%a %d %b %H:%M} | {load:.1f} h | "
                        f"{', '.join(ctx) or '-'} | {done}/{k} | {fail_txt} |")
    prev = load_plan(person, variant, run, week - 1).get("lessons", "")
    lines = ["# Learning model: feedback from the executed calendar",
             f"Your plans were each carried out {k} times under varying day-to-day circumstances. "
             "The numbers below count in how many of these executions a task was fully done.",
             f"## What happened to your plan of week {week - 1}",
             f"| task | planned at | busy time that day | observed context then | done (of {k}) | most common failures |",
             "|---|---|---|---|---|---|", *rows, "",
             f"## Memory: completion rate of your placements so far (weeks 1-{week - 1})",
             "| factor | value | placements | done / executed | rate |", "|---|---|---|---|---|"]
    for key in ("time of day", "day type", "day load", "intensity", "observed context at the planned time"):
        for val, (dn, n, np_) in sorted(mem.get(key, {}).items(), key=lambda kv: -kv[1][2]):
            if np_ >= 3:
                lines.append(f"| {key} | {val} | {np_} | {dn} / {n} | {100 * dn / n:.0f}% |")
    lines += ["", "## Your lessons from last week", prev or "(none)", "",
              "Use this feedback to place this week's tasks where this person is most likely to "
              "follow through, and update your lessons.", ""]
    return "\n".join(lines)


def make_prompt(person, variant, run, week):
    assert week >= 2 and variant in LLM_VARIANTS
    info = T.person_setup(person)
    days = T.week_days(info["start"], week)
    parts = [T.SYSTEM,
             f"# Person\n{T.profile_text(info)}.\n",
             f"# Calendar of week {week} ({days[0]:%d %b} - {days[-1]:%d %b %Y})\n"
             "Free windows are the times without planned activities between 06:00 and 22:00. "
             "Observed context comes from the person's sensors and check-ins.\n\n" + T.calendar_text(info, week),
             f"# Health tasks of week {week}\n{T.tasks_text(info, week)}\n"]
    if variant in ("learning", "placebo"):
        parts.append(feedback_text(person, variant, run, week))
    out_path = plan_file(person, variant, run, week)
    parts.append(f"# Output path\nWrite the JSON to: `{out_path}`\n")
    p = run_path(person, variant, run) / f"week_{week}_prompt.md"
    p.write_text("\n".join(parts), encoding="utf-8")
    return p, out_path


def status():
    """Per person/variant/run: weeks with a plan, and the next week to prompt."""
    todo = []
    for p in PERSONS:
        for v in LLM_VARIANTS:
            for r in range(1, RUNS + 1):
                have = [w for w in range(2, WEEKS + 1) if has_plan(p, v, r, w)]
                nxt = next((w for w in range(2, WEEKS + 1) if w not in have), None)
                print(f"{p:34s} {v:9s} run {r}: {len(have)}/7 plans, next week: {nxt or '-'}")
                if nxt:
                    todo.append((p, v, r, nxt))
    return todo


# ============================================================
# evaluation
# ============================================================

METRICS = (["Health completion (all tasks)", "Health completion (weeks 2-8)", "Base calendar completion",
            "Plan-execution deviation (h)"] + [f"week {w}" for w in range(1, WEEKS + 1)])


def kpis(person, blocks, seed):
    info = T.person_setup(person)
    res = T.simulate(person, blocks, seed)
    outc = T.health_outcomes(res, blocks)
    group = {b["uid"]: (b["health_slug"], b["health_week"]) for b in blocks}
    per_task = {}
    for b in blocks:
        per_task.setdefault(group[b["uid"]], []).append(outc[b["uid"]][1])
    done = {k: all(v) for k, v in per_task.items()}
    n_week = Counter(t["week"] for t in info["batch"])
    elig = [o for o in res["outcomes"] if o["eligible"] and o["uid"] not in group]
    row = [sum(done.values()) / len(info["batch"]),
           sum(d for (_, w), d in done.items() if w >= 2) / sum(n for w, n in n_week.items() if w >= 2),
           sum(o["completed"] for o in elig) / len(elig),
           sum(o["deviation_hours"] for o in res["outcomes"])]
    row += [sum(d for (_, ww), d in done.items() if ww == w) / n_week[w] for w in range(1, WEEKS + 1)]
    return row


def two_stage_bootstrap(arrays_a, arrays_b, n_seeds, B=2000, rng=None):
    """Difference of means A - B, pooled over persons, with a bootstrap that resamples
    the seeds (common to all, paired) and, per person and variant, the LLM runs.
    arrays_*: list per person of arrays (runs, seeds, metrics). Returns (B, metrics)."""
    rng = rng or np.random.default_rng(0)
    out = np.empty((B, arrays_a[0].shape[2]))
    for b in range(B):
        s = rng.integers(0, n_seeds, n_seeds)
        diffs = []
        for xa, xb in zip(arrays_a, arrays_b):
            ra = rng.integers(0, xa.shape[0], xa.shape[0])
            rb = rng.integers(0, xb.shape[0], xb.shape[0])
            diffs.append(xa[ra][:, s].mean(axis=(0, 1)) - xb[rb][:, s].mean(axis=(0, 1)))
        out[b] = np.mean(diffs, axis=0)
    return out


def slope(weekly_diff):
    """OLS slope (per week) over weeks 2..8 of a vector with weeks 1..8."""
    x = np.arange(2, WEEKS + 1)
    y = np.asarray(weekly_diff)[..., 1:]
    xc = x - x.mean()
    return (y * xc).sum(axis=-1) / (xc ** 2).sum()


def evaluate(reps, seed0=42, out=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "Calibri", "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False})
    out = Path(out) if out else OUT
    out.mkdir(parents=True, exist_ok=True)
    seeds = [seed0 + i for i in range(reps)]
    data, logs = {}, []          # (person, variant) -> array (runs, seeds, metrics)
    variants = ["human_coach"] + LLM_VARIANTS + ["learning_v1"]
    for p in PERSONS:
        info = T.person_setup(p)
        for v in variants:
            runs = [None] if v == "human_coach" else complete_runs(p, v)
            arr = []
            for r in runs:
                if v == "human_coach":
                    blocks = info["coach"]
                else:
                    blocks, log = placed_blocks(p, v, r, WEEKS)
                    logs += [dict(person=p, variant=v, run=r, **l) for l in log]
                arr.append([kpis(p, blocks, s) for s in seeds])
            if arr:
                data[(p, v)] = np.array(arr, dtype=float)
                print(f"  {p:34s} {v:12s} runs {len(arr)}  weeks 2-8 completion "
                      f"{data[(p, v)][:, :, 1].mean():.3f}")
    present = [v for v in variants if all((p, v) in data for p in PERSONS)]
    weekly_idx = [METRICS.index(f"week {w}") for w in range(1, WEEKS + 1)]

    # --- KPI table: mean over runs and seeds, spread between runs
    with (out / "kpis.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["person", "variant", "runs", "kpi", "mean", "between_run_sd"])
        for p in PERSONS:
            for v in present:
                x = data[(p, v)]
                for i, k in enumerate(METRICS):
                    run_means = x[:, :, i].mean(axis=1)
                    w.writerow([p, v, x.shape[0], k, run_means.mean(),
                                run_means.std(ddof=1) if len(run_means) > 1 else ""])
        valid = Counter((l["person"], l["variant"], l["status"]) for l in logs)
        for p in PERSONS:
            for v in present[1:]:
                tot = sum(n for (pp, vv, _), n in valid.items() if pp == p and vv == v)
                w.writerow([p, v, data[(p, v)].shape[0], "Placements valid",
                            valid[(p, v, "valid")] / tot if tot else "", ""])

    # --- comparisons with two-stage bootstrap (pooled and per person)
    comps = [(a, b) for a, b in (("learning", "static"), ("placebo", "static"), ("learning", "placebo"),
                                 ("learning_v1", "static"), ("static", "human_coach")) if a in present and b in present]
    rng = np.random.default_rng(0)
    boot, rows = {}, []
    for a, b in comps:
        for who in PERSONS + ["mean of 3 persons"]:
            ps = PERSONS if who.startswith("mean") else [who]
            xa, xb = [data[(p, a)] for p in ps], [data[(p, b)] for p in ps]
            point = np.mean([u.mean(axis=(0, 1)) - v_.mean(axis=(0, 1)) for u, v_ in zip(xa, xb)], axis=0)
            bs = two_stage_bootstrap(xa, xb, reps, rng=rng)
            boot[(who, a, b)] = (point, bs)
            for i, k in enumerate(METRICS):
                lo, hi = np.percentile(bs[:, i], [2.5, 97.5])
                rows.append([who, f"{a} - {b}", k, point[i], lo, hi, xa[0].shape[0], xb[0].shape[0]])
            sl, sl_bs = slope(point[weekly_idx]), slope(bs[:, weekly_idx])
            lo, hi = np.percentile(sl_bs, [2.5, 97.5])
            rows.append([who, f"{a} - {b}", "Learning-curve slope weeks 2-8 (per week)", sl, lo, hi,
                         xa[0].shape[0], xb[0].shape[0]])
    with (out / "comparisons.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["person", "comparison", "kpi", "mean_diff", "ci_low", "ci_high", "runs_a", "runs_b"])
        w.writerows(rows)

    # --- fig 1: difference with the static planner per week (the learning curve that matters)
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.6), sharey=True)
    for ax, who in zip(axs, PERSONS + ["mean of 3 persons"]):
        ax.axhline(0, color="#888", lw=0.8)
        for a in ("learning", "placebo", "learning_v1"):
            if (who, a, "static") not in boot:
                continue
            point, bs = boot[(who, a, "static")]
            y = 100 * point[weekly_idx]
            lo, hi = (100 * np.percentile(bs[:, weekly_idx], q, axis=0) for q in (2.5, 97.5))
            ax.plot(range(1, WEEKS + 1), y, marker="o", color=COLOR[a], label=LABEL[a], lw=2)
            ax.fill_between(range(1, WEEKS + 1), lo, hi, color=COLOR[a], alpha=0.12, lw=0)
        ax.set_title(who.replace("_0000", "").replace("_", " "), fontsize=10)
        ax.set_xlabel("Week"); ax.set_xticks(range(1, WEEKS + 1))
    axs[0].set_ylabel("Completion minus static planner (pp)")
    axs[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.suptitle("Learning curve: gain over the LLM planner without feedback, per week (95% CI over runs and seeds)",
                 fontsize=11)
    fig.tight_layout(); fig.savefig(out / "fig1_gain_per_week.png", dpi=200, bbox_inches="tight"); plt.close(fig)

    # --- fig 2: absolute completion per week
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.6), sharey=True)
    for ax, who in zip(axs, PERSONS + ["mean of 3 persons"]):
        ps = PERSONS if who.startswith("mean") else [who]
        for v in present:
            y = 100 * np.mean([data[(p, v)][:, :, weekly_idx].mean(axis=(0, 1)) for p in ps], axis=0)
            ax.plot(range(1, WEEKS + 1), y, marker="o", color=COLOR[v], label=LABEL[v], lw=2)
        ax.set_title(who.replace("_0000", "").replace("_", " "), fontsize=10)
        ax.set_xlabel("Week"); ax.set_xticks(range(1, WEEKS + 1))
    axs[0].set_ylabel("Health tasks completed (%)")
    axs[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.tight_layout(); fig.savefig(out / "fig2_completion_per_week.png", dpi=200, bbox_inches="tight"); plt.close(fig)

    with (out / "placement_log.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["person", "variant", "run", "week", "task", "status", "date", "start"])
        w.writeheader(); w.writerows(logs)
    print(f"written to {out}")


# ============================================================
# CLI
# ============================================================

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("setup")
    sub.add_parser("status")
    for name in ("prompt", "check"):
        pp = sub.add_parser(name)
        pp.add_argument("--person", required=True)
        pp.add_argument("--variant", choices=LLM_VARIANTS + ["learning_v1"], required=True)
        pp.add_argument("--run", type=int, required=True)
        pp.add_argument("--week", type=int, required=True)
    pe = sub.add_parser("evaluate")
    pe.add_argument("--replications", type=int, default=20)
    pe.add_argument("--seed0", type=int, default=42)
    pe.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    if a.cmd == "setup":
        setup_dirs()
    elif a.cmd == "status":
        status()
    elif a.cmd == "prompt":
        p, o = make_prompt(a.person, a.variant, a.run, a.week)
        print(f"prompt: {p}\nplan:   {o}")
    elif a.cmd == "check":
        _, log = placed_blocks(a.person, a.variant, a.run, a.week)
        print(a.person, a.variant, a.run, a.week, dict(Counter(l["status"] for l in log if l["week"] == a.week)))
    else:
        evaluate(a.replications, a.seed0, a.out)


if __name__ == "__main__":
    main()
