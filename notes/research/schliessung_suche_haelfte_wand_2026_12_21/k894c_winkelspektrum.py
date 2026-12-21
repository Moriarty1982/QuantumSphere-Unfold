"""k894c (nachträglich, nicht in der Festschreibung): Welche Drehwinkel zwischen zwei Alternativen kommen überhaupt vor?
Für alle Paare (W1, W2) mit W2 (f,l) = W1 (f,l) M, M eine 2x2-Matrix: ist M = c R(theta), wird theta gezählt
(gefaltet auf [0, 90] Grad, da c beliebiges Vorzeichen hat und die Reihenfolge des Paars frei ist).
Aufruf aus dem Projektstamm: python -B .../k894c_winkelspektrum.py [MAXLEN]"""
import sys, math, collections
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent
src = (here / "k894_suchlauf.py").read_text(encoding="utf-8").split('print("== k894 Suchlauf')[0]
argv = sys.argv; sys.argv = [str(here / "k894_suchlauf.py")] + argv[1:]
exec(compile(src, str(here / "k894_suchlauf.py"), "exec"))
E0 = pair()
def spectrum(label, gens):
    words, imgs = alternatives(gens, E0, MAXLEN)
    N = len(words)
    gram = np.einsum("iak,ial->ikl", imgs, imgs)                       # V_i^T V_i
    rk2 = np.linalg.det(gram) > 1e-12
    ginv = np.zeros_like(gram); ginv[rk2] = np.linalg.inv(gram[rk2])
    ang = collections.Counter(); nonconf = 0; same_plane = 0; ex = {}
    idx = np.flatnonzero(rk2)
    for a in range(0, len(idx), 400):
        ii = idx[a:a + 400]
        X = np.einsum("iak,jal->ijkl", imgs[ii], imgs)                 # V_i^T V_j
        M = np.einsum("ikm,ijml->ijkl", ginv[ii], X)
        res = 1.0 - np.einsum("ijkl,ijkl->ij", X, M)                   # ||V_j||^2 = 1 minus projizierter Anteil
        detM = M[..., 0, 0] * M[..., 1, 1] - M[..., 0, 1] * M[..., 1, 0]
        ok = (res < 1e-10) & (np.abs(detM) > 1e-12) & (ii[:, None] < np.arange(N)[None, :])
        conf = ok & (np.abs(M[..., 0, 0] - M[..., 1, 1]) < 1e-9) & (np.abs(M[..., 0, 1] + M[..., 1, 0]) < 1e-9)
        same_plane += int(ok.sum()); nonconf += int((ok & ~conf).sum())
        pi_, pj_ = np.nonzero(conf)
        th = np.degrees(np.arctan2(np.abs(M[pi_, pj_, 1, 0]), np.abs(M[pi_, pj_, 0, 0])))
        for t, i, j in zip(np.round(th, 6), ii[pi_], pj_):
            ang[t] += 1
            k = (len(words[i]) + len(words[j]))
            if t not in ex or k < ex[t][0]: ex[t] = (k, wstr(words[i]), wstr(words[j]))
    print("%s: Alternativen %d (Rang 2: %d), Paare in derselben Ebene mit invertierbarem M: %d, davon nicht winkeltreu: %d"
          % (label, N, len(idx), same_plane, nonconf))
    for t, c in sorted(ang.items()):
        print("   theta = %9.6f Grad : %7d Paare   kürzestes Beispiel: W1 = %s, W2 = %s" % (t, c, ex[t][1], ex[t][2]))
print("== k894c Winkelspektrum, MAXLEN = %d ==" % MAXLEN)
spectrum("Bestand (16 Buchstaben)", NUM)
rng = np.random.default_rng(894)
q, rr = np.linalg.qr(rng.standard_normal((16, 16))); q = q * np.sign(np.diag(rr))
g = dict(NUM); g["T"] = q
spectrum("Haar statt T (Saat 894)", g)
