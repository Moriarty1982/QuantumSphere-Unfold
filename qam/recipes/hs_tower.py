"""Exact MMA recipes for the HS tower (Cayley-Dickson levels) and its stop at the octonions.

Sources (round v4.10.0-r76.1/r76.2 of the Companion):

* k452 (exploration, not blind): a first-order field equation ``D f = 0`` with
  ``D = d_0 + sum_i e_i d_i`` is a root of the wave equation (``Dbar D f = Laplace f``
  for every field ``f``) exactly if the left multiplications of the imaginary
  units form a Clifford representation, ``L_i L_j + L_j L_i = -2 delta_ij``.
  This holds up to HS(3) = O and fails at HS(4) = S.  Equivalently, the wall
  ``S^(N-1)`` carries a full frame only for ``N = 1, 2, 4, 8`` (Radon-Hurwitz,
  Adams); ``S^15`` carries 8 of 15 fields.
* H237 (k453): map of the sedenions (basis subalgebras 15/35/15 of dimension
  2/4/8, of the 15 eight-dimensional ones 8 octonion and 7 quasi-octonion
  algebras, kernel of all 15 directions ``span{1, e_8}``) and the three
  G2-stable octonion copies of H138, wave-capable on all of S.

Convention (k253, k452 with g = -1 at every wall, k453):
``(a, b)(c, d) = (a c - conj(d) b, d a + b conj(c))``.

Everything is computed exactly: integer arithmetic for the tower and the map,
and exact arithmetic in Q(sqrt 3) for the copies V2, V3.  The Radon-Hurwitz
count is a cited theorem; only its formula is evaluated here.

Recipes:

* ``hs.tower-break``: Clifford condition of the left multiplications at level
  ``n`` (0..5, dimension up to 32).
* ``hs.radon-hurwitz``: ``rho(N)`` and the number ``rho(N) - 1`` of independent
  vector fields on ``S^(N-1)`` for ``1 <= N <= 64`` (cited theorem).
* ``hs.sedenion-map``: the H237 map of S.

Passing a recipe never closes OP1-OP5, C5 or C6/T2.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations

from qam.recipes import outcome

MAX_LEVEL = 5
MAX_SPHERE_DIMENSION = 64
CONVENTION = "(a, b)(c, d) = (a c - conj(d) b, d a + b conj(c)); g = -1 at every wall"
ALGEBRA_NAMES = ("R", "C", "H", "O", "S (sedenions)", "T (32-dimensional, trigintaduonions)")

FIELD_VALUE_IN_LEVEL = (
    "The field value lives in the level itself (field rule from k253) and the derivative directions are its "
    "units; with general Clifford algebras instead of the level there are Dirac operators in every dimension "
    "and nothing stops (Bott period eight, k407; k452, r76.1a)."
)
DIRAC_PRINCIPLE = (
    "Dirac principle: every level should have a first-order field equation whose square is the wave equation "
    "(local, causal propagation) (k452, r76.1a)."
)
TWIST_EVERY_WALL = (
    "Twist g = -1 at every wall (the division tower; the open assumption of k449, one question instead of one "
    "per level) (k452, r76.1a)."
)
H138_COPIES = (
    "The three octonion copies O_v, v = (1, 0), (-1/2, +sqrt3/2), (-1/2, -sqrt3/2), are taken from H138 "
    "(G2 stability not rechecked here); stability means Dbar D = Laplace for D = d_0 + sum_a u_a d_a with "
    "directions u_a from a subspace U (H237)."
)
RADON_HURWITZ_THEOREM = (
    "Cited theorem, not re-proved: S^(N-1) carries exactly rho(N) - 1 pointwise linearly independent vector "
    "fields, rho(2^(4a+b) * odd) = 8a + 2^b (Radon-Hurwitz construction; maximality by Adams 1962); a full "
    "frame (parallelizable sphere) exists only for N = 1, 2, 4, 8 (Adams 1960, Hopf invariant one), as "
    "cited in k452."
)


# ---------------------------------------------------------------------------
# Exact Cayley-Dickson arithmetic
# ---------------------------------------------------------------------------

def _conj(x):
    return [x[0]] + [-v for v in x[1:]]


def cd_mul(x, y):
    """Exact Cayley-Dickson product of two coefficient lists of length 2^n."""
    n = len(x)
    if n == 1:
        return [x[0] * y[0]]
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    first = [p - q for p, q in zip(cd_mul(a, c), cd_mul(_conj(d), b))]
    second = [p + q for p, q in zip(cd_mul(d, a), cd_mul(b, _conj(c)))]
    return first + second


@lru_cache(maxsize=None)
def basis_table(level):
    """Return (index, sign) tables with e_i e_j = sign[i][j] * e_index[i][j].

    Every product of basis elements is computed with ``cd_mul``; a product that
    is not a signed basis element raises ``RuntimeError`` (it never does for a
    Cayley-Dickson algebra, but the recipe does not assume it).
    """
    size = 2 ** level
    unit = [[int(i == k) for k in range(size)] for i in range(size)]
    index = []
    sign = []
    for i in range(size):
        row_index, row_sign = [], []
        for j in range(size):
            product = cd_mul(unit[i], unit[j])
            support = [k for k, value in enumerate(product) if value]
            if len(support) != 1 or abs(product[support[0]]) != 1:
                raise RuntimeError(f"e_{i} e_{j} is not a signed basis element")
            row_index.append(support[0])
            row_sign.append(product[support[0]])
        index.append(tuple(row_index))
        sign.append(tuple(row_sign))
    return tuple(index), tuple(sign)


def _left_square_coefficient(level, i, k):
    """Coefficient c with (L_i L_i + 1) e_k = c e_k."""
    index, sign = basis_table(level)
    return sign[i][k] * sign[i][index[i][k]] + 1


def anticommutator_column(level, i, j, k):
    """(L_i L_j + L_j L_i + 2 delta_ij) e_k as a sparse dict {basis index: integer}."""
    index, sign = basis_table(level)
    column = {}
    for p, q in ((i, j), (j, i)):
        inner = index[q][k]
        target = index[p][inner]
        column[target] = column.get(target, 0) + sign[q][k] * sign[p][inner]
    if i == j:
        column[k] = column.get(k, 0) + 2
    return {key: value for key, value in column.items() if value}


def clifford_check(level, directions):
    """Exact check of L_i L_j + L_j L_i = -2 delta_ij on the whole algebra.

    ``directions`` are basis indices of imaginary units.  Returns the number of
    checked and violated unordered pairs (diagonal included), the first
    violated pair, the largest absolute entry of the deviation matrices and the
    basis indices spanning the common kernel W of all deviation operators.

    Each deviation operator maps e_k to a multiple of a single basis vector,
    injectively in k; then its kernel is spanned by the e_k with zero image
    and W is the intersection of these coordinate sets.  This structure is
    checked here (``RuntimeError`` otherwise), not assumed.
    """
    size = 2 ** level
    pairs = violated = 0
    first = None
    largest = 0
    kernel = set(range(size))
    for a, i in enumerate(directions):
        for j in directions[a:]:
            pairs += 1
            bad = False
            targets = set()
            for k in range(size):
                column = anticommutator_column(level, i, j, k)
                if len(column) > 1 or targets & column.keys():
                    raise RuntimeError("Deviation operator is not a scaled partial permutation")
                targets |= column.keys()
                if column:
                    bad = True
                    kernel.discard(k)
                    largest = max(largest, max(abs(value) for value in column.values()))
            if bad:
                violated += 1
                if first is None:
                    first = [i, j]
    return {
        "pairs_checked": pairs,
        "violated_pairs": violated,
        "first_violated_pair": first,
        "max_deviation": largest,
        "kernel_basis": sorted(kernel),
    }


# ---------------------------------------------------------------------------
# Argument checks
# ---------------------------------------------------------------------------

def _keys(arguments, required, optional=frozenset()):
    if not isinstance(arguments, dict):
        raise ValueError("Recipe arguments must be an object")
    keys = set(arguments)
    if not required <= keys or not keys <= required | optional:
        expected = sorted(required) + [f"[{key}]" for key in sorted(optional)]
        raise ValueError(f"Recipe {arguments.get('recipe')} expects exactly the keys {', '.join(expected)}")


def _integer(value, name, low, high):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{name} must be an integer with {low} <= {name} <= {high}")
    return value


def _boolean(value, name):
    if type(value) is not bool:
        raise ValueError(f"{name} must be true or false")
    return value


# ---------------------------------------------------------------------------
# Recipe 1: Clifford condition per level
# ---------------------------------------------------------------------------

def _level_check(level):
    directions = list(range(1, 2 ** level))
    check = clifford_check(level, directions)
    squares = all(_left_square_coefficient(level, i, k) == 0 for i in directions for k in range(2 ** level))
    return check, squares


def tower_break(arguments):
    """Clifford condition L_i L_j + L_j L_i = -2 delta_ij at HS(n) (k452, r76.1(b))."""
    _keys(arguments, {"recipe", "level"}, {"require_wave_root"})
    level = _integer(arguments["level"], "level", 0, MAX_LEVEL)
    require = _boolean(arguments.get("require_wave_root", False), "require_wave_root")
    size = 2 ** level
    check, squares = _level_check(level)
    holds = check["violated_pairs"] == 0
    profile = []
    for other in range(MAX_LEVEL + 1):
        other_check = check if other == level else _level_check(other)[0]
        profile.append({"level": other, "dimension": 2 ** other, "holds": other_check["violated_pairs"] == 0})
    first_failing = next((entry["level"] for entry in profile if not entry["holds"]), None)
    result = {
        "level": level,
        "algebra": ALGEBRA_NAMES[level],
        "dimension": size,
        "convention": CONVENTION,
        "basis_products_are_signed_basis_elements": True,
        "imaginary_units": size - 1,
        "condition": "L_i L_j + L_j L_i = -2 delta_ij * 1 on the whole algebra, all unordered pairs i <= j",
        "pairs_checked": check["pairs_checked"],
        "clifford_condition_holds": holds,
        "violated_pairs": check["violated_pairs"],
        "first_violated_pair": check["first_violated_pair"],
        "max_deviation": check["max_deviation"],
        "all_left_squares_minus_one": squares,
        "wave_root_on_whole_algebra": holds,
        "reading": (
            "Dbar D f = Laplace f for every field f exactly if the condition holds (k452); "
            + ("the first-order field equation of this level is a root of the wave equation"
               if holds else "no first-order field equation of this level squares to the wave equation")
        ),
        "tower_profile": profile,
        "first_failing_level": first_failing,
        "status": {
            "mathematics": "derived (exact integer computation)",
            "physical_reading": "set",
            "source": "k452 exploration, not blind; Companion v4.10.0-r76.1",
        },
    }
    if level == 0:
        result["note"] = "HS(0) has no imaginary unit; the condition holds vacuously."
    if level == 5:
        result["note"] = "HS(5) is beyond the levels computed in k452; it contains S as a subalgebra."
    obligations = []
    if require and not holds:
        obligations.append(
            f"Physical reading 'first-order field equation as root of the wave equation' requested at HS({level}) "
            f"above O: the Clifford condition fails on the whole algebra ({check['violated_pairs']} of "
            f"{check['pairs_checked']} pairs violated). A wave-capable reading needs fewer directions (at most "
            f"rho({size}) - 1 = {radon_hurwitz_rho(size) - 1}, H237) or a field value outside the level (general "
            "Clifford algebras); neither is supplied by this request."
        )
    return outcome(result, obligations, [FIELD_VALUE_IN_LEVEL, DIRAC_PRINCIPLE, TWIST_EVERY_WALL])


# ---------------------------------------------------------------------------
# Recipe 2: Radon-Hurwitz number (cited theorem, exact formula)
# ---------------------------------------------------------------------------

def radon_hurwitz_rho(size):
    """rho(N) for N = 2^(4a+b) * odd, 0 <= b <= 3: rho = 8a + 2^b."""
    power = 0
    while size % 2 == 0:
        size //= 2
        power += 1
    a, b = divmod(power, 4)
    return 8 * a + 2 ** b


def radon_hurwitz(arguments):
    """Independent vector fields on S^(N-1): rho(N) - 1 (cited theorem)."""
    _keys(arguments, {"recipe", "dimension"})
    size = _integer(arguments["dimension"], "dimension", 1, MAX_SPHERE_DIMENSION)
    odd, power = size, 0
    while odd % 2 == 0:
        odd //= 2
        power += 1
    a, b = divmod(power, 4)
    rho = 8 * a + 2 ** b
    fields = rho - 1
    full = [m for m in range(1, MAX_SPHERE_DIMENSION + 1) if radon_hurwitz_rho(m) - 1 == m - 1]
    result = {
        "dimension": size,
        "sphere": f"S^{size - 1}",
        "decomposition": {"odd_part": odd, "two_power": power, "a": a, "b": b},
        "rho": rho,
        "independent_vector_fields": fields,
        "fields_needed_for_full_frame": size - 1,
        "full_frame": fields == size - 1,
        "missing_fields": size - 1 - fields,
        "full_frame_dimensions_up_to_64": full,
        "status": "cited theorem (Radon-Hurwitz, Adams); formula evaluated exactly, theorem not re-proved",
        "reading": "the wall between inside and outside is a sphere S^(N-1) in field space (k452, set reading)",
    }
    return outcome(result, (), [RADON_HURWITZ_THEOREM])


# ---------------------------------------------------------------------------
# Recipe 3: H237 map of the sedenions
# ---------------------------------------------------------------------------

SEDENION_LEVEL = 4


def _basis_subalgebras():
    """All subsets S of the basis with e_0 in S whose span is closed under the product."""
    index, _ = basis_table(SEDENION_LEVEL)
    found = []
    for mask in range(1 << 15):
        members = [0] + [k + 1 for k in range(15) if mask >> k & 1]
        member_set = set(members)
        if all(index[i][j] in member_set for i in members for j in members):
            found.append(tuple(members))
    return found


def _associator(i, j, k):
    """(e_i e_j) e_k - e_i (e_j e_k) as a sparse dict."""
    index, sign = basis_table(SEDENION_LEVEL)
    out = {}
    left = index[index[i][j]][k]
    out[left] = out.get(left, 0) + sign[i][j] * sign[index[i][j]][k]
    right = index[i][index[j][k]]
    out[right] = out.get(right, 0) - sign[j][k] * sign[i][index[j][k]]
    return out


def _is_alternative(members):
    """Exact polarised check: A(x,y,z) + A(y,x,z) = 0 and A(x,y,z) + A(x,z,y) = 0 on the basis."""
    for i in members:
        for j in members:
            for k in members:
                for first, second in ((_associator(i, j, k), _associator(j, i, k)),
                                      (_associator(i, j, k), _associator(i, k, j))):
                    total = dict(first)
                    for key, value in second.items():
                        total[key] = total.get(key, 0) + value
                    if any(total.values()):
                        return False
    return True


def _is_norm_multiplicative(members):
    """Exact polynomial identity |xy|^2 = |x|^2 |y|^2 on the span of ``members``.

    Collects the coefficients of |xy|^2 - |x|^2 |y|^2 as a polynomial in the
    coordinates of x and y.
    """
    index, sign = basis_table(SEDENION_LEVEL)
    coefficients = {}
    by_output = {}
    for i in members:
        for j in members:
            by_output.setdefault(index[i][j], []).append((i, j, sign[i][j]))
    for terms in by_output.values():
        for i, j, s in terms:
            for k, l, t in terms:
                key = (min(i, k), max(i, k), min(j, l), max(j, l))
                coefficients[key] = coefficients.get(key, 0) + s * t
    for i in members:
        for j in members:
            key = (i, i, j, j)
            coefficients[key] = coefficients.get(key, 0) - 1
    return not any(coefficients.values())


def _zero_divisor_pair(members):
    """First pair (x, y) of elements e_i +- e_j (i < j in ``members``) with x y = 0, or None."""
    candidates = [(i, j, s) for i, j in combinations(members, 2) for s in (1, -1)]
    size = 2 ** SEDENION_LEVEL
    for i, j, s in candidates:
        x = [0] * size
        x[i], x[j] = 1, s
        for k, l, t in candidates:
            y = [0] * size
            y[k], y[l] = 1, t
            if not any(cd_mul(x, y)):
                return [_label(i, j, s), _label(k, l, t)]
    return None


def _label(i, j, s):
    return f"e{i}{'+' if s > 0 else '-'}e{j}"


# --- exact arithmetic in Q(sqrt 3): (p, q) means p + q*sqrt(3) -------------

def _qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def _qmul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


ZERO = (Fraction(0), Fraction(0))


def _vec_mul(x, y):
    """Product of two sparse sedenions with Q(sqrt 3) coefficients."""
    index, sign = basis_table(SEDENION_LEVEL)
    out = {}
    for i, a in x.items():
        for j, b in y.items():
            term = _qmul(a, b)
            if sign[i][j] < 0:
                term = (-term[0], -term[1])
            target = index[i][j]
            out[target] = _qadd(out.get(target, ZERO), term)
    return {key: value for key, value in out.items() if value != ZERO}


def _wave_check_exact(directions):
    """Clifford deviation and common kernel for sparse directions over Q(sqrt 3).

    Returns (all deviations zero, kernel basis indices if every deviation
    vanishes, otherwise None).
    """
    size = 2 ** SEDENION_LEVEL
    for a, u in enumerate(directions):
        for b in range(a, len(directions)):
            v = directions[b]
            for k in range(size):
                e_k = {k: (Fraction(1), Fraction(0))}
                total = {}
                for p, q in ((u, v), (v, u)):
                    for key, value in _vec_mul(p, _vec_mul(q, e_k)).items():
                        total[key] = _qadd(total.get(key, ZERO), value)
                if a == b:
                    total[k] = _qadd(total.get(k, ZERO), (Fraction(2), Fraction(0)))
                if any(value != ZERO for value in total.values()):
                    return False
    return True


def _copy_directions(v0, v1):
    half = Fraction(1, 2)
    values = {
        (1, 0): ((Fraction(1), Fraction(0)), ZERO),
        (-1, 1): ((-half, Fraction(0)), (Fraction(0), half)),
        (-1, -1): ((-half, Fraction(0)), (Fraction(0), -half)),
    }
    c, s = values[(v0, v1)]
    out = []
    for i in range(1, 8):
        u = {}
        if c != ZERO:
            u[i] = c
        if s != ZERO:
            u[8 + i] = s
        out.append(u)
    return out


def _circle_identity():
    """K(theta) = cos^2 P + cos sin Q + sin^2 R for U_theta = {cos e_i + sin e_(8+i)}.

    K vanishes for every theta iff P, Q and R vanish; checked with integer
    tables (k453c, after the fact).
    """
    index, sign = basis_table(SEDENION_LEVEL)

    def anti(p_dir, q_dir, k, diagonal):
        column = {}
        for p, q in ((p_dir, q_dir), (q_dir, p_dir)):
            inner = index[q][k]
            target = index[p][inner]
            column[target] = column.get(target, 0) + sign[q][k] * sign[p][inner]
        if diagonal:
            column[k] = column.get(k, 0) + 2
        return column

    for a in range(1, 8):
        for b in range(a, 8):
            for k in range(16):
                p_part = anti(a, b, k, a == b)
                r_part = anti(8 + a, 8 + b, k, a == b)
                q_part = {}
                for col in (anti(a, 8 + b, k, False), anti(8 + a, b, k, False)):
                    for key, value in col.items():
                        q_part[key] = q_part.get(key, 0) + value
                if any(p_part.values()) or any(r_part.values()) or any(q_part.values()):
                    return False
    return True


def _clifford_cliques():
    """All maximal sets of imaginary basis units that pairwise anticommute as operators with L^2 = -1."""
    level = SEDENION_LEVEL
    units = range(1, 16)
    adjacent = {
        i: {j for j in units if j != i and not any(anticommutator_column(level, i, j, k) for k in range(16))}
        for i in units
    }
    cliques = []

    def extend(chosen, pool, excluded):
        if not pool and not excluded:
            cliques.append(sorted(chosen))
            return
        for vertex in sorted(pool):
            extend(chosen | {vertex}, pool & adjacent[vertex], excluded & adjacent[vertex])
            pool = pool - {vertex}
            excluded = excluded | {vertex}

    extend(set(), set(units), set())
    return cliques


def sedenion_map(arguments):
    """H237 map of the sedenions (k453, Companion v4.10.0-r76.2)."""
    _keys(arguments, {"recipe"}, {"include_copies"})
    include_copies = _boolean(arguments.get("include_copies", True), "include_copies")
    level = SEDENION_LEVEL
    subalgebras = _basis_subalgebras()
    counts = {}
    for members in subalgebras:
        counts[str(len(members))] = counts.get(str(len(members)), 0) + 1
    small = {}
    for dim in (2, 4):
        group = [m for m in subalgebras if len(m) == dim]
        small[str(dim)] = {
            "count": len(group),
            "alternative": sum(_is_alternative(m) for m in group),
            "norm_multiplicative": sum(_is_norm_multiplicative(m) for m in group),
            "with_zero_divisor_pair": sum(_zero_divisor_pair(m) is not None for m in group),
        }
    eight = []
    for members in (m for m in subalgebras if len(m) == 8):
        alternative = _is_alternative(members)
        norm = _is_norm_multiplicative(members)
        zero = _zero_divisor_pair(members)
        check = clifford_check(level, [i for i in members if i])
        eight.append({
            "basis": list(members),
            "type": "octonion" if alternative and norm and zero is None else "quasi-octonion",
            "alternative": alternative,
            "norm_multiplicative": norm,
            "zero_divisor_pair": zero,
            "wave_defect": check["max_deviation"],
            "stable_region_dimension": len(check["kernel_basis"]),
            "stable_region_basis": ["e%d" % k for k in check["kernel_basis"]],
            "stable_region_is_the_algebra_itself": check["kernel_basis"] == list(members),
        })
    eight.sort(key=lambda entry: entry["basis"])
    octonions = [entry for entry in eight if entry["type"] == "octonion"]
    quasi = [entry for entry in eight if entry["type"] == "quasi-octonion"]
    everything = clifford_check(level, list(range(1, 16)))
    cliques = _clifford_cliques()
    largest = max(len(c) for c in cliques)
    result = {
        "level": level,
        "algebra": ALGEBRA_NAMES[level],
        "convention": CONVENTION,
        "counted": "basis subalgebras: subsets of {e_0, ..., e_15} containing e_0 whose span is closed under the product",
        "basis_subalgebra_counts_by_dimension": counts,
        "dimension_2_and_4": small,
        "dimension_8": eight,
        "octonion_count": len(octonions),
        "quasi_octonion_count": len(quasi),
        "octonions_wave_capable_on_all_of_S": [e["basis"] for e in octonions if e["stable_region_dimension"] == 16],
        "octonions_stable_only_inside_themselves": sum(e["stable_region_is_the_algebra_itself"] for e in octonions),
        "quasi_octonion_stable_regions": [list(t) for t in sorted({tuple(e["stable_region_basis"]) for e in quasi})],
        "all_15_directions": {
            "wave_defect": everything["max_deviation"],
            "violated_pairs": everything["violated_pairs"],
            "pairs_checked": everything["pairs_checked"],
            "kernel_basis": ["e%d" % k for k in everything["kernel_basis"]],
        },
        "maximal_clifford_sets_of_basis_units": {
            "largest_size": largest,
            "largest_sets": [c for c in cliques if len(c) == largest],
            "sizes_of_all_maximal_sets": sorted({len(c) for c in cliques}),
            "radon_hurwitz_bound": radon_hurwitz_rho(16) - 1,
        },
        "status": {
            "mathematics": "derived (exact integer computation; Q(sqrt 3) for the copies)",
            "physical_reading": "set",
            "source": "H237 (k453, holds); Companion v4.10.0-r76.2",
        },
        "limits": [
            "Only basis subalgebras are counted, not all subalgebras of S.",
            "Zero divisors are searched among e_i +- e_j only (as in k453); absence there is not a proof of division.",
            "That the copies are generations (H140-H143) is not shown.",
        ],
    }
    premises = [FIELD_VALUE_IN_LEVEL, DIRAC_PRINCIPLE]
    if include_copies:
        copies = []
        for name, v in (("V1", (1, 0)), ("V2", (-1, 1)), ("V3", (-1, -1))):
            directions = _copy_directions(*v)
            seven = _wave_check_exact(directions)
            with_e8 = _wave_check_exact(directions + [{8: (Fraction(1), Fraction(0))}])
            copies.append({
                "copy": name,
                "v": {"V1": ["1", "0"], "V2": ["-1/2", "sqrt3/2"], "V3": ["-1/2", "-sqrt3/2"]}[name],
                "wave_defect_zero_on_all_of_S": seven,
                "with_e8_full_clifford_set_of_8": with_e8,
            })
        result["g2_copies"] = copies
        result["circle_U_theta_wave_capable_for_all_theta"] = {
            "value": _circle_identity(),
            "note": "after the fact (k453c, not scored); the wave condition does not select the copies",
        }
        premises.append(H138_COPIES)
    return outcome(result, (), premises)


RECIPES = {
    "hs.tower-break": tower_break,
    "hs.radon-hurwitz": radon_hurwitz,
    "hs.sedenion-map": sedenion_map,
}
