import numpy as np


def r12(theta: float) -> np.ndarray:
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]], dtype=complex)


def r23(theta: float, delta: float = 0.0) -> np.ndarray:
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([
        [1, 0, 0],
        [0, c, s * np.exp(-1j * delta)],
        [0, -s * np.exp(1j * delta), c],
    ], dtype=complex)


def tc_matrices():
    S = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=complex)
    A = 1j * np.array([[0, 1, -1], [-1, 0, 1], [1, -1, 0]], dtype=complex)
    G = -3 * S + 8 * A
    return S, A, G


def neutrino_report():
    _, _, G = tc_matrices()
    eig = np.sort(np.real(np.linalg.eigh(G)[0]))
    l1, l2, l3 = eig
    ratio = ((l2 - l1) ** 2) / ((l3 - l1) ** 2)
    return eig, ratio


def u0_matrix():
    return np.array([
        [np.sqrt(2/3), 1/np.sqrt(3), 0],
        [-1/np.sqrt(6), 1/np.sqrt(3), 1/np.sqrt(2)],
        [-1/np.sqrt(6), 1/np.sqrt(3), -1/np.sqrt(2)],
    ], dtype=complex)


def tc_pmns(n_mutau=0, orientation=-1):
    theta_tau = np.arcsin(3 / (8 * np.sqrt(2)))
    eps_l = 1 / 48
    eta = n_mutau / 48
    delta = orientation * np.pi / 2
    return r23(-eta) @ r12(-eps_l) @ u0_matrix() @ r23(theta_tau, delta)


def pmns_observables(U):
    s13sq = abs(U[0, 2]) ** 2
    s12sq = abs(U[0, 1]) ** 2 / (1 - s13sq)
    s23sq = abs(U[1, 2]) ** 2 / (1 - s13sq)
    s12, c12 = np.sqrt(s12sq), np.sqrt(1 - s12sq)
    s13, c13 = np.sqrt(s13sq), np.sqrt(1 - s13sq)
    s23, c23 = np.sqrt(s23sq), np.sqrt(1 - s23sq)
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    sin_delta = J / (c12 * c23 * c13**2 * s12 * s23 * s13)
    u_mu1 = abs(U[1, 0]) ** 2
    cos_delta = (u_mu1 - s12sq*c23**2 - c12**2*s23sq*s13sq) / (2*s12*c12*s23*c23*s13)
    delta = np.arctan2(sin_delta, cos_delta)
    if delta < 0:
        delta += 2*np.pi
    return {
        'sin2_theta12': float(s12sq),
        'sin2_theta13': float(s13sq),
        'sin2_theta23': float(s23sq),
        'delta_cp_pi': float(delta / np.pi),
        'J_PMNS': float(J),
    }


def charged_lepton_ratios(phi=-2/9):
    eD = np.array([1, 1, 1], dtype=float) / np.sqrt(3)
    u = np.array([2, -1, -1], dtype=float) / np.sqrt(6)
    v = np.array([0, 1, -1], dtype=float) / np.sqrt(2)
    a = eD + np.cos(phi) * u + np.sin(phi) * v
    m = np.sort(a**2)
    return {
        'm_mu_over_m_e': float(m[1] / m[0]),
        'm_tau_over_m_mu': float(m[2] / m[1]),
        'm_tau_over_m_e': float(m[2] / m[0]),
        'Koide_Q': float(np.sum(m) / (np.sum(np.sqrt(m))**2)),
    }


def ckm_toy(lambda_q=2/9):
    Aq = 5/6
    Bq = 1/3
    delta = 3*np.pi/8
    s12 = lambda_q
    s23 = Aq * lambda_q**2
    s13 = Bq * lambda_q**3
    c12 = np.sqrt(1 - s12**2)
    c23 = np.sqrt(1 - s23**2)
    c13 = np.sqrt(1 - s13**2)
    J = c12*c23*c13**2*s12*s23*s13*np.sin(delta)
    return {'s12': float(s12), 's23': float(s23), 's13': float(s13), 'delta_deg': float(delta*180/np.pi), 'J': float(J)}


def main():
    eig, ratio = neutrino_report()
    print('Neutrino eigenvalues:', eig)
    print('Mass-splitting ratio:', ratio)
    print('\nPMNS branches:')
    for n in range(-3, 4):
        obs = pmns_observables(tc_pmns(n_mutau=n, orientation=-1))
        print(n, obs)
    print('\nCharged lepton ratios:', charged_lepton_ratios())
    print('\nCKM toy:', ckm_toy())


if __name__ == '__main__':
    main()
