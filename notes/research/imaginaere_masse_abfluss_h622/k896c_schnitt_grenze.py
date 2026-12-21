"""k896c (H622, nachträglich, nicht in der Vorab-Notiz): Stabilität der Variante „Schnitt |q| >= |m|“ im Grenzfall L -> unendlich.
Statische Bedingung: K positiv definit  <=>  1 - g^2 S(L) > 0, S(L) = sum_k c_k^2/(q_k^2 - M^2) über behaltene Moden q_k >= M."""
import numpy as np
def S(L, M, qmax=12.0, start=None):
    n = np.arange(0, int(qmax*L/(2*np.pi))+1); q = 2*np.pi*n/L
    q = q[q >= M]
    c2 = np.where(q == 0, 1/L, 2/L)
    return np.sum(c2/(q**2 - M**2))
for M in (1.0, 0.5):
    for L in (3000.0, 30000.0, 300000.0, 3000000.0):
        s = S(L, M)
        print(f"|m|={M} L={L:9.0f}: S = {s:.4f}; instabil ab g > {1/np.sqrt(s):.4f}")
print("Kontinuum: S = (1/pi) * Int_M^qmax dq/(q^2-M^2) divergiert logarithmisch am unteren Rand -> jede Kopplung g > 0 instabil;")
for gap in (0.01, 0.1, 0.5):
    M = 1.0
    qq = np.linspace(M+gap, 12.0, 2_000_001); f = 1/(qq**2 - M**2)
    s = np.trapezoid(f, qq)/np.pi
    print(f"mit Lücke q >= |m| + {gap}: S = {s:.4f}, stabil für g < {1/np.sqrt(s):.4f}")
