# TC-FLAVOR v1.1 Package

This package contains the frozen **TC-FLAVOR v1.1** technical note and supporting materials.

## Contents

- `TC-FLAVOR-v1.1-technical-note.md` — main paper-level technical note.
- `CLAIMS-BOUNDARY.md` — what is claimed strongly, conditionally, or not claimed.
- `PREDICTIONS-AND-FALSIFICATION.md` — prediction table and falsification gates.
- `MODEL-SUMMARY.md` — compact model overview.
- `tables/prediction_table.csv` — core predictions in machine-readable form.
- `scripts/tc_flavor_v1_1_reference.py` — Python reference implementation for the algebraic model.

## Status

This is a speculative theoretical framework. It is not established physics and has no empirical confirmation yet. The strongest parts are internal algebraic structures and compatibility with known patterns; the propagation residual is toy-level only.

## Recommended use

Start with `MODEL-SUMMARY.md`, then read the full technical note. Run the Python script to reproduce the main numerical values.

```bash
python scripts/tc_flavor_v1_1_reference.py
```
