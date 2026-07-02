# Tau Core Flavor Geometry Paper 15

This repository packages **Paper 15: Tau Core Flavor Geometry v1.1**, based on
the supplied `tc_flavor_v1_1_package.zip`.

## Main Claim

The paper records a speculative, algebraically reproducible Tau Core flavor
geometry in which flavor is modeled as closure-channel balance plus readout
misalignment.  Its strongest internal outputs are the frozen neutrino `3:8`
generator, a mass-splitting ratio, PMNS-like readout-misalignment predictions,
and a charged-lepton Koide/split-angle block.

## Does Not Claim

This package does not claim that Tau Core is established physics, does not
claim empirical validation, does not replace the Standard Model, does not
derive the CKM sector fully, and does not establish the toy propagation
residual in real data.

## Included Data

- `data/derived/tc_flavor_v1_1/prediction_table.csv`
- `scripts/tc_flavor_v1_1_reference.py`
- `docs/input_package/` with the supplied TC-FLAVOR v1.1 source notes

## Reproduce

```bash
python scripts/reproduce.py
```

The reproduce script runs the algebraic reference implementation, compiles the
PDF, builds `arxiv_submission_source.zip`, and runs pytest checks.

## arXiv Source Package

The arXiv source package is generated from `paper15_submission_source/` by:

```bash
python scripts/build_arxiv_source.py
```

## Scope

Paper 15 is a theory-method and prediction-freeze paper.  It is useful for
keeping a flavor-sector Tau Core candidate falsifiable and reproducible, not for
claiming empirical confirmation.
