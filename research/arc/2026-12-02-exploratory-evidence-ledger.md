# ARC-AGI-1 exploratory evidence ledger — 2026-12-02

**Project:** Mirror Cartographer · **Human research direction:** Charity Alessandra Sturgell · **AI-assisted implementation and analysis**

## Current findings

This record preserves results from a small, **previously selected** set of four public ARC-AGI-1 training tasks. It is **not** an official ARC benchmark score, a blind evaluation, a new mathematical theorem, or a claim of independent scientific novelty.

| Probe | Result | Scope |
|---|---:|---|
| Original selected-task solver | 3 / 4 | Four chosen tasks with public labels |
| Revised selected-task solver | 4 / 4 | Same four tasks; revision included row continuation after recoloring |
| Leave-one-training-example-out | 12 / 15 (80.0%) | Fifteen folds across the same four tasks |
| Fixed-rule baseline, same folds | 8 / 15 (53.3%) | Original fixed candidate rules |
| Adaptive rule set, same folds | 12 / 15 (80.0%) | Fixed rules plus learned color mapping and row continuation |

**Task IDs:** `007bbfb7`, `017c7c7b`, `0520fde7`, `0d3d703e`.

**Failure analysis:** In leave-one-out tests, the adaptive method matched 5/5 pattern expansion, 3/3 row continuation, 3/3 intersection, and 1/4 color mapping. The color-mapping rule can be underdetermined when the held-out example contains mappings absent from remaining training examples.

**Interpretation:** +4/15 correct predictions over this *particular fixed-rule baseline*; no evidence yet of transfer to unseen task families. The set was used during development, so the leave-one-out procedure is not an independent blind test. Task outputs in this public ARC training subset are exposed, and rules were developed with access to them.

## Provenance and boundaries

Original working files recovered from Charity's project archive: `mc_arc_continuity_real_subset.py`, `mc_arc_continuity_expanded.py`, `mc_arc_iter_surprise_engine.py`; local output records `mc_arc_surprise_report.json`, `arc_leave_one_out_results.json`, `arc_baseline_comparison.json`; test scripts `arc_leave_one_out.py` and `arc_baseline_comparison.py`. The archive's source code currently uses absolute `/mnt/data/` paths, so it requires packaging before an independent user can rerun it outside that environment. **This ledger alone is not a fully independently reproducible release.**

The recorded research concept is *identity through change*: preserve object, region, or sequence identity while allowing transformations such as recoloring, repetition, and spatial change. It is a hypothesis for test design, not proof of an original algorithm.

## Next preregistered test

1. Freeze the candidate rules and scoring protocol before examining held-out task labels.
2. Select a substantially larger public task set not used in this development.
3. Report total tasks attempted, exact matches, abstentions, errors, runtime, and failure categories.
4. Compare against identity-only, fixed-transform, and other simple baselines under identical conditions.
5. Preserve task IDs, code revision SHA, generated predictions, and evaluation logs.
6. Attribute human hypotheses and AI-generated implementation separately, using dated primary records where available.

**Status:** preliminary internal replication and baseline comparison. Publicly documented; independent reproduction and novel discovery unverified.

## Disclosure and attribution clarification (2026-12-02)

The ARC-AGI tasks and their public input/output examples are **external benchmark material**, not invented by this project. The candidate transformations (rotations, reflections, recoloring, repetition, grid intersection, region filling) are familiar programming and ARC-style techniques; this record does **not** claim their mathematical novelty. The particular experimental code and combination of rules were developed in the project with AI assistance. A historical source audit has **not** established that all code is independently original or that Charity authored every algorithmic choice.

A public commit provides a dated record and source trace but **does not prevent copying, prove exclusive ownership, or establish patent rights**. The public proof lane intentionally includes only demonstrator code and public benchmark examples. Any unreleased methods, sensitive provenance, or potentially protectable research should be reviewed before disclosure. Existing publication cannot be made confidential retroactively. GitHub repository visibility and absence/presence of a license are separate questions from copyright and rights in the underlying ARC task data.

The intended public-facing proof exhibit should show exact task IDs, prediction grids, withheld targets only after evaluation, baselines, reproducible code versions, machine-generated run logs, and clear limits; it must not imply novel discovery from these four examples.

## Public execution confirmation

GitHub Actions run [47010477546](https://github.com/MirrorCartographer/MirrorCartographer/actions/runs/47010477546) completed successfully (UTC 2026-12-03 01:18, Eastern 2026-12-02 20:18). Job `reproduce` passed, asserted 8/15 fixed versus 12/15 adaptive, and uploaded machine-readable artifact [15674835007](https://github.com/MirrorCartographer/MirrorCartographer/actions/runs/47010477546/artifacts/15674835007). This confirms execution on GitHub-hosted infrastructure; it does not demonstrate a blind task evaluation or independent third-party scientific replication.
