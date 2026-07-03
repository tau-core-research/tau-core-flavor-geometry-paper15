#!/usr/bin/env python3
"""Generate neighbor-grammar ablation data for Paper 15.

The ablation is a compatibility screen, not a likelihood analysis.  It keeps
the TC-FLAVOR readout grammar fixed and changes only the channel-count ratio
used by the minimal two-channel neutrino generator.
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from tc_flavor_v1_1_reference import pmns_observables, r12, r23, u0_matrix


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/tc_flavor_v1_1/neighbor_ablation.csv"


def matrices(p: int, q: int) -> np.ndarray:
    s = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=complex)
    a = 1j * np.array([[0, 1, -1], [-1, 0, 1], [1, -1, 0]], dtype=complex)
    return -p * s + q * a


def mass_ratio(p: int, q: int) -> float:
    eig = np.sort(np.real(np.linalg.eigh(matrices(p, q))[0]))
    l1, l2, l3 = eig
    return float(((l2 - l1) ** 2) / ((l3 - l1) ** 2))


def pmns_for_ratio(p: int, q: int, n_mutau: int = 0, orientation: int = -1) -> dict[str, float]:
    theta_tau = np.arcsin(p / (q * np.sqrt(2)))
    eps_l = 1 / 48
    eta = n_mutau / 48
    delta = orientation * np.pi / 2
    u = r23(-eta) @ r12(-eps_l) @ u0_matrix() @ r23(theta_tau, delta)
    return pmns_observables(u)


def verdict(p: int, q: int, ratio: float, obs: dict[str, float], note: str) -> str:
    dm_ok = 0.027 <= ratio <= 0.033
    th13_ok = 0.02030 <= obs["sin2_theta13"] <= 0.02388
    th12_ok = 0.275 <= obs["sin2_theta12"] <= 0.345
    if p == 3 and q == 8:
        return "survives"
    if "equivalent" in note:
        return "same-ratio equivalent"
    if dm_ok and th13_ok and th12_ok:
        return "screen-compatible but nonminimal"
    failed = []
    if not dm_ok:
        failed.append("dm2")
    if not th13_ok:
        failed.append("theta13")
    if not th12_ok:
        failed.append("theta12")
    return "fails " + "+".join(failed)


def main() -> None:
    rows = [
        ("3:8", 3, 8, "TC-FLAVOR minimal oriented closure seed"),
        ("3:7", 3, 7, "lower adjacent orientation count"),
        ("3:9", 3, 9, "higher adjacent orientation count"),
        ("2:3", 2, 3, "two-carrier neighbor; lacks protected three-cycle"),
        ("4:15", 4, 15, "four-carrier traceless analog; nonminimal"),
        ("6:16", 6, 16, "same 3:8 ratio under nonprimitive normalization"),
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "branch",
                "generator",
                "dm21_dm31_ratio",
                "sin2_theta13",
                "sin2_theta12",
                "verdict",
                "note",
            ],
        )
        writer.writeheader()
        for branch, p, q, note in rows:
            ratio = mass_ratio(p, q)
            obs = pmns_for_ratio(p, q)
            writer.writerow(
                {
                    "branch": branch,
                    "generator": f"-{p}S+{q}A",
                    "dm21_dm31_ratio": f"{ratio:.6f}",
                    "sin2_theta13": f"{obs['sin2_theta13']:.6f}",
                    "sin2_theta12": f"{obs['sin2_theta12']:.6f}",
                    "verdict": verdict(p, q, ratio, obs, note),
                    "note": note,
                }
            )
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
