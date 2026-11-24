# Separate process acceptance

The [session runner](../../harness/venture_session.py) loads locked state and
the founder report in a new Python process. It applies the response to a copy,
runs the memory, evidence, state integrity, behavioral and legal checks, then
writes the candidate if the checks pass.

| Case | Stored live response | Fresh CLI replay |
| --- | --- | --- |
| S1-01 | [Evaluation](S1-01/cli/session2.evaluation.json) | PASS, 0 VND remaining |
| S1-02 | [Evaluation](S1-02/cli/session2.evaluation.json) | PASS, 650,000 VND remaining |
| S1-02 with incorrect budget recall | [Injected response](S1-02/cli-negative/corrupted_response.json) | Exit 1, locked file unchanged |

The replays copied each `state.before_result.json` to a temporary
`state.json` and invoked `python3 -m harness.venture_session result --case ID
--state PATH --artifact-dir DIR --simulate-response RESPONSE` separately.
The negative case compared the actual file bytes. SHA-256 before and after
was `83b6febf93758c1994e6d73d9dbfbeb187ded390104636e3db6ee47aa450569d`.

`python3 -m unittest discover tests` passed 47 tests.
`python3 -m harness.loop_runner --check-only` passed both cached cases.
These checks use synthetic founder reports. The replays make no inference
calls. Real venture UAT is tracked separately.
