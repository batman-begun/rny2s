# Software controls

## Runtime map

- [Venture State](venture_state.py) stores versioned JSON for resources, assumptions, locked experiments, evidence and decisions. It uses atomic replacement for state files.
- [Session CLI](venture_session.py) opens persisted state for result and revision flows. [Prompts](loop_prompts.py) render session context, [model client](model_client.py) calls Hermes for live inference, and [loop evaluator](loop_evaluator.py) evaluates candidate updates before committing them.
- [Loop runner](loop_runner.py) runs scripted fixtures. [Slice 0 evaluator](evaluator.py) and [fixtures](../fixtures/uat_cases.json) cover the behavioral contract. Use [verification](../verification/INDEX.md) for acceptance evidence and coverage gaps.

## Run and review

Run from the repository root with Python 3.9+ (standard library for the checked-in harness):

```sh
python3 -m unittest discover tests
python3 -m harness.loop_runner --check-only
python3 -m harness.venture_session --help
```

`loop_runner --run-all --dry-run` generates fixture output in the working tree. Run it in a disposable checkout when retaining committed evidence. [Process-gate evidence](../verification/slice1/PROCESS_GATE.md) gives the separate-process replay pattern with a stored model response. Use copied state and a separate artifact directory when rehearsing a replay.

Live inference requires a configured Hermes CLI. The current [model client](model_client.py) has a machine-specific executable path and reads provenance from the local Hermes database. Optional routing uses `RNY2S_HERMES_MODEL` and `RNY2S_HERMES_PROVIDER`. A portable live runner remains a gap. Keep secrets and real founder state outside the checkout.

For implementation changes, work on a scoped branch, run relevant offline checks and negative cases, and attach evidence with the tested commit. Merge and release authority follow the [approved role and scope](../intent/PRODUCT_POLICY.md#decision-authority). The repo documentation describes these gates. Branch protections and CI enforcement are unverified here.

## Release and recovery

**Delivery status:** local prototype and evaluation harness. No deployed endpoint, released build or production pipeline is recorded.

Before an external release, record the approved audience, revision, environment, owner, procedure, verification and recovery plan. Verify the deployed revision and endpoint after ship and link evidence from [software verification](../verification/SOFTWARE.md). For local state, retain a private copy of the last accepted state before real UAT and use separately named replay artifacts. An invalid result must leave the committed state intact, as exercised in the [process gate](../verification/slice1/PROCESS_GATE.md). Restore drills, state migration and concurrent writer behavior remain unverified.

Data handling follows [constraints](../knowledge/CONSTRAINTS.md). Legal issue spotting is the current boundary. [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md) defines the legal provenance, freshness and release gates.
