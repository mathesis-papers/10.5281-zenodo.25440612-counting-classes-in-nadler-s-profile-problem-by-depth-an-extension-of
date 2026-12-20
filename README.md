# Counting classes in Nadler's profile problem by depth: An extension of Zixuan He's separation theorem

**Authors:** Haobo Ma, Wenlin Zhang

We extend Zixuan He's negative answer (2026, Theorem 1) to the merger question in Nadler's Remark 1 and §9.1 (arXiv:2610.02526v1, pp. 15 and 47) by counting the classes that remain after each depth. For jump bound m and 1≤ k≤ m, the first k completion counts distinguish exactly (m-k+2)(2^k-1)-k+1 classes. We determine their sizes by recording which prefix maxima are visible at depth k. The matrix of counts through depth k, including depth zero, has a minor of determinant one of order k+1.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25440613](https://doi.org/10.5281/zenodo.25440613)
- Concept DOI: [https://doi.org/10.5281/zenodo.25440612](https://doi.org/10.5281/zenodo.25440612)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [nadler-2026-profile-future-count-equivalence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/nadler-2026-profile-future-count-equivalence?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counting classes in Nadler's profile problem by depth: An extension of Zixuan He's separation theorem. Mathesis, version 2. https://doi.org/10.5281/zenodo.25440613

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Lemma (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerProfiles.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerProfiles.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerProfiles.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerProfiles.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
