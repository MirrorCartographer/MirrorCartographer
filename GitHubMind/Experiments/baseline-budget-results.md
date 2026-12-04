# The price of remembering the weather — follow-up

Executed locally with Node, all assertions passed. Reproduce: `node GitHubMind/Experiments/baseline-budget-v2.mjs`.

Mean bit accuracy (%), p=.05/.5/.9: fixed 98.75/87.5/77.5; anomaly 99.9228/74.5117/35; adaptive18 99.2076/76.0742/97.1306; adaptive64 99.4124/90.625/98.0839; parity64 95.7012/87.5/92.62.

The full-budget symmetric codebook improves on the 18-state codebook in all three distributions. Rare-event specialization still wins at p=.05. Codebooks are shared and fixed; the greedy construction optimizes uniform-history distortion, not online learning. The comparison uses independent Bernoulli histories, not temporal drift or biological data. Shared codebook storage and computation are not charged to per-history six-bit budgets. No global optimality claim. Next: charge model overhead, test correlated and changing distributions, and compare against optimal or stronger codebooks. Preserve v1 as a historical control.
