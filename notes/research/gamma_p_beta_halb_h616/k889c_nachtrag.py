"""H616 Nachtrag k889c (nachtraeglich, ohne Vorab): b1 mit unabhaengigem Katalog.
Der Vorab-Katalog enthaelt eingebaute Kopplungen: D_X = gamma_X/gamma_T exakt (jede Naehe unter den gamma doppelt sich bei den D),
und 1/2 ln 3 ist im Bestand gerade wegen seiner Naehe zu beta_sym gewaehlt (H271). Das Nullmodell (unabhaengige Zufallszahlen) hat das nicht.
Hier: Katalog nur {gamma_T, gamma_M, gamma_P, beta_sym}, sonst gleich (F, r0, Saat 616)."""
import numpy as np
gT, gM, gP, b = 0.127384023140948033, 0.237532957965920664, 0.274066858232829996, 0.549405640974528999
s2, s3 = np.sqrt(2), np.sqrt(3)
F = np.array([1, 2, 3, 4, .5, 1/3, .25, 2/3, 1.5, .75, 4/3, s2, s3, 1/s2, 1/s3, s3/2, 2/s3])
r0 = abs(2 * gP / b - 1) * (1 + 1e-9)
def N(K):
    x = K[:, None, None]; y = K[None, :, None]; d = np.abs(x / (F * y) - 1)
    return int(np.sum(d[~np.eye(len(K), dtype=bool)] <= r0))
K = np.array([gT, gM, gP, b]); Nr = N(K)
rng = np.random.default_rng(616)
null = np.array([N(np.exp(rng.uniform(np.log(.1), np.log(3), 4))) for _ in range(2000)])
print(f"r0 = {r0:.6e}; N_real = {Nr}; Nullmodell Mittel {null.mean():.3f}; p0' = {np.mean(null >= Nr):.4f}")
for k in range(1, 4): print(f"  N_real={k} haette p = {np.mean(null >= k):.4f}")
