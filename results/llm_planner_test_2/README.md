# Test 2: does the LLM planner really learn?

Test 1 (`results/llm_planner_test_1/`) found a gain of about +1 pp for the LLM planner with a learning model, but no learning curve: the gain did not grow over the weeks, and it was about as large as the noise (week 1, with identical plans, already differed by +2.2 pp). This test repeats the experiment with three changes, so that the question can be answered.

Code: `v2/llm_planner/llm_planner_test_v2.py` (prompts, feedback, evaluation) and `v2/llm_planner/run_rounds.py` (calls the LLM).

## What changed compared with test 1

| | Test 1 | Test 2 |
|---|---|---|
| Feedback | one simulated execution (seed 42) | **20 executions** of each plan (seeds 500–519, disjoint from the evaluation seeds); per task "done in x of 20" and the most common failures |
| Control | none | **placebo**: the same feedback block, with the outcomes randomly shuffled over the placements |
| LLM runs | 1 per week | **3 independent runs** per person, variant and week |
| Uncertainty | CI over seeds only | two-stage bootstrap over **runs and seeds** |
| Learning curve | read from the chart | **slope test**: OLS slope (pp per week) of the gain over weeks 2–8, with CI |

Everything else is as in test 1: the same 3 persons, 8 weeks, tasks, prompt (system part, calendar, observed context), plan check and repair, simulation v2, and the shared week-1 plan. The static run 1 is the static plan set of test 1; test 1's learning plans are kept as `learning_v1` for reference.

Plans: 3 persons × 7 weeks × 3 variants × 3 runs = 189, of which 168 new. Each plan was made by a fresh Claude Sonnet instance that only saw its prompt (weeks 2: subagents writing the file; weeks 3–8: the Claude CLI without tools, returning the JSON, which the script saved). The output folders are blinded (`feedback_a` = feedback, `feedback_b` = placebo).

**One reply was discarded.** For the diligent person, feedback run 1, week 7, the LLM returned a cut-off answer (3 of 33 tasks, one with start time "19:60", no lessons). That is a technical failure, not a plan. It and the week-8 plan that was built on it were regenerated; the originals are in `discarded/`. Since then `run_rounds.py` retries any reply that names under 80% of the week's tasks. Smaller omissions (2 tasks in one static plan, 1 in one feedback plan) were kept and count as missing.

## Results (seeds 42–61; held-out seeds 1000–1019 in brackets)

Health completion weeks 2–8, mean over runs and seeds:

| Person | Human coach | LLM, no feedback | LLM, placebo | LLM, feedback (20 runs) |
|---|---|---|---|---|
| Diligent | 82.6% | 86.9% | 87.1% | **89.6%** |
| Student | 80.2% | 85.1% | 84.8% | 84.8% |
| Caregiver | 80.6% | 86.0% | 85.1% | 86.2% |

Spread between the 3 LLM runs (SD of the run means): 0.3–1.1 pp.

Differences, mean of 3 persons, 95% CI over runs and seeds:

| Comparison | Completion weeks 2–8 | Slope of the gain (pp/week) |
|---|---|---|
| No feedback − human coach | **+4.8 pp** (+3.9 to +5.7) [+4.4] | – |
| Placebo − no feedback | −0.3 pp (−1.3 to +0.6) [0.0] | −0.1 (−0.6 to +0.4) [+0.3] |
| Feedback − no feedback | **+0.9 pp** (+0.1 to +1.7) [+0.7 (−0.2 to +1.6)] | +0.1 (−0.3 to +0.5) [+0.4 (−0.1 to +0.8)] |
| Feedback − placebo | **+1.2 pp** (+0.4 to +2.0) [+0.7 (−0.2 to +1.7)] | +0.2 (−0.1 to +0.6) [+0.1] |
| Test-1 feedback − no feedback | +0.7 pp (−0.2 to +1.7) [+0.1] | +0.3 (−0.3 to +0.8) |

Per person, feedback − no feedback: diligent **+2.7 pp** (+1.3 to +4.3) [+1.7 (+0.2 to +3.2)], student −0.3, caregiver +0.2 (both CIs around 0).

![Gain per week](fig1_gain_per_week.png)

![Completion per week](fig2_completion_per_week.png)

## Findings

1. **The LLM planner beats the human-coach schedule** by +4.8 pp (held-out +4.4), at about −2 pp completion of the person's own activities. This confirms test 1, now with 3 LLM runs.
2. **A longer prompt alone does nothing.** The placebo is equal to the planner without feedback (−0.3 pp; 0.0 pp held-out).
3. **The feedback carries some real information, but the gain is small.** Feedback beats placebo by +1.2 pp (held-out +0.7, CI touching 0). The gain comes almost fully from one person: the diligent person (+2.7 pp, held-out +1.7, both significant). For the student and the caregiver there is no gain.
4. **There is no learning curve.** The gain appears from week 3 on and then stays level; the slope is +0.1 pp per week (CI −0.3 to +0.5), held-out +0.4 (−0.1 to +0.8). The planner adjusts once to what it sees and does not keep improving.
5. **Why so little:** the simulation hardly separates good from bad slots. Over 20 executions a task is done 16–20 times wherever it is placed, and per time of day the completion rate is 84–95%. With ~86% completion without feedback, there is little left to gain by placing tasks better.
6. **Cleaner feedback did not cost rule-following** in test 2: 92–99% of placements were valid without repair, close to the static planner.

**Answer to the question:** the LLM planner uses feedback from the executed calendar a little (about +1 pp, mainly for one persona), but it does not learn in the sense of improving over the weeks. In this simulation the room for improvement through better timing is small.

## Limitations

- The planner learns the simulator, not a person: the feedback comes from the same model that scores the plan.
- One person per persona; 3 LLM runs per variant. The run-to-run spread (up to 1.1 pp) is the same size as the effects.
- Feedback seeds are disjoint from evaluation seeds, but they are draws from the same model.
- Completion counts a task as done only if all its pieces are done.

## Reproduce

```bash
python v2/llm_planner/llm_planner_test_v2.py setup          # week-1 plan and test-1 plans
python v2/llm_planner/run_rounds.py --first 2 --last 8      # all LLM plans (Claude CLI)
python v2/llm_planner/llm_planner_test_v2.py status
python v2/llm_planner/llm_planner_test_v2.py evaluate --replications 20
python v2/llm_planner/llm_planner_test_v2.py evaluate --replications 20 --seed0 1000 --out results/llm_planner_test_2/heldout_seeds
```

## Files

| File | Contents |
|---|---|
| `runs/<person>/shared/` | Week-1 plan (all variants) |
| `runs/<person>/static/run_<r>/` | Prompts and plans without feedback (run 1 = test 1) |
| `runs/<person>/feedback_a/run_<r>/` | Prompts and plans with feedback over 20 executions |
| `runs/<person>/feedback_b/run_<r>/` | Prompts and plans with placebo feedback |
| `runs/<person>/learning_v1/run_1/` | Test-1 plans with single-run feedback |
| `kpis.csv` | KPIs per person and variant, with the spread between runs |
| `comparisons.csv` | Differences with bootstrap CIs, incl. the slope test |
| `placement_log.csv` | Every placement: valid, repaired or missing |
| `heldout_seeds/` | The same evaluation on seeds 1000–1019 |
| `discarded/` | The cut-off reply and the plan built on it |
