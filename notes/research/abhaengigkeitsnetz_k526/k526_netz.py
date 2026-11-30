"""k526 (Erkundung, kein Test): die Abhängigkeitskarte aus k525 als differenzierbares Netz (PyTorch, float64).

Aufbau wie ein neuronales Netz, aber jede Schicht ist eine feste Formel des Modells, kein gelerntes Gewicht:
  Eingabeschicht   13 Eingaben (wie k525_modell.INPUTS)
  Schicht 1        Postulate:     γ_L, γ_M, Brannen-Gewicht w = √(6K−2); optional φ = π/12 − θ_e(m_e/m_μ, K)
  Schicht 2        Spektren:      Brannen-Wurzeln der Sektoren, Phasen θ_e
  Schicht 3        Matrizen:      N̂(π/6 − φ), Störung P = κ(φ)·e(a), geladene Form C(ρ, δ) + P
  Schicht 4        Eigen-Schicht: Eigenvektoren, PMNS-Matrix, Winkel
  Ausgabeschicht   25 Registerzeilen (Reihenfolge wie k525_modell.rows)
Implizite Gleichungen (Massenfit ρ, δ; θ_e; ρ² in H102; Pin von κ) werden numerisch gelöst und dann mit einem Newton-Schritt
in den Rechengraphen gehängt; am Lösungspunkt gibt das genau die Ableitung nach dem Satz über implizite Funktionen.
Import: from k526_netz import Netz, P0, NAMES
"""
import math, os, sys
import numpy as np
import torch
from scipy.optimize import least_squares, brentq

torch.set_default_dtype(torch.float64)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M                                   # nur Eingaben, Registerwerte, Startwerte

P0, INPUTS, PAR = M.P0, M.INPUTS, list(M.P0)
PI = math.pi
T = torch.tensor([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], dtype=torch.complex128)
T2 = T @ T
E1 = torch.tensor(M.E1, dtype=torch.complex128); E2 = torch.tensor(M.E2, dtype=torch.complex128)
K1 = torch.tensor(M.K1, dtype=torch.complex128); K2 = torch.tensor(M.K2, dtype=torch.complex128)
I3 = torch.eye(3, dtype=torch.complex128)


def t(x): return torch.as_tensor(x, dtype=torch.float64)


def newton_attach(F, x_star, *args):
    """x* (Lösung von F(x, args) = 0, ohne Graph) → x* − J⁻¹F(x*, args) mit Graph zu args (impliziter Gradient)."""
    x = t(x_star).detach().clone().requires_grad_(True)
    f = F(x, *args)
    if f.dim() == 0:
        fd = F(x, *[a.detach() if torch.is_tensor(a) else a for a in args])
        g = torch.autograd.grad(fd, x)[0]
        return x.detach() - f / g.detach()
    J = torch.autograd.functional.jacobian(lambda z: F(z, *[a.detach() for a in args]), x.detach())
    return x.detach() - torch.linalg.solve(J, f)


# ---------------------------------------------------------------- Schicht 1/2: Postulate und Spektren
def gamma_L(b): return (1 + b * b) / (1 - b * b)
def gamma_M(b): return gamma_L(b) * math.log(2) / (PI * math.sqrt(3))
def brannen(d, w): return torch.stack([1 + w * torch.cos(d + 2 * PI * k / 3) for k in range(3)])


def ratio_light(th, r2):
    s = brannen(th, 2 * torch.sqrt(r2)) ** 2
    s, _ = torch.sort(s)
    return s / s[1]


def theta_e(me, mmu, r2):
    """Brannen-Phase der geladenen Leptonen aus m_e/m_μ bei festem ρ² (impliziter Knoten)."""
    x = float(me / mmu); r = float(r2)
    th = brentq(lambda tt: float(ratio_light(t(tt), t(r))[0]) - x, 0.15, 0.26, xtol=1e-15)
    return newton_attach(lambda tt, me_, mmu_, r2_: ratio_light(tt, r2_)[0] - me_ / mmu_, th, me, mmu, r2)


# ---------------------------------------------------------------- Schicht 3/4: Matrizen und Eigen-Schicht
def Cmat(rho, d): return I3 + rho / math.sqrt(2) * (torch.exp(1j * d) * T + torch.exp(-1j * d) * T2)


def Nhat(dnu, w, sb=1.0):
    l = brannen(dnu, w)
    l = l[torch.argsort(l.abs().detach())]
    c = l[0] - 1
    b = sb * torch.sqrt(torch.clamp(((l[1] - l[2]) ** 2 - c ** 2) / 8, min=0))
    z = torch.zeros((), dtype=torch.float64)
    one = torch.ones((), dtype=torch.float64)
    return torch.stack([torch.stack([one, b, c]), torch.stack([b, one, -b]), torch.stack([c, -b, one])])


def eig_sorted(Mx):
    v, U = torch.linalg.eigh(Mx)
    o = torch.argsort(v.abs().detach())
    return v[o], U[:, o]


def charged_fit(P, ms):
    """ρ, δ so, dass |Eigenwerte|(C + P) die Wurzeln der Polmassen treffen (impliziter Knoten); gibt U_e."""
    sq = torch.sqrt(ms); tgt = sq / sq[2]
    def F(q, P_, tgt_):
        ev, _ = torch.sort(torch.linalg.eigvalsh(Cmat(q[0], q[1]) + P_).abs())
        return (ev[:2] / ev[2] - tgt_[:2]) / tgt_[:2]
    Pn, tn = P.detach().numpy(), tgt.detach().numpy()
    def Fn(q):
        ev = np.sort(abs(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + Pn)))
        return (ev[:2] / ev[2] - tn[:2]) / tn[:2]
    r = least_squares(Fn, [1.0, M.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    q = newton_attach(F, r.x, P, tgt)
    return eig_sorted(Cmat(q[0], q[1]) + P)[1]


def angles(V):
    P2 = V.abs() ** 2; s13 = P2[0, 2]; s12 = P2[0, 1] / (1 - s13); s23 = P2[1, 2] / (1 - s13)
    J = torch.imag(V[0, 0] * V[1, 1] * torch.conj(V[0, 1]) * torch.conj(V[1, 0]))
    c12, c23 = torch.sqrt(1 - s12), torch.sqrt(1 - s23)
    cosd = (P2[1, 0] - s12 * c23 ** 2 - c12 ** 2 * s23 * s13) / (2 * torch.sqrt(s12 * c12 ** 2 * s23 * c23 ** 2 * s13))
    sind = J / (torch.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) * (1 - s13))
    return s12, s23, s13, sind, torch.rad2deg(torch.atan2(sind, cosd)) % 360


def mixing(P, x_nu, ms, w):
    Ue = charged_fit(P, ms)
    Un = eig_sorted(Nhat(PI / 6 - x_nu, w).to(torch.complex128))[1]
    return angles(Ue.conj().T @ Un)


# ---------------------------------------------------------------- das Netz
NAMES = list(M.REGISTER)


class Netz(torch.nn.Module):
    """Vorwärtslauf: Eingabevektor (Reihenfolge PAR) → 25 Registerzeilen. phi_aus_massen: φ als Knoten aus m_e/m_μ und K."""

    def __init__(self, phi_aus_massen=False):
        super().__init__(); self.phi_aus_massen = phi_aus_massen

    def forward(self, x):
        p = dict(zip(PAR, x))
        beta, K = p["beta"], p["K"]
        # Schicht 1
        gL, gM, w = gamma_L(beta), gamma_M(beta), torch.sqrt(6 * K - 2)
        ms = torch.stack([p["me"], p["mmu"], p["mtau"]])
        r2K = (3 * K - 1) / 2
        thK = theta_e(p["me"], p["mmu"], r2K)
        phi = PI / 12 - thK if self.phi_aus_massen else p["phi"]
        out = {}
        # H227
        r = brannen(PI / 6 - phi, w)
        q, _ = torch.sort(r ** 2)
        Mnu = torch.sqrt(p["dm31"] / (q[2] ** 2 - q[0] ** 2))
        m = Mnu * q * 1e3
        s12, s13 = M.S12_MIX * p["f12"], M.S13_MIX * p["f13"]
        u2 = torch.stack([(1 - s12) * (1 - s13), s12 * (1 - s13), s13])
        tt = u2 * m
        out["H227 Σm_ν [meV]"] = m.sum()
        out["H227 m₁ [meV]"], out["H227 m₂ [meV]"], out["H227 m₃ [meV]"] = m[0], m[1], m[2]
        out["H227 m_β [meV]"] = torch.sqrt((u2 * m * m).sum())
        out["H227 m_ββ min [meV]"] = torch.clamp(2 * tt.max() - tt.sum(), min=0)
        out["H227 m_ββ max [meV]"] = tt.sum()
        # H100 A
        v = torch.sqrt(ms); xx = v / v.mean() - 1
        A = torch.sqrt(2 * (xx ** 2).sum() / 3)
        te = torch.arccos(4 * torch.prod(xx) / A ** 3) / 3
        qa, _ = torch.sort(brannen(te + PI / 12, w) ** 2)
        out["H100 R (A)"] = (qa[1] ** 2 - qa[0] ** 2) / (qa[2] ** 2 - qa[0] ** 2)
        out["H9 sin²θ₁₂"] = beta ** 2 / (1 - M.S13_H9 * p["f13"])
        # H176
        xh = p["xH176"]
        a = mixing(torch.tan(xh) * (K1 + K2) / math.sqrt(2), xh, ms, w)
        out["H176 sin²θ₁₂"], out["H176 sin²θ₂₃"], out["H176 sin²θ₁₃"], out["H176 |sin δ|"] = a[0], a[1], a[2], a[3].abs()
        # K2-min (gepinnt) und H207
        target = M.S13_PIN * p["f13"]
        def g(k, phi_, ms_, w_, target_): return mixing(k * E1, phi_, ms_, w_)[2] - target_
        pd, msd, wd, td = phi.detach(), ms.detach(), w.detach(), t(float(target))
        kp = brentq(lambda k: float(g(t(k), pd, msd, wd, td)), 0.03, 0.1, xtol=1e-14)
        kp = newton_attach(g, kp, phi, ms, w, target)
        out["K2-min sin²θ₁₂ (gepinnt)"] = mixing(kp * E1, phi, ms, w)[0]
        b = mixing(torch.tan(phi) * math.sqrt(2) * E1, phi, ms, w)
        out["K2-min sin²θ₁₂ (tan φ)"], out["H207 sin²θ₂₃"], out["H207 sin²θ₁₃"] = b[0], b[1], b[2]
        # volles Modell (H261 V1, H263 Z01, SÂ)
        kap = p["lam"] * 6 * math.sqrt(2 / 3) * torch.sin(phi / 2)
        ang = torch.deg2rad(-p["a0"]) - phi / 2
        f = mixing(kap * (torch.cos(ang) * E1 + torch.sin(ang) * E2), phi, ms, w)
        out["Voll sin²θ₁₂"], out["Voll sin²θ₂₃"], out["Voll sin²θ₁₃"], out["Voll δ_CP [Grad]"] = f[0], f[1], f[2], f[4]
        out["H96 Ω_m"] = beta ** 2
        out["H15 m_W [GeV]"] = p["mZ"] * gL / torch.sqrt(1 + gL * gL)
        # H102
        th3 = (PI / 4 - gM / 2) / 3
        r2s = brentq(lambda r: float(ratio_light(th3.detach(), t(r))[0]) - float(p["me"] / p["mmu"]), 0.45, 0.55, xtol=1e-16)
        r2s = newton_attach(lambda r, th_, me_, mmu_: ratio_light(th_, r)[0] - me_ / mmu_, r2s, th3, p["me"], p["mmu"])
        out["H102 m_τ [MeV]"] = ratio_light(th3, r2s)[2] * p["mmu"]
        out["H227 m_τ Koide [MeV]"] = ratio_light(thK, r2K)[2] * p["mmu"]
        self.last = out
        return torch.stack([out[k] for k in NAMES])


def x0():
    return t([P0[n] for n in PAR])
