# Verification

- Compare the portable skill against a well-prompted chatbot on the same cases and sources. Use the [UAT tracking matrix](UAT.md) and [behavioral contract and baseline UAT](../docs/checkpoints/Really-Ng-You-Serious_v0.1_Checkpoint.md) as the starting criteria.
- Record whether each case separates facts and assumptions, stays resource-aware, preserves agency and produces a feasible next experiment.
- Assess Legal Master issue spotting separately from verified legal answers. Use the [Legal UAT and beta gates](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md), §7, when the authorized corpus, source lineage, freshness and review are available.
- See [software verification](SOFTWARE.md) for executed checks. Slice 0 behavioral baseline is **VERIFIED** (called out below); Slice 1 stateful loop is **EXECUTED — 2/2 PASS**.
- Slice 1 acceptance evidence: [stateful two-session loop](SLICE1.md), machine-readable [SUMMARY.json](slice1/SUMMARY.json) and per-case transcripts/states under `slice1/<case>/`.
- Slice 0 evidence: [UAT matrix](UAT.md), [benchmark report](results/BENCHMARK_REPORT.md), raw outputs and pre-calibration scores under `results/`.

