# ple-free-runner

## Inputs
- `tasks`, `model`: as before.
- `audit` (default `false`): applies `audit/harness_h_audit.patch` to the harness and adds `audit.py` and `loop.py`, which
  turns on `H_AUDIT=1`: a code-only audit of the deliverables before the run ends, with at most two repair rounds.
  Flag counts per round are the `audit:` lines in `serve.log`. With `false` the run is unchanged.
