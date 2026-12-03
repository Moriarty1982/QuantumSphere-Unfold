"""Register the frame profiles R/M/T/P, the typed frame maps and the set premises (postulates) in the draft store.

Frames (Convention F, naming r69) are stored as definitions in their own declared frame.  The three maps that are easy to
confuse (the quarter turn z -> iz, time reversal z -> conj(z), and the exchange J_B z = i conj(z), cf. r51, r81) are
declared separately, each with a machine-readable ``Rule:`` line.  ``check_frame_maps`` recomputes their algebra exactly
from that line and stores a check receipt, so a mislabelled map fails the receipt.

The frame-equality postulate (r63.7) and the counting postulate (r67.P) are stored as *conditional* premises with open
guards.  The reference values gamma_L and beta_sym are seeds interpreted by the counting postulate; registered research
notes that insert beta_sym get a declared ``requires`` edge to the seed, so the existing ``impact`` query on the postulate
lists what depends on it.  Nothing here derives a premise or closes a guard.
"""
import hashlib
import json
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import re


from qam.store.orm import store_session
from qam.store.registry import canonical, digest, register, register_guard, register_link

R69 = 'notes/research/v4_10_0_r69_namenskonvention/README.md'
R63 = 'notes/research/v4_10_0_r62_r63/README.md'
R67 = 'notes/research/v4_10_0_r67_zaehlpostulat/README.md'
R02 = 'sources/research/parts/v490-post-release-layers.tex'
MAP_FRAME = 'map-convention-f'

FRAMES = {
    'R': ('Rest frame (Ruheframe)',
          'R is the rest frame (formerly reference frame): the zero of the offset, the pure reference state E = B at the pole of the '
          'sphere of field states (r70.1: b_C = 1). Port reading (r69.4): R = 1:0. R is not the light point P (r24).'),
    'M': ('Matter frame (Materie-Frame)',
          'M is the matter frame, the frame in which data are compared. Height on the compensator axis b_C = 1/gamma_L (r70.1); '
          'obtained from R by the boost of rapidity epsilon = artanh(beta_sym). Port reading (r69.4): M = 1:x with x = beta_sym^2 as '
          'ratio of weights (Convention F, r70.3).'),
    'T': ('Dual frame (Dual-Frame, formerly tachyon frame)',
          'T is the dual frame: by Convention F the image of M under the quarter turn z -> iz (map frame-map-tachyon-quarter-turn). '
          'Height on the compensator axis b_C = -1/gamma_L (r70.1). Port reading (r69.4): T = x:1.'),
    'P': ('Light point (Lichtpunkt, formerly photon proper frame)',
          'P is the light point: by Convention F the degenerate fixed point. b_3 = 1 and b_C = 0 (r70.1). Port reading (r69.4): P = 1:1.'),
}
FRAME_ASSUMPTIONS = [
    'Naming of r69 (author decision of 26 November 2026); the identification of the frames with observers of matter, light and '
    'tachyon remains a reading, and why data are compared in M and not in T is not derived (r69.4).']

# Each map carries a machine-readable line "Rule: z -> <c>*z" or "Rule: z -> <c>*conj(z)", c in {1, -1, i, -i}.
MAPS = {
    'frame-map-tachyon-quarter-turn': (
        'Tachyon map: quarter turn z -> iz',
        'Rule: z -> i*z. The Convention-F map from M to T. It is C-linear and its square is -1, so it is not an involution '
        '(v4.9.0-r02 introduction). It is not time reversal and not the exchange J (r51, r81).'),
    'frame-map-time-reversal': (
        'Time reversal: complex conjugation z -> conj(z)',
        'Rule: z -> conj(z). C-antilinear involution (time reversal, v4.9.0-r02). It is not the map from M to T; applied after the '
        'quarter turn it gives the exchange J.'),
    'frame-map-exchange-J': (
        'Exchange J (J_B): z -> i conj(z)',
        'Rule: z -> i*conj(z). The involutive exchange of matter and tachyon frame, J_B z = i conj(z) = tachyon map after time '
        'reversal (v4.9.0-r02.3(c); E <-> B). C-antilinear involution; an isometry but neither automorphism nor antiautomorphism (r63.7).'),
}
MAP_ASSUMPTIONS = ['Acts on one complex coordinate; the three-dimensional statement of v4.9.0-r02.3(a),(b) is not machine-checked here.']

BETA_SYM = '0.5494056410'
GAMMA_L = '1.8646997646'
BETA_SYM_USERS = [
    ('op1-counting-rule-adopted-as-postulate-r67', 'counting_premise',
     'The registered r67 note states the postulate from which beta_sym is computed.'),
    ('op1-beta-sym-overlap-of-two-readouts-h164', 'beta_sym',
     'The registered excerpt interprets beta_sym as an overlap of two readouts.'),
    ('op1-origin-of-beta-sym-closure-h165', 'beta_sym', 'The registered excerpt concerns the origin and exact value of beta_sym.'),
    ('op1-recalculation-at-exact-beta-sym-k358', 'beta_sym', 'The registered excerpt recalculates results at the exact beta_sym.'),
    ('op4-frame-correction-tm1-juno', 'beta_sym', 'The registered assumptions insert epsilon = artanh(beta_sym).'),
    ('qsc-tower-hc-breaks-swap-symmetry', 'beta_sym', 'The registered assumptions insert mu = beta_sym^2.'),
    ('qsc-tower-no-massless-gauge-field-on-hc', 'beta_sym', 'The registered assumptions insert tan(theta) = beta_sym^2.'),
    ('op5-lambda-photon-superposition-h159', 'beta_sym', 'The registered assumptions insert beta_sym.'),
    ('op5-cascade-attractor', 'beta_sym', 'The registered title uses the attractor Omega_M = beta^2.'),
]


def file_source(repo, path, locator, revision='frame-premises-v1'):
    raw = (repo / path).read_bytes()
    return {'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'revision': revision, 'locator': locator}


# ---- exact map algebra -----------------------------------------------------------------------------------------------
UNITS = {'1': (1, 0), '-1': (-1, 0), 'i': (0, 1), '-i': (0, -1)}
I_MAT = ((0, -1), (1, 0))


def mat_mul(a, b):
    return tuple(tuple(sum(Fraction(a[i][k]) * Fraction(b[k][j]) for k in range(2)) for j in range(2)) for i in range(2))


def parse_rule(body):
    """Real 2x2 matrix over Q of the map z -> c*z or z -> c*conj(z), acting on (Re z, Im z)."""
    found = re.search(r'Rule: z -> (?:(-?i|-?1)\*)?(conj\(z\)|z)\.', body)
    if found is None:
        raise ValueError('Map body requires a machine-readable Rule line')
    a, b = UNITS[found.group(1) or '1']
    conj = found.group(2) != 'z'
    # multiplication by a + ib is [[a, -b], [b, a]]; conjugation is diag(1, -1)
    mult = ((a, -b), (b, a))
    return mat_mul(mult, ((1, 0), (0, -1)) if conj else ((1, 0), (0, 1)))


IDENTITY = ((1, 0), (0, 1))
NEG_IDENTITY = ((-1, 0), (0, -1))


def properties(m):
    commutes = mat_mul(m, I_MAT) == mat_mul(I_MAT, m)
    anticommutes = mat_mul(m, I_MAT) == tuple(tuple(-x for x in row) for row in mat_mul(I_MAT, m))
    square = mat_mul(m, m)
    return {'linear': commutes, 'antilinear': anticommutes, 'involution': square == IDENTITY,
            'square_is_minus_one': square == NEG_IDENTITY}


def check_frame_maps(database, versions):
    """Recompute the properties of the three registered maps from their Rule lines and store a receipt."""
    expected = {'frame-map-tachyon-quarter-turn': {'linear': True, 'involution': False, 'square_is_minus_one': True},
                'frame-map-time-reversal': {'antilinear': True, 'involution': True},
                'frame-map-exchange-J': {'antilinear': True, 'involution': True}}
    checks, error, result = {}, None, 'blocked'
    matrices = {}
    try:
        with store_session(database) as (session, models):
            for object_id, version in versions.items():
                row = session.get(models.qstore_versions, version)
                if row is None or row.object_id != object_id:
                    raise ValueError('Version does not belong to ' + object_id)
                matrices[object_id] = parse_rule(json.loads(row.payload_json)['body'])
        tau, theta, exchange = (matrices[k] for k in expected)
        for object_id, wanted in expected.items():
            found = properties(matrices[object_id])
            checks[object_id] = {'matrix': [[str(x) for x in row] for row in matrices[object_id]],
                                 'wanted': wanted, 'found': {k: found[k] for k in wanted},
                                 'ok': all(found[k] == v for k, v in wanted.items())}
        checks['exchange_equals_tachyon_after_time_reversal'] = mat_mul(tau, theta) == exchange
        checks['pairwise_distinct'] = len({tau, theta, exchange}) == 3
        checks['order_matters'] = mat_mul(theta, tau) != mat_mul(tau, theta)
        result = 'passed' if all(c['ok'] for c in checks.values() if isinstance(c, dict)) and all(
            v for k, v in checks.items() if not isinstance(v, dict)) else 'failed'
    except (ValueError, KeyError) as exc:
        error = str(exc)
    return store_receipt(database, 'frame-map-algebra-v1', versions, result, checks, error,
                         'Linearity, antilinearity, involution and composition of the three named maps on one complex coordinate, '
                         'recomputed exactly from the Rule lines of the registered versions')


# ---- counting postulate root ---------------------------------------------------------------------------------------
def counting_root(area, terms=500, digits=60):
    getcontext().prec = digits
    return _counting_root(tuple(area(k) for k in range(1, terms + 1)), digits)


@lru_cache(maxsize=None)
def _counting_root(coefficients, digits):
    """Bisection on the counting sum; deterministic, so repeated calls with the same areas reuse the result."""
    getcontext().prec = digits
    two = Decimal(2)
    ln2 = two.ln()

    def total(g):
        return sum(((1 - g * c) * ln2).exp() for c in coefficients)

    low, high = Decimal(1), Decimal(4)
    for _ in range(190):
        mid = (low + high) / 2
        low, high = (mid, high) if total(mid) > 1 else (low, mid)
    gamma = (low + high) / 2
    beta = ((gamma - 1) / (gamma + 1)).sqrt()
    return gamma, beta, total(gamma) - 1


def check_counting_postulate(database, versions):
    """Recompute gamma_L and beta_sym from rules C1-C3 and compare with the registered reference seeds."""
    checks, error, result = {}, None, 'blocked'
    try:
        with store_session(database) as (session, models):
            seeds = {}
            for name in ('gamma_l', 'beta_sym'):
                row = session.get(models.qstore_versions, versions[name])
                seeds[name] = json.loads(row.payload_json)['value']
        getcontext().prec = 60
        casimir = lambda k: (Decimal(k * (k + 2)) / 3).sqrt()
        gamma, beta, residue = counting_root(casimir)
        semiclassical = lambda k: Decimal(k + 1) / 2
        gamma_sc, beta_sc, residue_sc = counting_root(semiclassical)
        checks = {'gamma_l_computed': format(gamma, '.20f'), 'beta_sym_computed': format(beta, '.20f'),
                  'sum_residue_at_root': format(residue, '.3e'),
                  'registered_gamma_l': seeds['gamma_l'], 'registered_beta_sym': seeds['beta_sym'],
                  'gamma_l_matches_10_digits': format(gamma, '.10f') == seeds['gamma_l'],
                  'beta_sym_matches_10_digits': format(beta, '.10f') == seeds['beta_sym'],
                  'semiclassical_area_gamma_l': format(gamma_sc, '.20f'),
                  'semiclassical_area_is_two_and_hopf': abs(gamma_sc - 2) < Decimal(10) ** -30 and abs(beta_sc ** 2 - Decimal(1) / 3) < Decimal(10) ** -30,
                  'sum_over_k': 'k from 1 to 500 with k = 2j; tail below 2^-500 is neglected; rule C3 enters as the exponent 1 (one bit at j = 1/2)'}
        result = 'passed' if all(v for k, v in checks.items() if k.endswith(('10_digits', '_hopf'))) else 'failed'
    except (ValueError, KeyError) as exc:
        error = str(exc)
    return store_receipt(database, 'counting-postulate-root-v1', versions, result, checks, error,
                         'The unique positive root of the sum over k >= 1 of 2^(1 - gamma_L c_k) = 1 with c_k = sqrt(k(k+2)/3), '
                         'and beta_sym = sqrt((gamma_L - 1)/(gamma_L + 1)); this only computes the consequence of the set rule, '
                         'it does not derive the rule')


def store_receipt(database, checker, versions, result, checks, error, assertion):
    inputs = {}
    with store_session(database) as (session, models):
        for version in dict.fromkeys(versions.values()):
            row = session.get(models.qstore_versions, version)
            inputs[version] = {'format': 'qstore-version-v1', 'object_id': row.object_id,
                               'kind': session.get(models.qstore_objects, row.object_id).object_type, 'frame': row.frame,
                               'status': row.status, 'payload': json.loads(row.payload_json)}
    receipt = {'format': 'qstore-check-v1', 'checker': checker,
               'checker_hash': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'request': dict(sorted(versions.items())), 'inputs': inputs, 'result': result, 'residuals': checks, 'error': error,
               'assertion_tested': assertion,
               'scope': 'Concrete registered entries only; the premises themselves remain conditional with open guards'}
    key = digest(receipt)
    with store_session(database) as (session, models):
        if session.get(models.qstore_checks, key) is None:
            session.add(models.qstore_checks(receipt_hash=key, checker=checker, checker_hash=receipt['checker_hash'],
                                             result=result, receipt_json=canonical(receipt)))
            session.flush()
            for version in dict.fromkeys(versions.values()):
                session.add(models.qstore_check_inputs(receipt_hash=key, version_hash=version))
            session.add(models.qstore_ledger(event_type='VERIFY', payload_json=canonical({'receipt_hash': key})))
    return {'receipt_hash': key, 'result': result}


# ---- registration ----------------------------------------------------------------------------------------------------
def register_frame_premises(database, repo, research_notes):
    repo = Path(repo)
    records = {'frames': {}, 'maps': {}}
    for letter, (title, body) in FRAMES.items():
        records['frames'][letter] = register(database, repo, {
            'object_id': 'frame-profile-' + letter, 'kind': 'definition', 'frame': letter, 'status': 'declared',
            'source': file_source(repo, R69, 'Convention r69.1 and r69.4; heights from r70.1'),
            'payload': {'title': title, 'body': body, 'scope': 'Convention F frame profile; naming of r69',
                        'assumptions': FRAME_ASSUMPTIONS}})['version_hash']
    for object_id, (title, body) in MAPS.items():
        records['maps'][object_id] = register(database, repo, {
            'object_id': object_id, 'kind': 'definition', 'frame': MAP_FRAME, 'status': 'declared',
            'source': file_source(repo, R02, 'Theoremlet v4.9.0-r02.3 and its introduction'),
            'payload': {'title': title, 'body': body, 'scope': 'Frame map of Convention F on one complex coordinate',
                        'assumptions': MAP_ASSUMPTIONS}})['version_hash']
    maps = records['maps']
    register_link(database, {'source': maps['frame-map-tachyon-quarter-turn'], 'target': records['frames']['M'], 'kind': 'requires',
                             'status': 'declared', 'description': 'Domain of the Convention-F map (T is its image of M)'})
    equality = register(database, repo, {
        'object_id': 'postulate-frame-equality-r63-7', 'kind': 'definition', 'frame': MAP_FRAME, 'status': 'conditional',
        'source': file_source(repo, R63, 'Round r63.7, postulate of equal standing of M and T'),
        'payload': {'title': 'Postulate of equal standing of the matter frame and the dual frame',
                    'body': 'The exchange J is required as a symmetry of the field theory: the matter frame M and the dual frame T '
                            'stand on equal footing, so equal mass terms follow. J is an isometry, but neither an automorphism nor '
                            'an antiautomorphism, so the algebra does not supply it (r63.7).',
                    'scope': 'Set premise of Convention F rounds from r63 on',
                    'assumptions': ['Adopted by the author on 26 November 2026 as a working assumption; named, not derived.']}})['version_hash']
    register_link(database, {'source': equality, 'target': maps['frame-map-exchange-J'], 'kind': 'requires', 'status': 'declared',
                             'description': 'The postulate makes the exchange J a symmetry'})
    guards = [register_guard(database, repo, {'subject': equality, 'target': None, 'title': 'Frame equality is a postulate',
              'obligation': 'Derive the equal standing of M and T (the exchange J as a symmetry) from the field theory, or keep it '
                            'named as a premise; results that need it stay conditional on it.',
              'source': file_source(repo, R63, 'Round r63.7')})['guard_hash']]
    premise = register(database, repo, {
        'object_id': 'postulate-counting-rule-r67-p', 'kind': 'definition', 'frame': 'M', 'status': 'conditional',
        'source': file_source(repo, R67, 'Postulate r67.P'),
        'payload': {'title': 'Counting postulate r67.P (C1 weight, C2 Casimir area, C3 one bit in T)',
                    'body': '(C1) In the matter frame M every spin j of a puncture counts with weight 2 (the extremal states m = +-j). '
                            '(C2) The area of a puncture of spin j is proportional to sqrt(j(j+1)) (Casimir spectrum). '
                            '(C3) The frame T counts only j = 1/2 and one such puncture carries one bit. The assignment of the two '
                            'rules to M and T is part of the postulate. Consequence (r67.1): gamma_L is the unique positive root of '
                            'sum_{k>=1} 2^(1 - gamma_L c_k) = 1 with c_k = sqrt(k(k+2)/3), k = 2j.',
                    'scope': 'Set premise; OP1 now reads: derive the counting postulate',
                    'assumptions': ['Adopted by the author on 26 November 2026 as a working assumption; not derived.',
                                    'The reason for the Casimir area (C2) is not explained.']}})['version_hash']
    guards.append(register_guard(database, repo, {'subject': premise, 'target': None, 'title': 'Counting rule is a postulate (OP1)',
                  'obligation': 'Derive C1 to C3 or keep them named as a premise; every result that uses beta_sym stays conditional on them. '
                                'OP1 remains open.', 'source': file_source(repo, R67, 'Postulate r67.P')})['guard_hash'])
    seeds = {}
    for name, value, title in (('gamma_l', GAMMA_L, 'Reference value gamma_L = gamma_M/gamma_T'),
                               ('beta_sym', BETA_SYM, 'Reference value beta_sym = sqrt((gamma_L - 1)/(gamma_L + 1))')):
        seeds[name] = register(database, repo, {
            'object_id': 'seed-' + name.replace('_', '-') + '-r67', 'kind': 'seed', 'frame': 'M', 'status': 'conditional',
            'source': file_source(repo, R67, 'Theoremlet r67.1'),
            'payload': {'title': title, 'value': value, 'value_type': 'decimal-string',
                        'origin': 'Computed from the counting postulate r67.P (r67.1, H165 K-a); not a measurement, not derived',
                        'assumptions': ['Holds only under r67.P; the earlier gamma_L value 1.8646 (r64.6b) came from rounded inputs.'],
                        'definition_version': premise}})['version_hash']
    register_link(database, {'source': seeds['beta_sym'], 'target': seeds['gamma_l'], 'kind': 'requires', 'status': 'declared',
                             'description': 'beta_sym = sqrt((gamma_L - 1)/(gamma_L + 1))'})
    targets = {'beta_sym': seeds['beta_sym'], 'counting_premise': premise}
    dependents = {}
    for note_id, target, why in BETA_SYM_USERS:
        version = research_notes[note_id]['version_hash']
        register_link(database, {'source': version, 'target': targets[target], 'kind': 'requires', 'status': 'declared',
                                 'description': why + ' Declared by the registering agent from the registered text; not reviewed.'})
        dependents[note_id] = version
    receipts = {'frame_maps': check_frame_maps(database, maps),
                'counting_root': check_counting_postulate(database, {'gamma_l': seeds['gamma_l'], 'beta_sym': seeds['beta_sym'],
                                                                      'premise': premise})}
    sources = {path: hashlib.sha256((repo / path).read_bytes()).hexdigest() for path in (R69, R63, R67, R02)}
    records.update({'frame_equality': equality, 'counting_premise': premise, 'seeds': seeds, 'dependents': dependents,
                    'guards': guards, 'receipts': receipts})
    return records, sources
