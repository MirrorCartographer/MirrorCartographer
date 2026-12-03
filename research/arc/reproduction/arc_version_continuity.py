"""Version-continuity audit: preserve earlier capabilities as the solver evolves.

Runs existing public reproduction files without changing their algorithms.
No claim of novel ARC performance is made.
"""
from pathlib import Path
import contextlib
import io
import json
import runpy

ROOT = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(ROOT / "mc_arc_iter_surprise_engine.py"))
    baseline = runpy.run_path(str(ROOT / "arc_baseline_comparison.py"))

tasks = engine["TASKS"]
solve = engine["solve"]
results = [solve(task_id, task) for task_id, task in tasks.items()]
assert len(results) == 4, "The legacy regression set changed"
assert all(item["solved"] for item in results), "A legacy solved task regressed"

report = json.loads((ROOT / "arc_baseline_comparison.json").read_text())
assert report["total"] == 15
assert len(report["rows"]) == report["total"], "Reported denominator differs from individual cases"
assert len({(row["task"], row["heldout"]) for row in report["rows"]}) == 15, "Duplicate or missing holdouts"
assert set(row["task"] for row in report["rows"]) == set(tasks), "Task IDs drifted"
assert sum(bool(row["fixed_baseline"]) for row in report["rows"]) == report["fixed_baseline_passed"], "Fixed baseline aggregate differs from rows"
assert sum(bool(row["adaptive"]) for row in report["rows"]) == report["adaptive_passed"], "Adaptive aggregate differs from rows"
assert report["fixed_baseline_passed"] == 8
assert report["adaptive_passed"] == 12

manifest = {
    "experiment": "version-continuity-v1",
    "legacy_task_ids": list(tasks),
    "legacy_solved": sum(item["solved"] for item in results),
    "legacy_total": len(results),
    "holdout_case_count_verified": len(report["rows"]),
    "holdout_task_ids_verified": sorted(set(row["task"] for row in report["rows"])),
    "aggregate_counts_reconciled_to_rows": True,
    "leave_one_out_adaptive": report["adaptive_passed"],
    "leave_one_out_fixed": report["fixed_baseline_passed"],
    "leave_one_out_total": report["total"],
    "scope": "Legacy selected public ARC training tasks, not a blind evaluation",
    "policy": "A future solver may improve but must report retained capabilities and regressions",
}
(ROOT / "arc_version_continuity.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(json.dumps(manifest, indent=2))
