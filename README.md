# From Plan to Practice: Simulating Schedule Overrides

Simulation code of my Bachelor End Project (1BEPIE, Industrial Engineering, TU/e):
*From Plan to Practice: Simulating Schedule Overrides and Task Completion for Automated Personal Scheduling*.

Automated personal schedulers are usually judged on the plan they make, as if every planned activity is carried out. This repository simulates how a person actually executes a planned calendar. It reads a planned calendar (`.ics`), lets a simulated person postpone, skip or replace planned tasks, and returns the **executed calendar** with KPIs such as the completion rate and the deviation from the plan.

The planned calendars, personas and rules come from the [calendar-bench](https://github.com/MaaniBeigy/calendar-bench) benchmark (experiment `healthy_lifestyle_promotion`). calendar-bench is only used as a source of input data; it is not needed to run anything here.

## Quick start

Requires Python 3.9 or newer. Run everything from the repository root.

```bash
pip install -r requirements.txt

python v1/src/simulation.py          # version 1 on the default calendar
python v2/src/run_simulation.py      # version 2 on the default calendar
```

The default calendar is `data/calendar_bench_population/ics/diligent_anxious_active_0000.ics`. Pass any other `.ics` as the first argument, for example:

```bash
python v2/src/run_simulation.py data/calendar_bench_population/ics/free_spirited_social_student_0003.ics
```

Both versions run 30 replications in a few seconds and write an Excel workbook (KPIs with 95% confidence intervals, every override with its probabilities, every task) and the executed calendar as `.ics` to `v1/output/` or `v2/output/`.

## The two versions

| | Version 1 (`v1/`) | Version 2 (`v2/`) |
|---|---|---|
| Question | Does the override mechanism work? | How strongly do context and persona make execution deviate from the plan? |
| When a task is reconsidered | Poisson arrivals during the task | At the planned start of every task, plus Poisson interruptions |
| Inputs of the probability | Load of the day, earlier overrides, notification | + momentary context (energy, mood, stress, location, weather, intention) and Big Five traits |
| Replacement | Generic `UNPLANNED` block | Concrete activity (rest, snack, socialise, read, screen time, walk) |
| Postponing | Same day | Up to a week ahead |
| Extras | | Health tasks of the human coach, sensitivity analysis, LLM planner tests |

Version 2 imports the code of version 1 and does not change it. **All parameters are assumptions**, not fitted to data; [`v2/PARAMETERS.md`](v2/PARAMETERS.md) documents the source of every value.

## Repository structure

```
.
├── README.md
├── requirements.txt
├── v1/                               Version 1
│   ├── config/override_config.yaml   settings and parameters
│   └── src/
│       ├── simulation.py             entry point: load, run replications, write output
│       ├── override_simulation.py    event loop, executed calendar, KPIs
│       ├── override_model.py         multinomial logit, eligibility, persona parameter sets
│       ├── calendar_bench_link.py    reads the experiment configuration
│       ├── rules.py                  temporal rules used when postponing
│       └── executed_calendar.py      writes the executed calendar (.ics)
├── v2/                               Version 2
│   ├── README.md, PARAMETERS.md
│   ├── config/v2_config.yaml         settings and parameters
│   ├── src/                          model, event loop, entry points, sensitivity analysis
│   ├── llm_planner/                  LLM planner tests
│   └── tools/                        import of the health-scenario data
├── data/                             Input data (from calendar-bench)
│   ├── calendar_bench_configs/       experiment configuration (personas, events, rules)
│   ├── calendar_bench_population/    planned calendars of all 30 persons (ics/, persons/)
│   └── health_scenario/              human coach schedules and health-task catalogue
├── results/                          Stored results used in the report
│   ├── v1_baseline_diligent_anxious_active/
│   ├── v2_sensitivity_30_calendars/
│   ├── llm_planner_test_1/
│   └── llm_planner_test_2/
└── docs/
    ├── MANUAL.md                     how the simulation works, both versions
    ├── CONCEPTUAL_MODEL.md           design of the event-driven loop
    └── v1_development_notes.md       design decisions D1–D15
```

`v1/output/`, `v2/output/` and `my_calendars/` (a place for your own calendars) are not tracked by git.

## Reproducing the results of the report

| Result | Command |
|---|---|
| Version 1, single calendar | `python v1/src/simulation.py` |
| Version 2, single calendar | `python v2/src/run_simulation.py` |
| Sensitivity analysis and ablation, single calendar | `python v2/src/sensitivity.py --replications 10` |
| Sensitivity analysis over the 30 calendars | `python v2/src/sensitivity_population.py --replications 10` |
| LLM planner tests | see [`results/llm_planner_test_1`](results/llm_planner_test_1/README.md) and [`results/llm_planner_test_2`](results/llm_planner_test_2/README.md) |

Replication *r* uses seed 42 + *r*, so every run gives the same numbers.

## Documentation

- [Manual](docs/MANUAL.md): what the simulation reads, how it decides, what it writes
- [Version 2](v2/README.md) and its [parameters](v2/PARAMETERS.md)
- [Conceptual model](docs/CONCEPTUAL_MODEL.md) and [design decisions of version 1](docs/v1_development_notes.md)
- [Input calendars](data/calendar_bench_population/README.md) and [experiment configuration](data/calendar_bench_configs/README.md)

## Author

Gijs van Berlo, Eindhoven University of Technology.
Supervisor: Maani Beigy. Second assessor: Yaoxin Wu.

The files in `data/` are copied from calendar-bench (MIT licence, © 2026 Maani Beigy et al.); see [`data/calendar_bench_configs/LICENSE`](data/calendar_bench_configs/LICENSE).
