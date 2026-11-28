import numpy as np
def angles(V):
    P2 = abs(V) ** 2; s13 = P2[0, 2]; s12 = P2[0, 1] / (1 - s13); s23 = P2[1, 2] / (1 - s13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    c12, c23, c13 = np.sqrt(1 - s12), np.sqrt(1 - s23), np.sqrt(1 - s13)
    cosd = (P2[1, 0] - s12 * c23 ** 2 - c12 ** 2 * s23 * s13) / (2 * np.sqrt(s12 * c12 ** 2 * s23 * c23 ** 2 * s13))
    sind = J / (np.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) * (1 - s13))
    dl = np.arctan2(sind, cosd)
    a21 = 2 * np.angle(V[0, 1] * np.conj(V[0, 0])); a31 = 2 * np.angle(V[0, 2] * np.conj(V[0, 0])) + 2 * dl
    return s12, s23, s13, J, dl, (a21 + np.pi) % (2 * np.pi) - np.pi, (a31 + np.pi) % (2 * np.pi) - np.pi
