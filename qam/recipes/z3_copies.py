"""Exact MMA recipes for the Z3/Z6 rule of the three G2 copies in the sedenions.

Sources (round v4.10.0-r76, Theoremlets r76.5, r76.6 and r76.9):

* H241 (``notes/research/hilbert_shift_felder_2026_11_24/xor_kopien_h241/``):
  product rule u_a(p) u_b(q) = -(p.q)[cos(b-a) + sin(b-a) e8] + u_{-(a+b)}(p x q)
  and the copy law k1 + k2 + k3 = 0 (mod 3);
* H242 (``kernel_xor_h242/``): span{1, K1, K2, K3} closes exactly for
  a1 + a2 + a3 = 0 (mod pi); 9 of the 27 copy assignments close, namely those
  with g1 + g2 + g3 = 0 (mod 3);
* H245 (``z6_zweig_h245/``): the Z2 of Z6 is the reflection delta -> pi/3 - delta,
  which turns cos 3 delta; the branch sign follows from sqrt(m) >= 0 in the Im
  sector (delta <= pi/12) and N-hat real in the Re sector (delta <= pi/6, H173).

Conventions are those of k457/k458: Cayley-Dickson product
(a, b)(c, d) = (ac - conj(d) b, da + b conj(c)), e8 is the fourth wall,
u_a(p) = (cos a p, sin a p) for an imaginary octonion p, copy g in Z3 has the
phase a = g * 2 pi / 3 (H138: v = (1, 0), (-1/2, +-sqrt3/2)), e3 = e1 e2.

All arithmetic is exact: rationals for angles (in units of pi), and the field
Q(sqrt3) for cos and sin on the grid of multiples of pi/6.  No floating point
enters any verdict.  Passing a recipe never closes OP1-OP5, C5 or C6/T2.
"""

import functools
import itertools
import re
from fractions import Fraction

from . import outcome

RATIONAL = re.compile(r"-?[0-9]{1,7}(?:/[1-9][0-9]{0,6})?")
SOURCES = {
    "H241": "notes/research/hilbert_shift_felder_2026_11_24/xor_kopien_h241/Ergebnis_H241_XOR_Kopien.md",
    "H242": "notes/research/hilbert_shift_felder_2026_11_24/kernel_xor_h242/Ergebnis_H242_Kernel_XOR.md",
    "H245": "notes/research/hilbert_shift_felder_2026_11_24/z6_zweig_h245/Ergebnis_H245_Z6_Zweig.md",
    "r76": "sources/research/parts/v4100-post-release-layers.tex (section v4.10.0-r76)",
}
COPY_PREMISES = [
    "Copies V1, V2, V3 of H138 with v = (1, 0), (-1/2, +sqrt3/2), (-1/2, -sqrt3/2); copy g has phase g*2pi/3 (mod pi)",
    "Cayley-Dickson convention (a,b)(c,d) = (ac - conj(d) b, da + b conj(c)) of k457/k458; e8 is the fourth wall",
    "Reading 'XOR' for the linear parity and for the product law (H241, set)",
]


# ---------------------------------------------------------------- exact numbers


class Q3:
    """Exact number a + b*sqrt(3) with rational a, b."""

    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        return Q3(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Q3(self.a - other.a, self.b - other.b)

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __mul__(self, other):
        if not isinstance(other, Q3):
            other = Q3(other)
        return Q3(self.a * other.a + 3 * self.b * other.b, self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Q3):
            other = Q3(other)
        return self.a == other.a and self.b == other.b

    def __hash__(self):
        return hash((self.a, self.b))

    def sign(self):
        """Exact sign of a + b sqrt3."""
        sa = (self.a > 0) - (self.a < 0)
        sb = (self.b > 0) - (self.b < 0)
        if sa == sb or sb == 0:
            return sa
        if sa == 0:
            return sb
        # opposite signs: compare a^2 with 3 b^2
        big = self.a * self.a - 3 * self.b * self.b
        return sa if big > 0 else (sb if big < 0 else 0)

    def text(self):
        if self.b == 0:
            return str(self.a)
        if self.a == 0:
            return f"{self.b}*sqrt3"
        return f"{self.a}{'+' if self.b > 0 else '-'}{abs(self.b)}*sqrt3"


ZERO, ONE = Q3(0), Q3(1)
HALF = Fraction(1, 2)
# cos and sin of m*pi/6 for m = 0..5; m + 6 flips both signs.
_COS6 = [Q3(1), Q3(0, HALF), Q3(HALF), Q3(0), Q3(-HALF), Q3(0, -HALF)]
_SIN6 = [Q3(0), Q3(HALF), Q3(0, HALF), Q3(1), Q3(0, HALF), Q3(HALF)]


def cos6(m):
    m %= 12
    return _COS6[m] if m < 6 else -_COS6[m - 6]


def sin6(m):
    m %= 12
    return _SIN6[m] if m < 6 else -_SIN6[m - 6]


# ---------------------------------------------------------------- sedenions


def _conj(x):
    return [x[0]] + [-c for c in x[1:]]


def _cd_mul(x, y):
    """Cayley-Dickson product of k457 on integer vectors (used to build the table)."""
    n = len(x)
    if n == 1:
        return [x[0] * y[0]]
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    left = [s - t for s, t in zip(_cd_mul(a, c), _cd_mul(_conj(d), b))]
    right = [s + t for s, t in zip(_cd_mul(d, a), _cd_mul(b, _conj(c)))]
    return left + right


def _basis_table():
    table = {}
    for i in range(16):
        for j in range(16):
            ei = [int(k == i) for k in range(16)]
            ej = [int(k == j) for k in range(16)]
            z = _cd_mul(ei, ej)
            (k,) = [k for k in range(16) if z[k]]
            table[i, j] = (z[k], k)
    return table


TABLE = _basis_table()


def smul(x, y):
    """Exact sedenion product of two length-16 lists of Q3."""
    z = [ZERO] * 16
    for i, xi in enumerate(x):
        if xi == ZERO:
            continue
        for j, yj in enumerate(y):
            if yj == ZERO:
                continue
            sign, k = TABLE[i, j]
            term = xi * yj
            z[k] = z[k] + term if sign > 0 else z[k] - term
    return z


def u(m, p):
    """u_a(p) = (cos a p, sin a p) with a = m*pi/6; p is a length-8 octonion list."""
    c, s = cos6(m), sin6(m)
    return [c * x for x in p] + [s * x for x in p]


def dot(x, y):
    total = ZERO
    for a, b in zip(x, y):
        total = total + a * b
    return total


def unit(k, n=8):
    return [ONE if i == k else ZERO for i in range(n)]


# ---------------------------------------------------------------- argument checks


def _check_keys(args, allowed):
    keys = set(args)
    if keys not in allowed:
        raise ValueError(f"Unexpected argument keys {sorted(keys)}; allowed sets: "
                         + "; ".join(str(sorted(a)) for a in allowed))


def _rational(value, name):
    if type(value) is int:
        if abs(value) >= 10 ** 7:
            raise ValueError(f"{name} is out of range")
        return Fraction(value)
    if not isinstance(value, str) or not RATIONAL.fullmatch(value):
        raise ValueError(f"{name} must be an integer or a bounded rational string such as '-1/6'")
    return Fraction(value)


def _grid_angle(value, name):
    """Rational multiple of pi on the grid pi/6, returned as m with angle m*pi/6 (mod 2pi)."""
    t = _rational(value, name)
    m = 6 * t
    if m.denominator != 1:
        raise ValueError(f"{name} must be a multiple of pi/6 (given in units of pi), exact arithmetic is in Q(sqrt3)")
    return int(m) % 12


def _copy_index(value, name):
    if type(value) is not int or value not in (0, 1, 2):
        raise ValueError(f"{name} must be a copy index 0, 1 or 2")
    return value


def _octonion(value, name):
    """Imaginary octonion: basis index 1..7 or a list of 7 rational coefficients of e1..e7."""
    if type(value) is int:
        if not 1 <= value <= 7:
            raise ValueError(f"{name} as a basis unit must be in 1..7")
        return unit(value), f"e{value}"
    if not isinstance(value, list) or len(value) != 7:
        raise ValueError(f"{name} must be a unit index 1..7 or a list of 7 rational coefficients")
    coeffs = [_rational(c, f"{name}[{i + 1}]") for i, c in enumerate(value)]
    if not any(coeffs):
        raise ValueError(f"{name} must not be zero")
    return [ZERO] + [Q3(c) for c in coeffs], [str(c) for c in coeffs]


def _angle_text(m):
    t = Fraction(m, 6)
    return f"{t}*pi" if t else "0"


# ---------------------------------------------------------------- recipe 1: copy closure (H242)


def _closure(phases_m):
    """Closure of span{1, K1, K2, K3}, K_k = u_{a_k}(e_k), e3 = e1 e2; exact residues."""
    basis = [unit(0, 16)] + [u(m, unit(k)) for m, k in zip(phases_m, (1, 2, 3))]
    residues = set()
    for x in basis:
        for y in basis:
            z = smul(x, y)
            r = z
            for s in basis:
                c = dot(z, s)
                r = [ri - c * si for ri, si in zip(r, s)]
            residues.add(dot(r, r))
    worst = max(residues, key=functools.cmp_to_key(lambda x, y: (x - y).sign()))
    total = sum(phases_m) % 12
    sin_sq = sin6(total) * sin6(total)
    return {
        "closes": worst == ZERO,
        "max_squared_residue": worst.text(),
        "sin_squared_of_phase_sum": sin_sq.text(),
        "residue_equals_sin_squared": worst == sin_sq,
        "phase_sum_mod_pi_is_zero": total % 6 == 0,
    }


def _copy_status():
    return {
        "verdict": "H242 holds, not blind (N1-N4 follow from the product rule of H241)",
        "derived": "phase rule a3 = -(a1+a2); closing residue |sin(a1+a2+a3)|; 9 of 27 closing copy assignments",
        "set": "embedding z e_k -> (Re z e_k, Im z e_k), i -> wall e8; choice e1, e2, e3 = e1 e2 in O",
        "open": "whether the Z3 charge of the kernels is the generation number (masses, mixing and a reason "
                "that each kernel carries a copy are missing); copies = generations not shown (H140-H143)",
        "not_blind": True,
        "sources": [SOURCES["H242"], SOURCES["r76"]],
    }


def copy_rule(args):
    """Recipe z3.copy-rule: closure of a kernel triple for a copy assignment (g1, g2, g3)."""
    _check_keys(args, ({"recipe", "assignment"}, {"recipe", "enumerate"}, {"recipe", "phases"}))
    premises = COPY_PREMISES + [
        "Embedding z e_k -> (Re z e_k, Im z e_k), i -> wall e8 (H242, set)",
        "Kernel directions e1, e2, e3 = e1 e2 in O (H242, set)",
    ]
    obligations = []
    if "enumerate" in args:
        if args["enumerate"] is not True:
            raise ValueError("enumerate must be true")
        rows, closed = [], []
        for g in itertools.product(range(3), repeat=3):
            check = _closure([4 * k for k in g])
            rule = sum(g) % 3 == 0
            rows.append({"assignment": list(g), "closes": check["closes"], "rule_sum_mod3_zero": rule,
                         "max_squared_residue": check["max_squared_residue"]})
            if check["closes"]:
                closed.append(list(g))
        agree = all(r["closes"] == r["rule_sum_mod3_zero"] and
                    r["max_squared_residue"] in ("0", "3/4") for r in rows)
        if len(closed) != 9 or not agree:
            obligations.append("Exact enumeration disagrees with H242 (expected 9 of 27, exactly g1+g2+g3 = 0 mod 3)")
        result = {
            "recipe": "z3.copy-rule", "mode": "enumerate",
            "closing_assignments": closed, "closing_count": len(closed), "total": 27,
            "matches_rule_g1_g2_g3_sum_zero_mod_3": agree,
            "all_in_one_copy": sum(1 for g in closed if len(set(g)) == 1),
            "one_in_each_copy": sum(1 for g in closed if len(set(g)) == 3),
            "rows": rows, "status": _copy_status(),
        }
        return outcome(result, obligations, premises)
    if "assignment" in args:
        g = args["assignment"]
        if not isinstance(g, list) or len(g) != 3:
            raise ValueError("assignment must be a list of three copy indices")
        g = [_copy_index(v, f"assignment[{i}]") for i, v in enumerate(g)]
        phases = [4 * k for k in g]
        mode = "assignment"
    else:
        ph = args["phases"]
        if not isinstance(ph, list) or len(ph) != 3:
            raise ValueError("phases must be a list of three angles (units of pi, multiples of 1/6)")
        phases = [_grid_angle(v, f"phases[{i}]") for i, v in enumerate(ph)]
        g = None
        mode = "phases"
    check = _closure(phases)
    result = {"recipe": "z3.copy-rule", "mode": mode,
              "phases": [_angle_text(m) for m in phases], **check, "status": _copy_status()}
    if g is not None:
        result["assignment"] = g
        result["rule_sum_mod3_zero"] = sum(g) % 3 == 0
        if result["rule_sum_mod3_zero"] != check["closes"]:
            obligations.append("Exact closure disagrees with the Z3 rule of H242")
    if not check["residue_equals_sin_squared"]:
        obligations.append("Closing residue differs from sin^2 of the phase sum (H242 N2)")
    if not check["closes"]:
        obligations.append("span{1,K1,K2,K3} is not a quaternion subalgebra: the declared phases violate "
                           "a1+a2+a3 = 0 (mod pi), i.e. g1+g2+g3 = 0 (mod 3) for copies")
    return outcome(result, obligations, premises)


# ---------------------------------------------------------------- recipe 2: product rule (H241)


def _product_check(ma, mb, p, q):
    lhs = smul(u(ma, p), u(mb, q))
    pq = smul(p + [ZERO] * 8, q + [ZERO] * 8)[:8]
    cross = [ZERO] + pq[1:8]
    d = dot(p, q)
    rhs = u((-(ma + mb)) % 12, cross)
    rhs[0] = rhs[0] - d * cos6(mb - ma)
    rhs[8] = rhs[8] - d * sin6(mb - ma)
    real_ok = pq[0] == -d
    return all(a == b for a, b in zip(lhs, rhs)) and real_ok


def _copy_of(m):
    """Copy index g of a phase m*pi/6 that is a copy (multiple of pi/3, read mod pi), else None."""
    if m % 2:
        return None
    return (2 * (m // 2)) % 3  # m = 2j gives phase j*pi/3; mod pi, j -> copy 2j mod 3


def product_rule(args):
    """Recipe z3.product-rule: exact check of the H241 product rule by sedenion multiplication."""
    base = ({"recipe", "alpha", "beta"}, {"recipe", "copies"})
    allowed = tuple(b | extra for b in base for extra in (set(), {"p", "q"}))
    _check_keys(args, allowed)
    if "p" in args:
        p, ptxt = _octonion(args["p"], "p")
        q, qtxt = _octonion(args["q"], "q")
        pairs = [(p, q, ptxt, qtxt)]
    else:
        pairs = [(unit(i), unit(j), f"e{i}", f"e{j}") for i in range(1, 8) for j in range(1, 8)]
    if "copies" in args:
        c = args["copies"]
        if c == "all":
            angle_pairs = [(4 * a, 4 * b) for a in range(3) for b in range(3)]
        elif isinstance(c, list) and len(c) == 2:
            a, b = (_copy_index(v, f"copies[{i}]") for i, v in enumerate(c))
            angle_pairs = [(4 * a, 4 * b)]
        else:
            raise ValueError("copies must be a list of two copy indices or the string 'all'")
    else:
        angle_pairs = [(_grid_angle(args["alpha"], "alpha"), _grid_angle(args["beta"], "beta"))]
    rows, failures = [], 0
    for ma, mb in angle_pairs:
        ok = all(_product_check(ma, mb, p, q) for p, q, _, _ in pairs)
        failures += not ok
        mg = (-(ma + mb)) % 12
        ga, gb, gg = _copy_of(ma), _copy_of(mb), _copy_of(mg)
        row = {"alpha": _angle_text(ma), "beta": _angle_text(mb), "product_phase": _angle_text(mg),
               "identity_holds_exactly": ok,
               "scalar_part": "-(p.q)[cos(beta-alpha) + sin(beta-alpha) e8], "
                              f"cos = {cos6(mb - ma).text()}, sin = {sin6(mb - ma).text()}"}
        if None not in (ga, gb):
            row.update({"copy_alpha": ga, "copy_beta": gb, "copy_product": gg,
                        "charge_conserved_mod_3": (ga + gb + gg) % 3 == 0,
                        "table": f"V{ga + 1}*V{gb + 1} -> V{gg + 1}"})
        rows.append(row)
    obligations = []
    if failures:
        obligations.append(f"Product rule of H241 fails exactly for {failures} angle pair(s)")
    if any(r.get("charge_conserved_mod_3") is False for r in rows):
        obligations.append("Copy charge k1+k2+k3 = 0 (mod 3) violated")
    result = {
        "recipe": "z3.product-rule",
        "identity": "u_a(p) u_b(q) = -(p.q)[cos(b-a) + sin(b-a) e8] + u_{-(a+b)}(p x q)",
        "octonion_pairs": [[pt, qt] for _, _, pt, qt in pairs] if len(pairs) == 1 else "all 49 basis pairs e_i, e_j (i, j = 1..7)",
        "rows": rows,
        "status": {
            "verdict": "H241 holds, not blind; the product rule was found while computing (k457c) and proved symbolically (k457b)",
            "derived": "product rule; Z3 law of the copies k1+k2+k3 = 0 (mod 3); each copy an isomorphic image of O",
            "set": "reading 'XOR' for the linear parity and for the product law; RAID terms (H239/H240)",
            "open": "whether the Z3 law means anything physical (form of a generation rule, not shown); role of the e8 part "
                    "for products of different copies",
            "not_blind": True, "after_the_fact": "product rule (k457c)",
            "sources": [SOURCES["H241"], SOURCES["r76"]],
        },
    }
    return outcome(result, obligations, COPY_PREMISES)


# ---------------------------------------------------------------- recipe 3: Z6 reflection and branch (H245)


def _cos_sign(t):
    """Exact sign of cos(t*pi) for rational t."""
    t %= 2
    if t in (HALF, Fraction(3, 2)):
        return 0
    return 1 if (t < HALF or t > Fraction(3, 2)) else -1


def _fundamental(d):
    """Spectral class d -> -d, d -> d + 2pi/3; fundamental domain [0, pi/3] (k462 fund)."""
    d %= Fraction(2, 3)
    return Fraction(2, 3) - d if d > Fraction(1, 3) else d


def _validity(d):
    """Exact validity data at a fundamental-domain point d (units of pi)."""
    root_ok, root_zero = True, False
    for k in range(3):
        t = (d + Fraction(2 * k, 3)) % 2  # r_k = 1 + sqrt2 cos(t pi) >= 0  <=>  cos(t pi) >= -1/sqrt2
        if Fraction(3, 4) < t < Fraction(5, 4):
            root_ok = False
        if t in (Fraction(3, 4), Fraction(5, 4)):
            root_zero = True
    b2_sign = _cos_sign(d) * _cos_sign(d + Fraction(1, 3))  # b^2 = cos d cos(d + pi/3)
    return {
        "delta": f"{d}*pi" if d else "0",
        "cos3delta_sign": _cos_sign(3 * d),
        "roots_nonnegative": root_ok,
        "a_root_vanishes": root_zero,
        "b_squared_sign": b2_sign,
        "nhat_real": b2_sign >= 0,
        "im_interval_[0,pi/12]": d <= Fraction(1, 12),
        "re_interval_[0,pi/6]": d <= Fraction(1, 6),
    }


def branch_reflection(args):
    """Recipe z6.branch-reflection: mirror delta -> pi/3 - delta, sign of cos 3 delta, validity guards."""
    _check_keys(args, ({"recipe", "delta", "sector"},))
    if args["sector"] not in ("Im", "Re"):
        raise ValueError("sector must be 'Im' (charged leptons, c = 1) or 'Re' (neutral leptons, c = 0)")
    sector = args["sector"]
    raw = _rational(args["delta"], "delta")
    d = _fundamental(raw)
    mirror = Fraction(1, 3) - d
    here, there = _validity(d), _validity(mirror)
    for v in (here, there):  # exact angle analysis must reproduce the H245 intervals
        if v["roots_nonnegative"] != v["im_interval_[0,pi/12]"] or v["nhat_real"] != v["re_interval_[0,pi/6]"]:
            raise RuntimeError("Exact validity analysis disagrees with the H245 intervals")
    key = "roots_nonnegative" if sector == "Im" else "nhat_real"
    admissible = [name for name, v in (("given", here), ("mirror", there)) if v[key]]
    obligations = []
    if not here[key]:
        if sector == "Im":
            obligations.append("Validity condition sqrt(m) >= 0 (Im sector) violated: delta in the fundamental "
                               "domain exceeds pi/12, a charged-lepton root is negative")
        else:
            obligations.append("Validity condition N-hat real (Re sector, setting H173) violated: delta in the "
                               "fundamental domain exceeds pi/6, b^2 < 0")
    result = {
        "recipe": "z6.branch-reflection",
        "sector": sector,
        "delta_input": f"{raw}*pi" if raw else "0",
        "delta_fundamental": here["delta"],
        "mirror": there["delta"],
        "cos3delta_sign": here["cos3delta_sign"],
        "mirror_cos3delta_sign": there["cos3delta_sign"],
        "reflection_turns_cos3delta": here["cos3delta_sign"] == -there["cos3delta_sign"],
        "given": here,
        "mirrored": there,
        "admissible_in_sector": admissible,
        "selected_cos3delta_signs": sorted({(here if n == "given" else there)["cos3delta_sign"] for n in admissible}),
        "status": {
            "verdict": "H245 holds by the advance criteria; parts A-D and F not blind, only the random control E was blind "
                       "(E is not reproduced by this recipe)",
            "derived": "ranges [0, pi/6] and [0, pi/12]; reflection r -> 2 - r and the sign of cos 3 delta; invariance under J; "
                       "branch choice for phi > 0 and exclusion of phi < 0",
            "set": "N-hat real (H173); sqrt(m) >= 0 for charged leptons as the reading of the measured quantity; circulant sector, "
                   "tree level, K = 2/3, common rotation phi (H221)",
            "author_decision": "28 Nov 2026, 22:37: the branch sign is carried as a consequence of the validity conditions; "
                               "q < 0 is no longer a setting of its own (r76.9)",
            "honest_limit": "the branch sign is a consequence given the two validity conditions; N-hat real is itself set; "
                            "phi stays the one measured number; OP4 stays open",
            "not_blind": True,
            "sources": [SOURCES["H245"], SOURCES["r76"]],
        },
    }
    premises = [
        "N-hat real: setting H173, used as validity condition in the Re sector",
        "sqrt(m) >= 0 for the charged leptons: usual reading of the measured quantity under which the measured Koide relation holds (Im sector)",
        "Circulant sector, tree level, K = 2/3, common rotation phi (H221)",
        "Sector assignment Re (neutral leptons, c = 0) / Im (charged leptons, c = 1) under H99",
        "Spectral class delta -> -delta, delta -> delta + 2pi/3 with fundamental domain [0, pi/3] (k462)",
    ]
    return outcome(result, obligations, premises)


RECIPES = {
    "z3.copy-rule": copy_rule,
    "z3.product-rule": product_rule,
    "z6.branch-reflection": branch_reflection,
}
