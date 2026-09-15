# Tau Core Flavor Geometry Paper 15

This repository packages **Paper 15: Tau Core Flavor Geometry v1.1**, based on
the supplied `tc_flavor_v1_1_package.zip`.

## Main Claim

The paper records a speculative, algebraically reproducible Tau Core flavor
geometry in which flavor is modeled as closure-channel balance plus readout
misalignment.  Its strongest internal outputs are the frozen neutrino `3:8`
generator, a mass-splitting ratio, PMNS-like readout-misalignment predictions,
and a charged-lepton Koide/split-angle block.

The manuscript now also imports a later conditional source-side result. On an
occupied traceless rank-three family carrier,
`det(I+N)-1 + (1/2)||N^2||_HS^2` exactly yields the normalized stable family-
contrast potential. Orientation reversal flips its cubic branch selector but
not its instability. Unequal source weights give
`delta=sqrt(eta/kappa)`, so physical occupation, equal curvature, the `3:8`
lock and numerical PMNS/CKM phases remain unproved rather than being promoted
by this algebraic completion.

The source/body-side contrast is not identified with the observed 4D flavor
pattern. The latter also depends on the terminal access/readout map. In the
strict homogeneous-base branch the seed supplies transverse forcing and the
base shapes the response; Paper 15 does not uniquely infer base, seed and
readout shares from its PMNS-like outputs.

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

<!-- BEGIN OBSERVER UPDATE 20260914 -->
## Observer realization update (2026-09-14)

These results do not select a particle spectrum, coupling constant, Higgs vacuum or gravitational terminal. Common source ancestry remains weaker than physical realization of those sectors.

The manuscript distinguishes inherited BRAC contact, conditional coherent-state
selection and interacting local covariance from physical observer identification,
preparation and stable resolution. Those physical claims remain open. No
empirical score was changed. The [dependency and source-result ledger](data/derived/observer_update_2026_09_14.json) records the assumptions and controls.
<!-- END OBSERVER UPDATE 20260914 -->
