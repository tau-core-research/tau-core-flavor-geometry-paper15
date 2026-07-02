# Tau Core Flavor Geometry v1.1
## A 3:8 Neutrino Lock, Charged-Lepton Amplitude Balance, and a Two-Component Propagation Candidate

### Status note

This is a speculative technical note. It is not established physics. It records a frozen internal model, its mathematical predictions, toy propagation tests, and falsification gates.

---

# Abstract

We propose a Tau Core flavor geometry in which fermion flavor structure is interpreted as the consequence of closure-channel balance and readout misalignment in an underlying Tau field. Observable flavor quantities arise from the way deeper Tau responses close into four-dimensional particle readouts. The strongest component is the neutrino sector, where a minimal three-mode topology implies a 3:8 closure balance between projection and traceless orientation channels. This fixes the leading neutrino generator to

\[
G_\nu=-3S+8A.
\]

Its closure spectrum predicts

\[
\frac{\Delta m^2_{21}}{\Delta m^2_{31}}=\frac{(8\sqrt3-9)^2}{(16\sqrt3)^2}\approx0.030709.
\]

The same structure, combined with charged-lepton readout leakage, yields a PMNS-like mixing pattern with

\[
\sin^2\theta_{13}\approx0.022663,
\]

\[
\sin^2\theta_{12}\approx0.303890,
\]

and a discrete atmospheric-octant branch structure. Charged-lepton masses are described by interpreting \(\sqrt{m_e},\sqrt{m_\mu},\sqrt{m_\tau}\) as closure amplitudes obeying a democratic/split amplitude balance \(Q_\ell=2/3\) and split-angle lock \(\phi_\ell=-2/9\). A two-component long-baseline propagation candidate is frozen at \(\epsilon_{-1}=0.02,\epsilon_2=0.04\), but remains toy-level and not empirically established.

---

# 1. Motivation

The Standard Model accommodates fermion flavor through Yukawa matrices and mixing matrices. It does not explain why fermion masses and mixings have the observed structures. The Tau Core approach attempts to reorganize these facts as closure geometry and readout misalignment.

The guiding claim is:

\[
\text{flavor}=\text{Tau closure geometry}+\text{readout misalignment}.
\]

---

# 2. Meta-principles

## 2.1 TC-M1: Closure channel balance

\[
\boxed{\sum_i\sigma_i\frac{A_i}{d_i}=0.}
\]

Here \(A_i\) is a closure amplitude, \(d_i\) is the number of active closure channels, and \(\sigma_i\) is an orientation sign. The balancing quantity is closure density per active channel.

## 2.2 TC-M2: Active channel dimension

\[
\boxed{d_i=\dim(\text{active closure-channel space}).}
\]

This gives:

\[
3=\text{minimal cyclic flavor-readout rank},
\]

\[
9=3^2=\text{full three-flavor operator/amplitude space},
\]

\[
8=3^2-1=\text{traceless orientation space},
\]

\[
48=2\cdot3\cdot8=\text{charged-lepton chirality} \times \text{flavor} \times \text{neutrino orientation leakage space}.
\]

---

# 3. Neutrino 3:8 lock

Define

\[
S=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},
\]

\[
A=i\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix}.
\]

The neutrino generator has the form

\[
G_\nu=bS+cA.
\]

Closure balance gives

\[
\frac{b}{3}+\frac{c}{8}=0,
\]

so

\[
\frac{b}{c}=-\frac38.
\]

Thus the frozen generator is

\[
\boxed{G_\nu=-3S+8A.}
\]

Its eigenvalues are

\[
\lambda_1=3-8\sqrt3,
\]

\[
\lambda_2=-6,
\]

\[
\lambda_3=3+8\sqrt3.
\]

Using minimal closure masses

\[
m_i^2\propto(\lambda_i-\lambda_1)^2,
\]

we obtain

\[
\boxed{\frac{\Delta m^2_{21}}{\Delta m^2_{31}}=\frac{(8\sqrt3-9)^2}{(16\sqrt3)^2}\approx0.030709.}
\]

The minimal branch prefers normal ordering, with

\[
m_1\approx0,
\]

\[
m_2\approx8.8\,\mathrm{meV},
\]

\[
m_3\approx50\,\mathrm{meV},
\]

and

\[
\Sigma m_\nu\approx0.059\,\mathrm{eV}.
\]

---

# 4. PMNS as readout misalignment

The PMNS matrix is interpreted as

\[
U_{PMNS}=R_\ell^\dagger R_\nu.
\]

The frozen PMNS formula is

\[
\boxed{U_{PMNS}^{TC}=R_{23}\left(-\frac{n_{\mu\tau}}{48}\right)R_{12}\left(-\frac{1}{48}\right)U_0R_{23}\left(\arcsin\frac{3}{8\sqrt2},\pm\frac{\pi}{2}\right).}
\]

where

\[
U_0=\begin{pmatrix}
\sqrt{\frac23} & \frac{1}{\sqrt3} & 0\\
-\frac{1}{\sqrt6} & \frac{1}{\sqrt3} & \frac{1}{\sqrt2}\\
-\frac{1}{\sqrt6} & \frac{1}{\sqrt3} & -\frac{1}{\sqrt2}
\end{pmatrix}.
\]

This gives fixed predictions:

\[
\boxed{\sin^2\theta_{13}\approx0.022663,}
\]

\[
\boxed{\sin^2\theta_{12}\approx0.303890.}
\]

Atmospheric mixing is branch-dependent:

| \(n_{\mu\tau}\) | \(\sin^2\theta_{23}\) | \(\delta_{CP}/\pi\), \(A_+\) | \(\delta_{CP}/\pi\), \(A_-\) |
|---:|---:|---:|---:|
| -3 | 0.444159 | 0.513699 | 1.486301 |
| -2 | 0.462851 | 0.519473 | 1.480527 |
| -1 | 0.481608 | 0.525215 | 1.474785 |
| 0 | 0.500396 | 0.530941 | 1.469059 |
| +1 | 0.519184 | 0.536667 | 1.463333 |
| +2 | 0.537938 | 0.542411 | 1.457589 |
| +3 | 0.556627 | 0.548186 | 1.451814 |

---

# 5. Charged-lepton mass geometry

Define the charged-lepton closure amplitude vector:

\[
a_\ell=(\sqrt{m_e},\sqrt{m_\mu},\sqrt{m_\tau}).
\]

The Koide amplitude balance is

\[
\boxed{\|P_Da_\ell\|=\|P_Sa_\ell\|.}
\]

This is equivalent to

\[
\boxed{Q_\ell=\frac{m_e+m_\mu+m_\tau}{(\sqrt{m_e}+\sqrt{m_\mu}+\sqrt{m_\tau})^2}=\frac23.}
\]

The split-angle lock is

\[
\boxed{\phi_\ell=-\frac29\quad \mathrm{mod}\;\frac{2\pi}{3}.}
\]

Using the standard split-plane decomposition, this gives approximately

\[
\boxed{m_\mu/m_e\approx206.770,}
\]

\[
\boxed{m_\tau/m_\mu\approx16.818.}
\]

---

# 6. Dirac/Majorana status

Tau inversion maps

\[
S\mapsto S,
\]

\[
A\mapsto -A.
\]

So strong Majorana identity fails. But a hidden permutation satisfies

\[
P_{23}SP_{23}^{T}=S,
\]

\[
P_{23}AP_{23}^{T}=-A.
\]

Thus

\[
\mathcal{I}_\tau G_\nu=P_{23}G_\nu P_{23}^{T}.
\]

If hidden mode permutations are gauge-equivalent, then the neutrino is orbit-Majorana. The expected effective Majorana mass is

\[
\boxed{m_{\beta\beta}\approx1.5\text{--}3.7\,\mathrm{meV}.}
\]

---

# 7. CKM toy sector

The CKM matrix is interpreted as

\[
V_{CKM}=R_u^\dagger R_d.
\]

Color-charge closure stiffness implies \(R_u\approx R_d\), hence a near-diagonal CKM matrix. The toy formula is

\[
V_{CKM}^{TC}\sim R_{23}(A_q\lambda_q^2)R_{13}(B_q\lambda_q^3,\delta_q)R_{12}(\lambda_q),
\]

with

\[
\lambda_q^{(0)}=\frac29,
\]

\[
A_q=\frac56,
\]

\[
B_q=\frac13,
\]

\[
\delta_q=\frac{3\pi}{8}.
\]

This is a partial toy pass, not a locked derivation.

---

# 8. Two-component propagation candidate

The frozen propagation candidate is

\[
K^\tau=K^\tau_{orient}+K^\tau_{curv},
\]

with

\[
K^\tau_{orient}=s_{\nu/\bar\nu}\epsilon_{-1}\left(\frac{L}{L_0}\right)\left(\frac{E}{E_0}\right)^{-1}T_\tau,
\]

and

\[
K^\tau_{curv}=\epsilon_2\left(\frac{L}{L_0}\right)\left(\frac{E}{E_0}\right)^2T_\tau.
\]

Here

\[
T_\tau=Udiag(-1,0,+1)U^\dagger.
\]

Frozen toy values:

\[
\boxed{\epsilon_{-1}=0.02,}
\]

\[
\boxed{\epsilon_2=0.04.}
\]

Reduced toy stress tests indicate survival against standard refits, NSI-like toy refits, energy-smearing, energy-scale nuisance, and flux/background-shape nuisance. This is not empirical evidence.

---

# 9. Falsification gates

The minimal model is strongly challenged by:

1. Confirmed inverted ordering.
2. \(\Sigma m_\nu>0.10\,\mathrm{eV}\).
3. \(m_{\beta\beta}>20\,\mathrm{meV}\).
4. \(\delta_{CP}\approx0\) or \(\pi\).
5. \(\sin^2\theta_{13}\) stably far from 0.022663.
6. \(\sin^2\theta_{12}\) stably far from 0.303890.
7. \(\sin^2\theta_{23}<0.43\) or \(>0.57\).
8. Full likelihood analyses absorb the propagation candidate into standard+NSI+systematics.

---

# 10. Strengths and weaknesses

## Strengths

- Locked neutrino generator.
- Locked neutrino mass-splitting ratio.
- PMNS-like structure with fixed solar and reactor predictions.
- Charged-lepton Koide/split-angle block.
- Falsifiable predictions.
- Reproducible algebraic package.

## Weaknesses

- No empirical confirmation.
- CKM sector only toy-level.
- Quark masses remain open.
- Propagation residual has not been tested with real likelihoods.
- Several internal meta-principles remain speculative.

---

# Conclusion

TC-FLAVOR v1.1 provides a unified Tau Core flavor geometry based on closure-channel balance and readout misalignment. The strongest blocks are the neutrino 3:8 lock, PMNS readout structure, and charged-lepton Koide/split-angle lock. The CKM sector remains partial, and quark masses are open. A two-component propagation residual is proposed as a robust toy candidate but has no empirical confirmation. The next required step is a real or quasi-real likelihood implementation using public or simulated long-baseline neutrino data.
