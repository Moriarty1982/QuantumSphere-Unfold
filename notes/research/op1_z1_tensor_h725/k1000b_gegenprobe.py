"""H725/k1000b: unabhaengige mpmath-Gegenprobe gemaess Nachtrag 3b0a2016.

Gruende und Grenzen stehen in Vorab_H725_Z1_Tensor.md, Nachtrag vom
02.01.2027. Keine vollstaendige Wolfram-Gegenprobe; keine Kriterien geaendert.
Eigene Implementation: 50 Stellen, K=192, 200 Bisektionsschritte,
Generator-Summation, q=1.02-Restschranke und numerische Tensoridentitaeten.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 50
HERE = Path(__file__).resolve().parent
K = 192
BISECTION_STEPS = 200
Q = mp.mpf("1.02")


def area(k: int) -> mp.mpf:
    return mp.sqrt(mp.mpf(k) * (k + 2) / 3)


def sums(x: mp.mpf, kmax: int = K) -> dict[str, mp.mpf]:
    def weights() -> object:
        for k in range(1, kmax + 1):
            yield 2 * mp.exp(-x * area(k))

    w = list(weights())
    z = mp.fsum(w)
    n1 = mp.fsum(w[k - 1] * area(k) for k in range(1, kmax + 1))
    n2 = mp.fsum(w[k - 1] * area(k) ** 2 for k in range(1, kmax + 1))
    mean = n1 / z
    second = n2 / z
    return {"Z": z, "N1": n1, "N2": n2, "A": mean, "M2": second,
            "V": second - mean**2, "logZ": mp.log(z)}


def log_z(x: mp.mpf) -> mp.mpf:
    return sums(x)["logZ"]


def bisect_root() -> mp.mpf:
    lo, hi = mp.mpf("1.2"), mp.mpf("1.4")
    flo, fhi = log_z(lo), log_z(hi)
    assert flo > 0 and fhi < 0
    for _ in range(BISECTION_STEPS):
        mid = (lo + hi) / 2
        fm = log_z(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2


def remaining_tail_intervals(x: mp.mpf, s: dict[str, mp.mpf]) -> dict[str, mp.mpf]:
    """Konservative Intervallbreiten; unabhaengige Parametrisierung q=1.02."""
    n = K + 1
    assert mp.mpf(n + 2) / (n + 1) <= Q
    assert mp.mpf((n + 2) ** 2) / (n + 1) ** 2 <= Q
    r = mp.exp(-x / mp.sqrt(3))
    assert Q * r < 1
    z_tail = 2 * r**n / (1 - r)
    c1 = (n + 1) / Q**n
    c2 = mp.mpf((n + 1) ** 2) / Q**n
    poly = (Q * r) ** n / (1 - Q * r)
    n1_tail = 2 / mp.sqrt(3) * c1 * poly
    n2_tail = mp.mpf(2) / 3 * c2 * poly
    z, n1, n2 = s["Z"], s["N1"], s["N2"]
    a_lo, a_hi = n1 / (z + z_tail), (n1 + n1_tail) / z
    m2_lo, m2_hi = n2 / (z + z_tail), (n2 + n2_tail) / z
    v_lo, v_hi = m2_lo - a_hi**2, m2_hi - a_lo**2
    return {"Z_tail": z_tail, "N1_tail": n1_tail, "N2_tail": n2_tail,
            "A_width": a_hi - a_lo, "V_width": v_hi - v_lo}


def txt(x: mp.mpf, digits: int = 35) -> str:
    return mp.nstr(x, digits, min_fixed=-12, max_fixed=12)


def main() -> None:
    x_m = bisect_root()
    s = sums(x_m)
    # Die Intervallbreiten liegen unter 1e-50 und brauchen eigene Guard-Stellen;
    # sonst waere die Subtraktion bei 50 Stellen zu 0.0 gerundet (Lauf 1 erhalten).
    with mp.workdps(90):
        tails = remaining_tail_intervals(x_m, s)
    a_m, v_m = s["A"], s["V"]
    ln2 = mp.log(2)
    gamma_l = x_m / ln2
    beta = mp.sqrt((gamma_l - 1) / (gamma_l + 1))
    eta = mp.atanh(beta)
    sigma_prime = v_m * s["logZ"] / a_m**2
    sigma_pp = -v_m / a_m
    c_edge = mp.sqrt(4 * ln2 * mp.sinh(2 * eta) / (-sigma_pp))
    right_derivative = 2 * ln2 * mp.sinh(2 * eta)
    maxwell_factor = mp.cosh(2 * eta)
    isotropic_factor = (2 * maxwell_factor + 1) / 3
    vector_factor = mp.cosh(eta)
    isotropic_gap = abs(isotropic_factor - gamma_l)
    vector_gap = abs(vector_factor - gamma_l)

    values = {
        "x_M": x_m, "A_M": a_m, "V_M": v_m, "sigma_pp": sigma_pp,
        "gamma_L": gamma_l, "beta_sym": beta, "eta": eta, "C_edge": c_edge,
        "maxwell_factor": maxwell_factor, "isotropic_factor": isotropic_factor,
        "vector_factor": vector_factor, "right_derivative": right_derivative,
    }

    # Numerische Tensoridentitaeten an vier fest bestimmten Punkten.
    residuals = {"maxwell": mp.mpf(0), "even": mp.mpf(0), "odd": mp.mpf(0), "isotropic": mp.mpf(0)}
    for a in (mp.mpf("0.1"), mp.mpf("0.37"), eta, mp.mpf("1.2")):
        rho, q, p = mp.mpf("1.3"), mp.mpf("0.2"), mp.mpf("0.7")
        f = lambda k00, k01, k11, aa: k00 * mp.cosh(aa)**2 + 2 * k01 * mp.sinh(aa) * mp.cosh(aa) + k11 * mp.sinh(aa)**2
        residuals["maxwell"] = max(residuals["maxwell"], abs(f(rho, 0, rho, a) - rho * mp.cosh(2 * a)))
        even = (f(rho, q, p, a) + f(rho, q, p, -a)) / 2
        residuals["even"] = max(residuals["even"], abs(even - rho * mp.cosh(2 * a) - (p - rho) * mp.sinh(a)**2))
        odd = (f(rho, q, p, a) - f(rho, q, p, -a)) / 2
        residuals["odd"] = max(residuals["odd"], abs(odd - q * mp.sinh(2 * a)))
        residuals["isotropic"] = max(residuals["isotropic"], abs(f(rho, 0, rho / 3, a) / rho - (2 * mp.cosh(2 * a) + 1) / 3))

    # p=rho und rho-3p=0: Determinante -2, also nur die Nulllesung.
    obstruction_determinant = mp.mpf(1) * (-3) - (-1) * 1
    fluid_only_zero = obstruction_determinant != 0

    checks = {
        "C1_root_residual": abs(s["logZ"]) < mp.mpf("1e-45"),
        "C1_Z_tail": tails["Z_tail"] < mp.mpf("1e-40"),
        "C1_A_tail": tails["A_width"] < mp.mpf("1e-30"),
        "C1_V_tail": tails["V_width"] < mp.mpf("1e-30"),
        "C1_sigma_prime_zero": abs(sigma_prime) < mp.mpf("1e-45"),
        "C1_gamma_transport": abs(maxwell_factor - gamma_l) < mp.mpf("1e-45"),
        "C2_numeric_maxwell": residuals["maxwell"] < mp.mpf("1e-45"),
        "C2_numeric_even": residuals["even"] < mp.mpf("1e-45"),
        "C2_numeric_odd": residuals["odd"] < mp.mpf("1e-45"),
        "C2_numeric_isotropic": residuals["isotropic"] < mp.mpf("1e-45"),
        "C2_isotropic_gap": isotropic_gap > mp.mpf("1e-3"),
        "C2_isotropic_gap_formula": abs(isotropic_gap - abs(1 - gamma_l) / 3) < mp.mpf("1e-45"),
        "C3_right_derivative": right_derivative > mp.mpf("1e-3"),
        "C4_vector_gap": vector_gap > mp.mpf("1e-3"),
        "H725b_obstruction": fluid_only_zero,
    }

    lines = [
        "H725/k1000b — mpmath-Gegenprobe gemaess Nachtrag 3b0a2016c66870fa741a72cd3cca526842543594",
        "Wolfram_Gesamtgegenprobe = OFFEN (not_activated und API-Transportfehler; siehe Entwicklungsnotiz)",
        f"mp_dps = {mp.mp.dps}", f"K_CROSS = {K}", f"bisect_steps = {BISECTION_STEPS}", "",
        "[Numerische Tensoralgebra]",
        *[f"{name}_residual_max = {txt(value, 12)}" for name, value in residuals.items()],
        f"obstruction_determinant = {txt(obstruction_determinant, 12)}", "",
        "[Zählpunkt und Kontrollwerte]",
        *[f"{name} = {txt(value)}" for name, value in values.items()],
        f"sigma_prime_residual = {txt(sigma_prime, 12)}",
        f"root_logZ_residual = {txt(s['logZ'], 12)}",
        f"isotropic_gap = {txt(isotropic_gap)}", f"vector_gap = {txt(vector_gap)}", "",
        "[AbschneideSchranken]",
        *[f"{name} = {txt(value, 12)}" for name, value in tails.items()], "",
        "[Checks]",
        *[f"{name} = {'PASS' if ok else 'FAIL'}" for name, ok in checks.items()],
    ]
    (HERE / "k1000b_out.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    data = {
        "test": "H725", "script": "k1000b", "method": "unabhaengige mpmath-Gegenprobe",
        "vorab_commit": "36bf68340519ebd8340548d3c009edc66b8b7091",
        "nachtrag_commit": "3b0a2016c66870fa741a72cd3cca526842543594",
        "wolfram_full_cross_check": "offen",
        "mp_dps": mp.mp.dps, "K_CROSS": K, "bisect_steps": BISECTION_STEPS,
        "values": {name: txt(value, 45) for name, value in values.items()},
        "additional": {"sigma_prime_residual": txt(sigma_prime, 15),
                       "root_logZ_residual": txt(s["logZ"], 15),
                       "isotropic_gap": txt(isotropic_gap, 45), "vector_gap": txt(vector_gap, 45)},
        "tails": {name: txt(value, 15) for name, value in tails.items()},
        "tensor_residuals": {name: txt(value, 15) for name, value in residuals.items()},
        "obstruction_determinant": txt(obstruction_determinant, 15),
        "checks": {name: bool(ok) for name, ok in checks.items()},
    }
    (HERE / "k1000b_daten.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines[-20:]))
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise SystemExit("FEHLER: " + ", ".join(failed))


if __name__ == "__main__":
    main()
