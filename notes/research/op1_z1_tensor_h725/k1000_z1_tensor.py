"""H725/k1000: Z1-Tensor- und M-Punkt-Audit.

Vorab-Notiz: Vorab_H725_Z1_Tensor.md, Commit
36bf68340519ebd8340548d3c009edc66b8b7091 (vor dieser Rechnung).
Keine Parameteranpassung und kein Kandidatenscan.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import sympy as sp

mp.mp.dps = 80
HERE = Path(__file__).resolve().parent
REPO = Path(__file__).resolve().parents[3]
K_MAIN = 256
Q_TAIL = mp.mpf("1.01")
TOL = mp.mpf("1e-11")


def a_value(k: int) -> mp.mpf:
    return mp.sqrt(mp.mpf(k * (k + 2)) / 3)


def raw_sums(x: mp.mpf, kmax: int) -> dict[str, mp.mpf]:
    """Unnormalisierte Summen und normierte Momente bis kmax."""
    ws = [2 * mp.exp(-x * a_value(k)) for k in range(1, kmax + 1)]
    av = [a_value(k) for k in range(1, kmax + 1)]
    z = mp.fsum(ws)
    n1 = mp.fsum(w * a for w, a in zip(ws, av))
    n2 = mp.fsum(w * a * a for w, a in zip(ws, av))
    mean = n1 / z
    second = n2 / z
    return {
        "Z": z,
        "N1": n1,
        "N2": n2,
        "A": mean,
        "M2": second,
        "V": second - mean * mean,
        "logZ": mp.log(z),
    }


def sigma(x: mp.mpf, kmax: int = K_MAIN) -> mp.mpf:
    s = raw_sums(x, kmax)
    return (s["logZ"] + x * s["A"]) / s["A"]


def tail_bounds(x: mp.mpf, kmax: int, s: dict[str, mp.mpf]) -> dict[str, mp.mpf]:
    """Rigorose, konservative Abschneideintervalle fuer Z, A und V.

    a_k >= k/sqrt(3) liefert die Z-Schranke. Fuer die Zaehler wird
    a_k <= (k+1)/sqrt(3) benutzt. Mit q=1.01 und n=kmax+1 gilt fuer
    alle k>=n: (k+2)/(k+1) <= q und ((k+2)/(k+1))^2 <= q; die
    Quotienten fallen mit k. Damit sind (k+1) <= C1 q^k und
    (k+1)^2 <= C2 q^k mit C1=(n+1)/q^n, C2=(n+1)^2/q^n.
    """
    n = kmax + 1
    q = Q_TAIL
    assert (n + 2) / (n + 1) <= q
    assert mp.mpf((n + 2) ** 2) / (n + 1) ** 2 <= q
    r = mp.exp(-x / mp.sqrt(3))
    assert q * r < 1

    z_tail = 2 * r**n / (1 - r)
    c1 = (n + 1) / q**n
    c2 = mp.mpf((n + 1) ** 2) / q**n
    polynomial_tail = (q * r) ** n / (1 - q * r)
    n1_tail = 2 / mp.sqrt(3) * c1 * polynomial_tail
    n2_tail = mp.mpf(2) / 3 * c2 * polynomial_tail

    z = s["Z"]
    n1 = s["N1"]
    n2 = s["N2"]
    a_low = n1 / (z + z_tail)
    a_high = (n1 + n1_tail) / z
    m2_low = n2 / (z + z_tail)
    m2_high = (n2 + n2_tail) / z
    v_low = m2_low - a_high**2
    v_high = m2_high - a_low**2
    return {
        "Z_tail": z_tail,
        "N1_tail": n1_tail,
        "N2_tail": n2_tail,
        "A_width": a_high - a_low,
        "V_width": v_high - v_low,
    }


def nstr(x: mp.mpf, digits: int = 35) -> str:
    return mp.nstr(x, digits, min_fixed=-12, max_fixed=12)


AUDIT = [
    {
        "bridge": "T1 Tensor",
        "status": "fehlt",
        "path": "notes/research/op1_hc_spur_rekonstruktion/op1_z1_boosttensor.md",
        "quote": "Die Zählung gibt bislang keinen solchen Tensor",
        "note": "Vorhanden sind Skalare der Gibbs-Leiter und ein extern angesetzter Tensor, aber keine Konstruktionsvorschrift K aus Z, A, V, s oder sigma.",
    },
    {
        "bridge": "T2 Boost-Gesetz",
        "status": "vorhanden (nur allgemeine Tensoralgebra, nicht aus S2 konstruiert)",
        "path": "notes/research/op1_hc_spur_rekonstruktion/op1_z1_boosttensor.md",
        "quote": "Für einen festen symmetrischen Tensor K",
        "note": "Die Auslese f(a)=K(U,U) ist fuer ein externes festes K registriert. Zusammen mit H520 bleibt die Transformation der S2-Zaehldaten ohne exaktes cosh-Gesetz; T2 allein schliesst die Kette nicht.",
        "second_path": "notes/research/hilbert_shift_felder_2026_11_24/immirzi_lorentz_allgemein_h520/Ergebnis_H520.md",
        "second_quote": "ohne exaktes Gesetz",
    },
    {
        "bridge": "T3 Flächentransport",
        "status": "fehlt",
        "path": "notes/research/op1_hc_spur_rekonstruktion/op1_z1_gibbs_bruecke.md",
        "quote": "ein mitbewegter Flächennenner",
        "note": "Der mitbewegte Nenner wird nur als nicht ausgeschlossene offene Moeglichkeit genannt. Eine registrierte Abbildung samt Nennerregel auf die Feldenergiedichte fehlt.",
    },
    {
        "bridge": "T4 M-Punktauswahl",
        "status": "fehlt",
        "path": "notes/research/op1_hc_spur_rekonstruktion/op1_z1_boosttensor.md",
        "quote": "auch keine Regel, die den physikalischen M-Punkt auf seiner Boost-Bahn auswählt",
        "note": "x_M ist durch Z=1 festgelegt; eine unabhaengige Gleichung fuer a_M ohne beta_sym oder Z1 ist im Quellenkreis nicht registriert.",
        "second_path": "notes/research/hilbert_shift_felder_2026_11_24/frames_e_b_h296/Ergebnis_H296_Frames_E_B.md",
        "second_quote": "Keine Feldinvariante legt dieses Verhältnis fest.",
    },
]


def verify_audit() -> list[dict[str, str]]:
    verified = []
    for item in AUDIT:
        text = (REPO / item["path"]).read_text(encoding="utf-8")
        assert item["quote"] in text, (item["bridge"], "Hauptzitat nicht gefunden")
        if "second_path" in item:
            second = (REPO / item["second_path"]).read_text(encoding="utf-8")
            assert item["second_quote"] in second, (item["bridge"], "Zweitquote nicht gefunden")
        verified.append({k: v for k, v in item.items() if k not in {"second_path", "second_quote"}})
    return verified


def tensor_checks() -> dict[str, object]:
    a, rho, q, p = sp.symbols("a rho q p", real=True)
    f = rho * sp.cosh(a) ** 2 + 2 * q * sp.sinh(a) * sp.cosh(a) + p * sp.sinh(a) ** 2
    maxwell = sp.simplify(sp.expand_trig(f.subs({q: 0, p: rho}) - rho * sp.cosh(2 * a)))
    even = sp.simplify(
        sp.expand_trig((f + f.subs(a, -a)) / 2 - rho * sp.cosh(2 * a) - (p - rho) * sp.sinh(a) ** 2)
    )
    odd = sp.simplify(sp.expand_trig((f - f.subs(a, -a)) / 2 - q * sp.sinh(2 * a)))
    iso = sp.simplify(
        sp.expand_trig(f.subs({q: 0, p: rho / 3}) / rho - (2 * sp.cosh(2 * a) + 1) / 3)
    )
    assert maxwell == 0, maxwell
    assert even == 0, even
    assert odd == 0, odd
    assert iso == 0, iso
    fluid_solutions = sp.solve([p - rho, rho - 3 * p, p + rho], [rho, p], dict=True)
    assert fluid_solutions and all(
        sol.get(rho) == 0 and sol.get(p) == 0 for sol in fluid_solutions
    ), fluid_solutions
    return {
        "maxwell_residual_symbolic": str(maxwell),
        "even_residual_symbolic": str(even),
        "odd_residual_symbolic": str(odd),
        "isotropic_residual_symbolic": str(iso),
        "fluid_solutions": str(fluid_solutions),
        "fluid_only_zero": bool(fluid_solutions) and all(
            sol.get(rho) == 0 and sol.get(p) == 0 for sol in fluid_solutions
        ),
        "obstruction": "Boost verlangt p=rho; Spurfreiheit rho-3p=0 verlangt p=rho/3; Maxwell-Laengsdruck p_L=-rho. Die Symbolloesung kennt nur rho=p=0.",
    }


def main() -> None:
    audit = verify_audit()
    tensor = tensor_checks()

    root = mp.findroot(lambda x: raw_sums(x, K_MAIN)["logZ"], (mp.mpf("1.2"), mp.mpf("1.4")))
    s = raw_sums(root, K_MAIN)
    tails = tail_bounds(root, K_MAIN, s)
    assert abs(s["logZ"]) < mp.mpf("1e-60")
    assert tails["Z_tail"] < mp.mpf("1e-40")
    assert tails["A_width"] < mp.mpf("1e-30")
    assert tails["V_width"] < mp.mpf("1e-30")

    x_m = root
    a_m = s["A"]
    v_m = s["V"]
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
        "x_M": x_m,
        "A_M": a_m,
        "V_M": v_m,
        "sigma_pp": sigma_pp,
        "gamma_L": gamma_l,
        "beta_sym": beta,
        "eta": eta,
        "C_edge": c_edge,
        "maxwell_factor": maxwell_factor,
        "isotropic_factor": isotropic_factor,
        "vector_factor": vector_factor,
        "right_derivative": right_derivative,
    }

    checks = {
        "C1_root_residual": abs(s["logZ"]) < mp.mpf("1e-60"),
        "C1_Z_tail": tails["Z_tail"] < mp.mpf("1e-40"),
        "C1_A_tail": tails["A_width"] < mp.mpf("1e-30"),
        "C1_V_tail": tails["V_width"] < mp.mpf("1e-30"),
        "C1_sigma_prime_zero": abs(sigma_prime) < mp.mpf("1e-60"),
        "C1_gamma_transport": abs(maxwell_factor - gamma_l) < mp.mpf("1e-60"),
        "C2_isotropic_gap": isotropic_gap > mp.mpf("1e-3"),
        "C2_isotropic_gap_formula": abs(isotropic_gap - abs(1 - gamma_l) / 3) < mp.mpf("1e-60"),
        "C3_right_derivative": right_derivative > mp.mpf("1e-3"),
        "C4_vector_gap": vector_gap > mp.mpf("1e-3"),
        "H725a_not_4_of_4": sum(item["status"].startswith("vorhanden") for item in audit) < 4,
        "H725b_obstruction": tensor["fluid_only_zero"],
    }

    lines = [
        "H725/k1000 — Vorab 36bf68340519ebd8340548d3c009edc66b8b7091",
        f"mp_dps = {mp.mp.dps}",
        f"K_MAIN = {K_MAIN}",
        "",
        "[Audit T1–T4]",
    ]
    for item in audit:
        lines.append(f"{item['bridge']}: {item['status']}")
        lines.append(f"  Quelle: {item['path']}")
        lines.append(f"  Zitat: {item['quote']}")
        lines.append(f"  Einordnung: {item['note']}")
    lines += [
        "",
        "[Tensoralgebra]",
        f"maxwell_residual_symbolic = {tensor['maxwell_residual_symbolic']}",
        f"even_residual_symbolic = {tensor['even_residual_symbolic']}",
        f"odd_residual_symbolic = {tensor['odd_residual_symbolic']}",
        f"isotropic_residual_symbolic = {tensor['isotropic_residual_symbolic']}",
        f"fluid_solutions = {tensor['fluid_solutions']}",
        f"obstruction = {tensor['obstruction']}",
        "",
        "[Zählpunkt und Kontrollwerte]",
    ]
    for name, value in values.items():
        lines.append(f"{name} = {nstr(value, 35)}")
    lines += [
        f"sigma_prime_residual = {nstr(sigma_prime, 12)}",
        f"root_logZ_residual = {nstr(s['logZ'], 12)}",
        f"isotropic_gap = {nstr(isotropic_gap, 35)}",
        f"vector_gap = {nstr(vector_gap, 35)}",
        "",
        "[AbschneideSchranken]",
    ]
    for name, value in tails.items():
        lines.append(f"{name} = {nstr(value, 12)}")
    lines += ["", "[Checks]"]
    lines += [f"{name} = {'PASS' if ok else 'FAIL'}" for name, ok in checks.items()]
    lines.append(f"bridges_present = {sum(item['status'].startswith('vorhanden') for item in audit)}/4")
    lines.append("H725a = NEGATIVBEFUND (4/4 nicht erfüllt)" if checks["H725a_not_4_of_4"] else "H725a = PRÜFUNG ERFORDERLICH")
    lines.append("H725b = WIDERLEGT (Isotropie-Obstruktion, symbolisch exakt)")

    output = "\n".join(lines) + "\n"
    (HERE / "k1000_out.txt").write_text(output, encoding="utf-8", newline="\n")

    fundstellen = ["# H725/k1000: Fundstellen zum begrenzten Audit", ""]
    for item in AUDIT:
        fundstellen += [
            f"## {item['bridge']} — {item['status']}",
            f"- Quelle: `{item['path']}`",
            f"- Zitat: „{item['quote']}“",
            f"- Einordnung: {item['note']}",
        ]
        if "second_path" in item:
            fundstellen += [
                f"- Gegenquelle: `{item['second_path']}`",
                f"- Zitat: „{item['second_quote']}“",
            ]
        fundstellen.append("")
    fundstellen += [
        "## Grenze",
        "Die Klassifikation gilt nur für den in der Vorab-Notiz deklarierten Quellenkreis. Eine nur als offen genannte Möglichkeit wurde nicht als registrierte Brücke gewertet.",
        "",
    ]
    (HERE / "k1000_fundstellen.md").write_text("\n".join(fundstellen), encoding="utf-8", newline="\n")

    data = {
        "test": "H725",
        "script": "k1000",
        "vorab_commit": "36bf68340519ebd8340548d3c009edc66b8b7091",
        "mp_dps": mp.mp.dps,
        "K_MAIN": K_MAIN,
        "values": {name: nstr(value, 60) for name, value in values.items()},
        "additional": {
            "sigma_prime_residual": nstr(sigma_prime, 20),
            "root_logZ_residual": nstr(s["logZ"], 20),
            "isotropic_gap": nstr(isotropic_gap, 60),
            "vector_gap": nstr(vector_gap, 60),
        },
        "tails": {name: nstr(value, 20) for name, value in tails.items()},
        "tensor": tensor,
        "audit": audit,
        "checks": {name: bool(ok) for name, ok in checks.items()},
    }
    (HERE / "k1000_daten.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    print("\n".join(lines[-18:]))
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise SystemExit("FEHLER: " + ", ".join(failed))


if __name__ == "__main__":
    main()
