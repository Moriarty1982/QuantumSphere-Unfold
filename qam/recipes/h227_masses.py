"""MMA recipe ``lep.h227-masses``: the H227 lepton mass formula.

Three inputs (the common rotation angle phi and the two sector scales
mu_e, mu_nu) give the six lepton masses, the neutrino mass sum, m_beta, the
m_betabeta interval over free Majorana phases, the m_betabeta value in the
Brannen sign reading and the Koide value of both sectors.

Sources (append-only companion layers and research notes):

* H227, k441: ``notes/research/hilbert_shift_felder_2026_11_24/massen_bilanz_h227/``
  (formula, data, conventions; this module follows ``k441_test_h227.py``);
* companion round v4.10.0-r73.10 (balance of the lepton masses),
  r74.10 (H236: q -> 0^-), r75.2-r75.4 (dated register of v5.6.0) and
  r76.9 (H245: the branch sign is a consequence of the validity conditions
  sqrt(m) >= 0 in the Im sector and N-hat real in the Re sector).

Model (r73 setting): in each lepton sector s,
``sqrt(m_k) = mu_s (1 + sqrt(2) cos(delta_s + 2 pi k / 3))``, k = 0, 1, 2.
Candidate branches (r73.5): Im sector pi/12 - phi or pi/4 + phi, Re sector
pi/6 - phi or pi/6 + phi.  The branch is not set: it is the unique candidate
that satisfies the validity condition of its sector (r76.9, k462).  A request
whose phi leaves a sector without a unique admissible branch, or breaks the
H99 assignment (negative lightest neutrino root), returns obligations, so the
MMA status is ``guard``; it is never rejected for physics reasons.

Scales follow H227: mu_e^2 = m_e / r_min^2 at the Im branch (fit to the
electron pole mass), mu_nu^2 = sqrt(Delta m^2_31 / (r_3^4 - r_1^4)) (fit to
Delta m^2_31, normal ordering).  Alternatively the scales can be given
directly.  Uncertainties (fit mode only) are linear propagation of the
errors of phi and Delta m^2_31; H227 used a Monte Carlo with 20000 samples,
which agrees to the printed rounding.

The store modules ``qam.store.koide_review`` and ``qam.store.hc_koide_bridge``
hold no reusable Koide function (they register source reviews and need
sqlalchemy).  Their convention is reused: the Koide comparison domain there
is a triple of real nonnegative principal roots; ``K_principal_roots`` below
is evaluated on that domain (|r|), ``K_signed_roots`` on the Brannen roots.

Passing this recipe closes no open problem: phi is a measured input and its
value is not derived (r74.D, OP3 open); the masses are not blind.
"""

import math
import re
from fractions import Fraction

from qam.recipes import outcome

RECIPE = "lep.h227-masses"

SQRT2 = math.sqrt(2.0)
TWO_PI_3 = 2.0 * math.pi / 3.0
TOL = 1e-12  # boundary tolerance for the validity conditions (k462 used 1e-14 on a grid)

# Inputs of H227 (k441_test_h227.py; Vorab_H227_Massen_Bilanz.md).
DEFAULTS = {
    "phi": "0.0395773407",          # measured, under J from the charged pole masses (H158d)
    "m_e_MeV": "0.51099895",        # pole mass (H214 scheme)
    "dm31_eV2": "0.002511",         # Delta m^2_31, normal ordering
    "sin2_theta12": "0.307",        # mixing data, only for m_beta and m_betabeta
    "sin2_theta13": "0.0220",
    "phi_sigma": "0.00000078",
    "dm31_sigma_eV2": "0.0000205",
}

# Register v4.10.0-r75.3 (v5.6.0, fixed 28 Nov 2026, source H227); values as printed.
REGISTER_V5_6_0 = {
    "H227-ordering": {"ordering": "normal"},
    "H227-sum-mnu": {"value": "59.30", "sigma": "0.24", "unit": "meV"},
    "H227-masses": {"m1": "0.379", "m1_sigma": "0.002", "m2": "8.808", "m2_sigma": "0.036",
                    "m3": "50.11", "m3_sigma": "0.20", "unit": "meV"},
    "H227-m-beta": {"value": "8.87", "sigma": "0.04", "unit": "meV"},
    "H227-m-betabeta": {"min": "1.29", "max": "4.00", "brannen_sign_reading": "3.49", "unit": "meV"},
}
REGISTER_SOURCE = "companion v4.10.0-r75.3 (register of v5.6.0), rows from H227 (r73.10); classes r75.4 with r76 update"

_DECIMAL = re.compile(r"-?(?:[0-9]{1,6}(?:\.[0-9]{1,16})?|\.[0-9]{1,16})(?:[eE][-+]?[0-9]{1,2})?")
_RATIONAL = re.compile(r"-?[0-9]{1,12}/[1-9][0-9]{0,11}")

TOP_KEYS = {"recipe", "phi", "scales", "mixing", "uncertainties"}
SCALE_KEYS = {"fit": {"mode", "m_e_MeV", "dm31_eV2"},
              "direct": {"mode", "mu_e_sqrtMeV", "mu_nu_sqrteV"}}
MIXING_KEYS = {"sin2_theta12", "sin2_theta13"}
SIGMA_KEYS = {"phi_sigma", "dm31_sigma_eV2"}


# ----------------------------------------------------------------------------- parsing
def _number(text, key, low, high, *, low_open=False):
    """Parse a bounded decimal or rational string into a float."""
    if not isinstance(text, str) or not (_DECIMAL.fullmatch(text) or _RATIONAL.fullmatch(text)):
        raise ValueError(f"{key} must be a decimal or rational string")
    value = Fraction(text)
    if value < Fraction(low) or value > Fraction(high) or (low_open and value == Fraction(low)):
        bracket = "(" if low_open else "["
        raise ValueError(f"{key} must lie in {bracket}{low}, {high}]")
    return float(value)


def _block(arguments, key, allowed):
    block = arguments.get(key, {})
    if not isinstance(block, dict):
        raise ValueError(f"{key} must be an object")
    extra = set(block) - allowed
    if extra:
        raise ValueError(f"Unknown keys in {key}: {', '.join(sorted(extra))}")
    return block


def parse(arguments):
    """Validate the MML arguments and return the numeric inputs."""
    if not isinstance(arguments, dict) or arguments.get("recipe") != RECIPE:
        raise ValueError(f"arguments.recipe must be {RECIPE}")
    extra = set(arguments) - TOP_KEYS
    if extra:
        raise ValueError(f"Unknown argument keys: {', '.join(sorted(extra))}")
    phi_text = arguments.get("phi", DEFAULTS["phi"])
    inputs = {"phi": _number(phi_text, "phi", "-1/2", "1/2"), "phi_text": phi_text}

    scales = arguments.get("scales", {"mode": "fit"})
    if not isinstance(scales, dict) or scales.get("mode") not in SCALE_KEYS:
        raise ValueError("scales.mode must be 'fit' or 'direct'")
    mode = scales["mode"]
    extra = set(scales) - SCALE_KEYS[mode]
    if extra:
        raise ValueError(f"Unknown keys in scales: {', '.join(sorted(extra))}")
    inputs["mode"] = mode
    if mode == "fit":
        inputs["m_e_MeV"] = _number(scales.get("m_e_MeV", DEFAULTS["m_e_MeV"]), "scales.m_e_MeV", "0", "10000", low_open=True)
        inputs["dm31_eV2"] = _number(scales.get("dm31_eV2", DEFAULTS["dm31_eV2"]), "scales.dm31_eV2", "0", "1", low_open=True)
        sigmas = _block(arguments, "uncertainties", SIGMA_KEYS)
        inputs["phi_sigma"] = _number(sigmas.get("phi_sigma", DEFAULTS["phi_sigma"]), "uncertainties.phi_sigma", "0", "1/100")
        inputs["dm31_sigma_eV2"] = _number(sigmas.get("dm31_sigma_eV2", DEFAULTS["dm31_sigma_eV2"]),
                                           "uncertainties.dm31_sigma_eV2", "0", "1/1000")
    else:
        if set(scales) != SCALE_KEYS["direct"]:
            raise ValueError("scales.mode 'direct' needs mu_e_sqrtMeV and mu_nu_sqrteV")
        if "uncertainties" in arguments:
            raise ValueError("uncertainties are propagated only with scales.mode 'fit'")
        inputs["mu_e"] = _number(scales["mu_e_sqrtMeV"], "scales.mu_e_sqrtMeV", "0", "1000", low_open=True)
        inputs["mu_nu"] = _number(scales["mu_nu_sqrteV"], "scales.mu_nu_sqrteV", "0", "10", low_open=True)
    mixing = _block(arguments, "mixing", MIXING_KEYS)
    for key in sorted(MIXING_KEYS):
        inputs[key] = _number(mixing.get(key, DEFAULTS[key]), f"mixing.{key}", "0", "1")
    return inputs


# ----------------------------------------------------------------------------- model
def roots(delta):
    """Brannen roots 1 + sqrt(2) cos(delta + 2 pi k / 3), k = 0, 1, 2."""
    return [1.0 + SQRT2 * math.cos(delta + TWO_PI_3 * k) for k in range(3)]


def fundamental(delta):
    """Spectral class representative in [0, pi/3] (delta -> -delta, delta -> delta + 2 pi/3; k462)."""
    delta = delta % TWO_PI_3
    return TWO_PI_3 - delta if delta > math.pi / 3 else delta


def b_squared(delta):
    """b^2 of the neutral form N-hat as in k370/k462: real iff b^2 >= 0 (H173)."""
    small, mid, large = sorted(roots(fundamental(delta)), key=abs)
    c = small - 1.0
    return ((mid - large) ** 2 - c ** 2) / 8.0


def koide(values):
    """K = sum r^2 / (sum r)^2 for a root triple."""
    return sum(v * v for v in values) / sum(values) ** 2


def _admissible_im(delta):
    return min(roots(delta)) >= -TOL


def _admissible_re(delta):
    return b_squared(delta) >= -TOL


def branches(phi):
    """Candidate branches (r73.5) and the admissible one per sector (r76.9)."""
    candidates = {
        "Im": (("pi/12-phi", math.pi / 12 - phi), ("pi/4+phi", math.pi / 4 + phi)),
        "Re": (("pi/6-phi", math.pi / 6 - phi), ("pi/6+phi", math.pi / 6 + phi)),
    }
    test = {"Im": _admissible_im, "Re": _admissible_re}
    nominal = {"Im": "pi/12-phi", "Re": "pi/6-phi"}
    out = {}
    for sector, pairs in candidates.items():
        admitted = []
        for name, delta in pairs:
            if test[sector](delta) and not any(abs(fundamental(delta) - fundamental(d)) < TOL for _, d in admitted):
                admitted.append((name, delta))
        unique = len(admitted) == 1
        chosen = admitted[0] if unique else next(p for p in pairs if p[0] == nominal[sector])
        out[sector] = {
            "candidates": [{"branch": name, "delta": delta, "admissible": test[sector](delta)} for name, delta in pairs],
            "admissible": [name for name, _ in admitted],
            "unique": unique,
            "branch": chosen[0],
            "delta": chosen[1],
        }
    return out


def spectrum(delta):
    """Roots sorted by r^2 ascending (H227 convention) and r^2."""
    ordered = sorted(roots(delta), key=lambda r: r * r)
    return ordered, [r * r for r in ordered]


def evaluate_model(inputs, phi=None, dm31=None):
    """Numbers of the H227 formula for the given inputs (floats; no formatting)."""
    phi = inputs["phi"] if phi is None else phi
    sel = branches(phi)
    r_e, q_e = spectrum(sel["Im"]["delta"])
    r_n, q_n = spectrum(sel["Re"]["delta"])
    out = {"branches": sel, "r_e": r_e, "r_n": r_n}
    if inputs["mode"] == "fit":
        out["M_e"] = inputs["m_e_MeV"] / q_e[0] if q_e[0] > 1e-10 else None
        dm = inputs["dm31_eV2"] if dm31 is None else dm31
        out["M_nu"] = math.sqrt(dm / (q_n[2] ** 2 - q_n[0] ** 2))
    else:
        out["M_e"] = inputs["mu_e"] ** 2
        out["M_nu"] = inputs["mu_nu"] ** 2
    out["m_charged"] = None if out["M_e"] is None else [out["M_e"] * q for q in q_e]  # MeV
    m = [out["M_nu"] * q for q in q_n]                                                 # eV
    out["m_nu"] = m
    out["dm21"] = m[1] ** 2 - m[0] ** 2
    out["dm31"] = m[2] ** 2 - m[0] ** 2
    out["R"] = (q_n[1] ** 2 - q_n[0] ** 2) / (q_n[2] ** 2 - q_n[0] ** 2)
    out["ordering"] = "normal" if m[1] ** 2 - m[0] ** 2 < m[2] ** 2 - m[1] ** 2 else "inverted"
    s12, s13 = inputs["sin2_theta12"], inputs["sin2_theta13"]
    u2 = [(1 - s12) * (1 - s13), s12 * (1 - s13), s13]
    t = [u * mi for u, mi in zip(u2, m)]
    out["m_beta"] = math.sqrt(sum(u * mi * mi for u, mi in zip(u2, m)))
    out["mbb_max"] = sum(t)
    out["mbb_min"] = max(0.0, 2 * max(t) - sum(t))
    out["mbb_sign"] = abs(sum(math.copysign(1.0, r) * ti for r, ti in zip(r_n, t)))
    out["sum_mnu"] = sum(m)
    return out


def _sigma(inputs, extract):
    """Linear propagation of the errors of phi and Delta m^2_31 (central differences)."""
    phi, dm = inputs["phi"], inputs["dm31_eV2"]
    hp, hd = 1e-6, dm * 1e-5
    dphi = (extract(evaluate_model(inputs, phi=phi + hp)) - extract(evaluate_model(inputs, phi=phi - hp))) / (2 * hp)
    ddm = (extract(evaluate_model(inputs, dm31=dm + hd)) - extract(evaluate_model(inputs, dm31=dm - hd))) / (2 * hd)
    return math.hypot(dphi * inputs["phi_sigma"], ddm * inputs["dm31_sigma_eV2"])


def _fmt(value, digits):
    return None if value is None else f"{value:.{digits}f}"


def _rounded_like(value, template):
    digits = len(template.split(".")[1]) if "." in template else 0
    return f"{value:.{digits}f}"


def register_check(inputs):
    """Compare this evaluation with the printed register values (rounding of r75.3)."""
    raw = evaluate_model(inputs)
    sig = (lambda f: _sigma(inputs, f)) if inputs["mode"] == "fit" else (lambda f: None)
    m = raw["m_nu"]
    pairs = {
        "H227-ordering": {"ordering": raw["ordering"]},
        "H227-sum-mnu": {"value": raw["sum_mnu"] * 1e3, "sigma": sig(lambda o: o["sum_mnu"] * 1e3)},
        "H227-masses": {"m1": m[0] * 1e3, "m1_sigma": sig(lambda o: o["m_nu"][0] * 1e3),
                        "m2": m[1] * 1e3, "m2_sigma": sig(lambda o: o["m_nu"][1] * 1e3),
                        "m3": m[2] * 1e3, "m3_sigma": sig(lambda o: o["m_nu"][2] * 1e3)},
        "H227-m-beta": {"value": raw["m_beta"] * 1e3, "sigma": sig(lambda o: o["m_beta"] * 1e3)},
        "H227-m-betabeta": {"min": raw["mbb_min"] * 1e3, "max": raw["mbb_max"] * 1e3,
                            "brannen_sign_reading": raw["mbb_sign"] * 1e3},
    }
    rows = {}
    for rid, printed in REGISTER_V5_6_0.items():
        recipe, ok = {}, True
        for field, expected in printed.items():
            if field == "unit":
                continue
            value = pairs[rid][field]
            text = value if isinstance(value, str) or value is None else _rounded_like(value, expected)
            recipe[field] = text
            ok &= text == expected
        rows[rid] = {"register": {k: v for k, v in printed.items()}, "recipe_rounded": recipe, "match": ok}
    return rows


def _frozen_entry_hashes():
    """SHA-256 of the frozen register entries (qam.recipes.prediction_register, v5.6.0)."""
    from qam.recipes import prediction_register

    register = prediction_register.load_register("v5.6.0")
    prediction_register.check_frozen(register)
    hashes = prediction_register.entry_hashes(register)
    return {rid: hashes[rid] for rid in REGISTER_V5_6_0}


def default_inputs():
    return parse({"recipe": RECIPE})


# ----------------------------------------------------------------------------- classification
INPUT_CLASSES = {
    "phi": ("measured", "common rotation angle; the one measured number of the lepton picture (r75.2, r74.D); "
                        "its sign phi > 0 follows from the validity conditions (r76.9); value not derived (OP3 open)"),
    "m_e_MeV": ("measured", "electron pole mass (H214 scheme); fixes mu_e (H227)"),
    "dm31_eV2": ("measured", "Delta m^2_31; fixes mu_nu (H227)"),
    "mu_e_sqrtMeV": ("set", "scale given directly by the request; r75.4 lists the fitted scales under 'set'"),
    "mu_nu_sqrteV": ("set", "scale given directly by the request; r75.4 lists the fitted scales under 'set'"),
    "sin2_theta12": ("measured", "mixing data, used only for m_beta and m_betabeta (r75.4)"),
    "sin2_theta13": ("measured", "mixing data, used only for m_beta and m_betabeta (r75.4)"),
    "phi_sigma": ("measured", "error of phi (r73 setting: sigma about 7.8e-7)"),
    "dm31_sigma_eV2": ("measured", "error of Delta m^2_31"),
}

POST_HOC = [
    "Both trees lie at the edge of their admissible range (Im: pi/12, lightest charged lepton massless at the tree; "
    "Re: pi/6, b = 0, tribimaximal); found after the fact (r76.9).",
    "DESI DR2 tendency towards very small sum m_nu noted post hoc (H227, r75.4).",
]


def set_premises(mode):
    premises = [
        "K = 2/3 (a = sqrt 2) from postulate J, equal standing of the frames (r63.7, r75.2)",
        "Brannen form in both lepton sectors with the H99 sector assignment: Im sector charged leptons, "
        "Re sector neutrinos with negative lightest root (r73, r75.2)",
        "q -> 0^-: the coefficient of the branch-choice term carries no value, the offset is carried by phi (H236, r74.10)",
        "Re-sector validity condition N-hat real is a setting (H173); with sqrt(m) >= 0 in the Im sector it fixes "
        "the branch, which is therefore derived as a consequence, not set (r76.9, author decision 28 Nov 2026, 22:37)",
        "Circulant sector, tree level, pole-mass scheme, no running (H214, r75.2)",
        "Brannen sign reading of m_betabeta (negative lightest root read as a relative sign): a reading, not derived (H227)",
    ]
    if mode == "fit":
        premises.append("Scales fitted: mu_e from the electron pole mass, mu_nu from Delta m^2_31 (H227, r75.2)")
    else:
        premises.append("Scales mu_e, mu_nu given directly by the request (set)")
    return premises


# ----------------------------------------------------------------------------- recipe
def evaluate(arguments):
    inputs = parse(arguments)
    raw = evaluate_model(inputs)
    sel = raw["branches"]
    obligations = []

    for sector, condition in (("Im", "all charged-lepton roots sqrt(m) >= 0"), ("Re", "N-hat real (b^2 >= 0, H173)")):
        info = sel[sector]
        if not info["unique"]:
            found = ", ".join(info["admissible"]) or "none"
            obligations.append(
                f"Validity condition of the {sector} sector ({condition}, r76.9) does not single out one branch "
                f"at phi = {inputs['phi_text']} (admissible: {found}); the numbers use the nominal H227 branch "
                f"{info['branch']} and are not admissible readouts")
    lightest = min(raw["r_n"], key=abs)
    h99 = lightest < -TOL
    if not h99:
        obligations.append("H99 sector assignment not met: the lightest neutrino root is not negative")
    if raw["ordering"] != "normal":
        obligations.append("Spectrum is not of normal ordering; the mixing assignment for m_beta and m_betabeta assumes it")
    if raw["m_charged"] is None:
        obligations.append("mu_e cannot be fitted from m_e: the lightest charged root vanishes at this phi")

    if inputs["mode"] == "fit":
        sig = lambda f: _sigma(inputs, f)  # noqa: E731
    else:
        sig = lambda f: None  # noqa: E731

    def quantity(value, digits, unit, cls, basis, sigma=None, register_id=None):
        entry = {"value": _fmt(value, digits), "unit": unit, "class": cls, "basis": basis}
        if sigma is not None or inputs["mode"] == "fit" and register_id in ("H227-sum-mnu", "H227-masses", "H227-m-beta"):
            entry["sigma"] = _fmt(sigma, digits)
        if register_id:
            entry["register_id"] = register_id
        return entry

    m_c = raw["m_charged"] or [None, None, None]
    m_n = raw["m_nu"]
    nb = "not blind (masses at pi/6 - phi in H168; R in H213)"
    charged = {
        "e": quantity(m_c[0], 6, "MeV", "measured", "electron pole mass reproduced by the fit of mu_e (H227)"
                      if inputs["mode"] == "fit" else "from mu_e^2 r_1^2 (direct scales)"),
        "mu": quantity(m_c[1], 6, "MeV", "derived", "Brannen form at pi/12 - phi; not blind: phi itself comes from the charged masses (H158d)"),
        "tau": quantity(m_c[2], 6, "MeV", "derived", "Koide prediction from m_e, m_mu at K = 2/3; not blind (+0.43 sigma, r73.10)"),
    }
    neutrino_sigma = [sig(lambda o, i=i: o["m_nu"][i] * 1e3) for i in range(3)]
    neutrinos = {
        f"nu{i + 1}": quantity(m_n[i] * 1e3, 6, "meV", "derived", f"Brannen form at pi/6 - phi, scale mu_nu fitted; {nb}",
                               neutrino_sigma[i], "H227-masses")
        for i in range(3)
    }
    k_e_signed, k_n_signed = koide(raw["r_e"]), koide(raw["r_n"])
    k_e_abs, k_n_abs = koide([abs(r) for r in raw["r_e"]]), koide([abs(r) for r in raw["r_n"]])

    result = {
        "recipe": RECIPE,
        "model": "sqrt(m_k) = mu_s (1 + sqrt(2) cos(delta_s + 2 pi k/3)); Im (charged) and Re (neutral) lepton sectors",
        "inputs": {
            key: {"value": _fmt(inputs[key], 12) if key == "phi" else _fmt(inputs[key], 10),
                  "class": INPUT_CLASSES[key][0], "basis": INPUT_CLASSES[key][1]}
            for key in ("phi", "m_e_MeV", "dm31_eV2", "mu_e_sqrtMeV", "mu_nu_sqrteV",
                        "sin2_theta12", "sin2_theta13", "phi_sigma", "dm31_sigma_eV2")
            if key in inputs
        },
        "scale_mode": inputs["mode"],
        "validity": {
            "rule": "Im sector: all roots >= 0 (sqrt(m) >= 0); Re sector: N-hat real, b^2 >= 0 (H173); "
                    f"boundary tolerance {TOL:g} (r76.9, k462)",
            "Im": {"candidates": [{"branch": c["branch"], "delta": _fmt(c["delta"], 10), "admissible": c["admissible"],
                                   "min_root": _fmt(min(roots(c["delta"])), 10)} for c in sel["Im"]["candidates"]],
                   "admissible": sel["Im"]["admissible"], "unique": sel["Im"]["unique"]},
            "Re": {"candidates": [{"branch": c["branch"], "delta": _fmt(c["delta"], 10), "admissible": c["admissible"],
                                   "b_squared": _fmt(b_squared(c["delta"]), 10)} for c in sel["Re"]["candidates"]],
                   "admissible": sel["Re"]["admissible"], "unique": sel["Re"]["unique"]},
            "h99_lightest_neutrino_root_negative": h99,
            "admissible": not obligations,
        },
        "branch": {
            "Im": {"branch": sel["Im"]["branch"], "delta": _fmt(sel["Im"]["delta"], 10)},
            "Re": {"branch": sel["Re"]["branch"], "delta": _fmt(sel["Re"]["delta"], 10)},
            "class": "derived",
            "basis": "consequence of the validity conditions sqrt(m) >= 0 (Im) and N-hat real (Re) (r76.9); "
                     "class in the published register v5.6.0 (r75.4): set (author); no number moves (r76 register update)",
        },
        "roots": {"Im": [_fmt(r, 10) for r in raw["r_e"]], "Re": [_fmt(r, 10) for r in raw["r_n"]],
                  "order": "ascending in r^2 (mass)"},
        "scales": {
            "M_e": quantity(raw["M_e"], 6, "MeV", "set", "M_e = mu_e^2; fitted or given (r75.4: 'scale fitted' under set)"),
            "M_nu": quantity(raw["M_nu"] * 1e3, 6, "meV", "set", "M_nu = mu_nu^2; fitted or given (r75.4)"),
            "ratio_M_nu_over_M_e": {"value": None if raw["M_e"] is None else f"{raw['M_nu'] / (raw['M_e'] * 1e6):.6e}",
                                    "class": "set", "basis": "not a frame number (r73.10 exploration)"},
        },
        "charged_masses": charged,
        "neutrino_masses": neutrinos,
        "sum_mnu": quantity(raw["sum_mnu"] * 1e3, 6, "meV", "derived", f"sum of the neutrino masses; {nb}",
                            sig(lambda o: o["sum_mnu"] * 1e3), "H227-sum-mnu"),
        "ordering": {"value": raw["ordering"], "class": "derived",
                     "basis": "from the spectrum at pi/6 - phi (inverted branch -16 sigma from x, H213)",
                     "register_id": "H227-ordering"},
        "m_beta": quantity(raw["m_beta"] * 1e3, 6, "meV", "derived", "(sum |U_ei|^2 m_i^2)^(1/2); new in H227",
                           sig(lambda o: o["m_beta"] * 1e3), "H227-m-beta"),
        "m_betabeta": {
            "interval": [_fmt(raw["mbb_min"] * 1e3, 6), _fmt(raw["mbb_max"] * 1e3, 6)],
            "unit": "meV", "class": "derived",
            "basis": "range over free Majorana phases; Dirac phase in U_e3 not included (H227 limits); new in H227",
            "brannen_sign_reading": {"value": _fmt(raw["mbb_sign"] * 1e3, 6), "unit": "meV", "class": "set",
                                     "basis": "sign pattern of the Brannen roots read as relative Majorana signs (reading, H227)"},
            "register_id": "H227-m-betabeta",
        },
        "oscillation": {
            "R": {"value": _fmt(raw["R"], 6), "class": "derived",
                  "basis": "R = Delta m^2_21 / Delta m^2_31 from phi alone; not blind (+1.80 sigma, H213, r75.3 row A)"},
            "dm21": quantity(raw["dm21"] * 1e5, 6, "1e-5 eV^2", "derived", "Delta m^2_21 at the fitted scale"),
            "dm31": quantity(raw["dm31"] * 1e3, 6, "1e-3 eV^2",
                             "measured" if inputs["mode"] == "fit" else "derived",
                             "reproduces the input in fit mode"),
        },
        "koide": {
            "Im": {"K_signed_roots": _fmt(k_e_signed, 12), "K_principal_roots": _fmt(k_e_abs, 12),
                   "class": "set", "basis": "K = 2/3 by postulate J (a = sqrt 2); equal on both readings since all roots >= 0"},
            "Re": {"K_signed_roots": _fmt(k_n_signed, 12), "K_principal_roots": _fmt(k_n_abs, 12),
                   "class": "set", "basis": "K = 2/3 on the signed Brannen roots (postulate J, H99); the principal-root value "
                                            "(|r|, domain of qam.store.koide_review) is a derived diagnostic"},
        },
        "classification_vocabulary": {
            "derived": "derived inside the model from the stated settings (r75.4)",
            "set": "postulate, setting, reading or fitted choice (r75.4)",
            "measured": "measured input (r75.4)",
            "post_hoc": "found after the data were known (r75.4)",
        },
        "post_hoc": POST_HOC,
        "register_entry": list(REGISTER_V5_6_0),
        "register_entry_hashes": _frozen_entry_hashes(),
        "register_source": REGISTER_SOURCE,
        "open": ["value of phi not derived (r74.D; OP3 open)", "scale ratio M_nu/M_e free (r73.10)",
                 "tree level, no running; Majorana phases free"],
    }
    default = register_check(default_inputs())
    reproduces = all(row["match"] for row in default.values())
    result["reproduces_register_v5_6_0"] = reproduces
    result["register_check_at_defaults"] = default
    is_default = inputs == default_inputs()
    result["inputs_are_register_defaults"] = is_default
    if not reproduces:
        obligations.append("Recipe does not reproduce the register values of v5.6.0 (r75.3) at the default inputs")
    return outcome(result, obligations, set_premises(inputs["mode"]))


RECIPES = {RECIPE: evaluate}
