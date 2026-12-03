# Reproduce the exploratory ARC comparison

Source files in this directory were recovered from Charity Alessandra Sturgell's project archive and modified **only to replace absolute `/mnt/data` paths with paths relative to this directory**, so the original experiments can run outside the original workspace. The test set consists of four manually embedded public ARC-AGI-1 **training** tasks, not a blind evaluation.

## Run

With Python 3.10+ and no third-party dependencies, download the four Python files in this folder together and run:

```bash
python arc_baseline_comparison.py
```

Expected summary:

```text
total: 15
fixed_baseline_passed: 8
adaptive_passed: 12
007bbfb7 baseline 5 adaptive 5 n 5
017c7c7b baseline 0 adaptive 3 n 3
0520fde7 baseline 3 adaptive 3 n 3
0d3d703e baseline 0 adaptive 1 n 4
```

The script writes `arc_baseline_comparison.json` with per-fold details. You can also run `python mc_arc_iter_surprise_engine.py` to regenerate the four-task report.

**Independent packaging smoke test:** the four portable scripts were run together in a separate local directory and produced the expected 8/15 vs 12/15 results on December 2, 2026. This is a local reproduction, not an independent third-party replication.

## Scope and caveats

- Tasks were selected and their public labels available during development.
- Leave-one-out folds test generalization across examples within the same known task families, not transfer to unfamiliar tasks.
- The comparison is against a fixed-rule baseline from this project, not a state-of-the-art ARC solver.
- The scripts include public task examples and outputs, not private conversation transcripts.
- The human project's direction and hypothesis framing are attributed to Charity Alessandra Sturgell; AI-assisted coding and analysis are not represented as exclusively human-authored code.

See [the evidence ledger](../2026-12-02-exploratory-evidence-ledger.md).
