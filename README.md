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

## Upstream Ownership, Inherited Results, and Scope Boundary

Within the Tau Core series (Foundation Papers I and III, Foundation IV / TD-0, Foundation V, [Paper 4 / Paper V CPR1 v1.0](https://github.com/tau-core-research/tau-core-higgs-module-paper4/blob/main/paper4_full_derivation/full_derivation.pdf#nameddest=cpr1) and [MSI1 v1.0](https://github.com/tau-core-research/tau-core-higgs-module-paper4/blob/main/paper4_full_derivation/full_derivation.pdf#nameddest=msi1), and [Foundation VI / Paper VII-A OIR1 v1.0](https://github.com/tau-core-research/tau-core-quantum-readout-foundation-paper-vi/blob/main/paperVI_submission_source/main.pdf#nameddest=oir1)), this repository owns only the frozen TC-FLAVOR v1.1 closure-balance and readout-misalignment ansatz. Conditional contact, local covariance, pair-transfer, source-work pairing, and surviving-source instrument results do not select a physical particle spectrum, coupling constant, Higgs vacuum, native source preparation, SI/clock calibration, or operational stable quantizer `Q_OS`, and no empirical or frozen compatibility score is changed; see [observer_update_2026_09_14.json](data/derived/observer_update_2026_09_14.json) and [publication_state_20261009.json](data/derived/publication_state_20261009.json).
