# Agent entrypoint

Start with [current status](state/STATUS.md) and [product policy and assignments](intent/PRODUCT_POLICY.md). Together they specify the active priority, evidence required to move on, and who can decide. [README](README.md) explains the product and first checks. [PROJECT.json](PROJECT.json) maps the remaining records by purpose.

Check the default branch revision and relevant open PRs before editing. Use [intent](intent/INTENT.md), [constraints](knowledge/CONSTRAINTS.md) and the [knowledge index](knowledge/INDEX.md) for the task at hand. Checkpoint 01 defines the behavioral contract. Checkpoint 02 defines the locked product and architecture direction unless an authorized decision explicitly supersedes it.

Use your owner-approved role and scope. If the assignment is unclear, inspect, verify, and propose options. Platform access, branch authorship and agent self-identification confer no decision authority. Follow the [software controls](harness/CONTROLS.md) for implementation, review, and release.

In the same PR as a material change, update the canonical status if the priority, blocker or evidence changed. Log authorized changes of direction in the [decision register](history/DECISIONS.md) and link reproducible checks in [verification](verification/INDEX.md). A handoff should identify the revision, checks actually run, open risks, and next action. Keep private venture inputs and credentials outside Git.
