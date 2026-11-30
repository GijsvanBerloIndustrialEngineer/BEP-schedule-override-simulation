"""Run the LLM planner rounds of test v2 with the Claude CLI (one fresh Sonnet
instance per prompt, no tools, no session; it only sees the prompt text and
returns the JSON, which this script writes to the plan path).

    python v2/llm_planner/run_rounds.py [--first 3] [--last 8] [--workers 8]

Per week W: make the prompts of every chain whose next missing week is W
(static prompts of all weeks are made up front), call the LLM in parallel,
validate the JSON, retry up to 3 times.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import llm_planner_test_v2 as V  # noqa: E402

NO_TOOLS = "Bash Edit Write Read Glob Grep NotebookEdit WebFetch WebSearch Agent Task TodoWrite"
SUFFIX = ("\n\n---\nYou cannot write files in this environment. Instead, reply with ONLY the JSON object "
          "described under Output (no code fences, no other text). It will be saved to the output path for you.\n")
CWD = Path(tempfile.gettempdir()) / "llm_planner_cli"
CWD.mkdir(exist_ok=True)


def ask(prompt_path):
    text = Path(prompt_path).read_text(encoding="utf-8") + SUFFIX
    r = subprocess.run(["claude", "-p", "--model", "sonnet", "--no-session-persistence",
                        "--disallowedTools", *NO_TOOLS.split(), "--output-format", "text"],
                       input=text, capture_output=True, text=True, encoding="utf-8", cwd=CWD, timeout=600,
                       shell=sys.platform == "win32")
    out = r.stdout.strip()
    m = re.search(r"\{.*\}", out, re.S)
    if not m:
        raise ValueError(f"no JSON in reply: {out[:200]!r} {r.stderr[:200]!r}")
    plan = json.loads(m.group(0))
    if not isinstance(plan.get("placements"), list):
        raise ValueError("no placements list")
    return plan


def complete_enough(person, week, plan, share=0.8):
    """A reply that names under 80% of the week's tasks is a broken (cut-off) answer, not a
    planning choice: retry it. Smaller omissions stay and count as 'missing from plan'."""
    ids = {t["id"] for t in V.T.person_setup(person)["batch"] if t["week"] == week}
    named = {pl.get("task") for pl in plan["placements"]}
    return len(ids & named) >= share * len(ids)


def job(chain):
    p, v, r, w = chain
    prompt, out = V.make_prompt(p, v, r, w) if v != "static" else (V.run_path(p, v, r) / f"week_{w}_prompt.md",
                                                                     V.plan_file(p, v, r, w))
    if v == "static" and not prompt.exists():
        prompt, out = V.make_prompt(p, v, r, w)
    for attempt in range(3):
        try:
            plan = ask(prompt)
            if not complete_enough(p, w, plan):
                raise ValueError("reply names under 80% of the week's tasks")
            out.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
            _, log = V.placed_blocks(p, v, r, w)
            st = {}
            for l in log:
                if l["week"] == w:
                    st[l["status"]] = st.get(l["status"], 0) + 1
            return f"{p[:10]} {v:8s} r{r} w{w} ok {st}"
        except Exception as e:  # noqa: BLE001
            err = e
    return f"{p[:10]} {v:8s} r{r} w{w} FAILED {err}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", type=int, default=2)
    ap.add_argument("--last", type=int, default=8)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    for w in range(a.first, a.last + 1):
        chains = []
        for p in V.PERSONS:
            for v in V.LLM_VARIANTS:
                for r in range(1, V.RUNS + 1):
                    missing = [x for x in range(2, V.WEEKS + 1) if not V.has_plan(p, v, r, x)]
                    if v == "static":
                        chains += [(p, v, r, x) for x in missing if x == w]
                    elif missing and missing[0] == w:
                        chains.append((p, v, r, w))
        print(f"== week {w}: {len(chains)} plans", flush=True)
        with ThreadPoolExecutor(a.workers) as ex:
            for line in ex.map(job, chains):
                print(line, flush=True)
    print("ALL DONE", flush=True)


if __name__ == "__main__":
    main()
