# ARC transfer experiment: version boundaries and next tests

Research direction: **Charity Alessandra Sturgell**, Mirror Cartographer. AI-assisted implementation.

## What "frozen" means

A freeze is a *snapshot of a particular candidate solver and evaluation protocol*, not a permanent lock. We preserve the old version to prevent post-hoc rule changes from being presented as pre-test predictions. New versions are permitted and encouraged; each gets its own commit and an untouched comparison dataset.

## Transfer test A: unfamiliar ARC tasks

Frozen reference source commit: `aa0cb66c0c3d938539c36e7337fef94bbc0ec5a2`.

Nine additional public ARC-AGI-1 training-partition tasks were selected, and a pre-scoring prediction file was committed at `992b65f8c76938c5dbd192fe397370c98f428a88`: [prediction record](./2026-12-02-frozen-unseen-predictions.json).

Task IDs: `025d127b`, `05f2a901`, `0a938d79`, `0b148d64`, `0ca9ddb6`, `1cf80156`, `1e0a9b12`, `1f0c79e5`, `2c608aff`.

**Observed:** the exact-fit rule selector abstained on all nine. This is a *coverage failure*, not nine incorrect output grids. The test does not establish the best achievable accuracy of an upgraded solver. Public ARC training tasks have published outputs; this was not a private evaluation benchmark.

## Next development version: unfreeze and improve

Work on a **new** branch or commit without rewriting the frozen prediction record. Implement a general search over composable transformations and object/region features; evaluate training consistency, uncertainty, runtime and abstention behavior. Compare against the frozen reference and simple baselines on a fresh task list. Log all attempts, including failures, and commit predictions *before* comparing against target outputs.

No novel mathematical method or broad transfer is claimed.

## Transfer test B: independent problem source

Use a **separately sourced, license-compatible, versioned** set of input/output reasoning problems. Define a deterministic adapter and success metric *before* development. Do not represent arbitrary translation into ARC grids as cross-domain generalization. Prefer a domain that tests relational or temporal transformation rather than just geometric grid manipulation. Preserve the source license, provenance, train/test split, fixed budget, predictions and full denominator.

**Status:** Protocol documented. No cross-domain experiment has been executed or scored yet.

## Attribution and disclosure

The public demonstration uses public tasks and already disclosed code. Keep potentially novel unpublished hypotheses and new code private until the user has decided on disclosure. Git history is evidence of publication chronology, not conclusive ownership or patent priority.
