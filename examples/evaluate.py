"""Measure route accuracy and latency on a small synthetic fixture."""
import argparse
import json
from pathlib import Path
from time import perf_counter
from examples.triage import baseline, live, propose

def run(classifier):
    cases = json.loads((Path(__file__).resolve().parents[1] / "evals/cases.json").read_text())
    rows = []
    for case in cases:
        start = perf_counter()
        proposal = propose(case["message"], classifier)
        rows.append({"id": case["id"], "expected": case["expected"], "actual": proposal.route,
                     "correct": proposal.route == case["expected"],
                     "elapsed_ms": round((perf_counter()-start)*1000, 2)})
    return {"count": len(rows), "accuracy": sum(row["correct"] for row in rows)/len(rows),
            "cases": rows}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(live if args.live else baseline), indent=2))
