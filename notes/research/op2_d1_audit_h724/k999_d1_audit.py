#!/usr/bin/env python3
"""k999 / H724: OP2 D1-Audit. Vorab 85f885cdb2aa60be6acadfd0b0279e1ca38e6fd6.
Fano-Tabellenpfad plus symbolische Blockrechnung und normalisierter Zitatparser.
"""
import json
import re
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.linalg import expm

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEED = 724
BETA_SYM = 0.5494056410
OUT = []


def log(value):
    text = str(value)
    OUT.append(text)
    print(text, flush=True)


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def read_norm(relative):
    with (ROOT / relative).open('r', encoding='utf-8', newline='') as handle:
        return norm(handle.read())


def grading_checks():
    def block(name):
        return sp.Matrix(2, 2, lambda i, j: sp.Symbol(f'{name}{i}{j}'))

    A, B, C, D = (block(name) for name in 'ABCD')
    M = sp.Matrix.vstack(sp.Matrix.hstack(A, B), sp.Matrix.hstack(C, D))
    J = sp.diag(1, 1, -1, -1)
    comm = sp.simplify(M * J - J * M)
    anti = sp.simplify(M * J + J * M)
    expected_comm = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(2), -2 * B),
        sp.Matrix.hstack(2 * C, sp.zeros(2)),
    )
    expected_anti = sp.Matrix.vstack(
        sp.Matrix.hstack(2 * A, sp.zeros(2)),
        sp.Matrix.hstack(sp.zeros(2), -2 * D),
    )
    comm_structure = sp.simplify(comm - expected_comm) == sp.zeros(4, 4)
    anti_structure = sp.simplify(anti - expected_anti) == sp.zeros(4, 4)
    zero = {symbol: 0 for symbol in list(B) + list(C)}
    comm_bc_zero = sp.simplify(comm.subs(zero)) == sp.zeros(4, 4)
    zero_ad = {symbol: 0 for symbol in list(A) + list(D)}
    anti_ad_zero = sp.simplify(anti.subs(zero_ad)) == sp.zeros(4, 4)
    comm_generic_nonzero = any(sp.simplify(value) != 0 for value in comm)
    anti_generic_nonzero = any(sp.simplify(value) != 0 for value in anti)
    lower_input_upper_output = sp.simplify(M[:2, 2:] - B) == sp.zeros(2, 2)
    upper_input_lower_output = sp.simplify(M[2:, :2] - C) == sp.zeros(2, 2)

    E = block('E')
    Jminus = -sp.eye(2)
    restricted_comm = sp.simplify(E * Jminus - Jminus * E) == sp.zeros(2, 2)
    restricted_anti = sp.simplify(E * Jminus + Jminus * E + 2 * E) == sp.zeros(2, 2)

    rng = np.random.default_rng(SEED)
    Jn = np.diag([1.0, 1.0, -1.0, -1.0])
    random_max = 0.0
    for _ in range(100):
        X = rng.normal(size=(4, 4))
        a, b, c, d = X[:2, :2], X[:2, 2:], X[2:, :2], X[2:, 2:]
        expected_c = np.block([[np.zeros((2, 2)), -2 * b], [2 * c, np.zeros((2, 2))]])
        expected_a = np.block([[2 * a, np.zeros((2, 2))], [np.zeros((2, 2)), -2 * d]])
        random_max = max(
            random_max,
            float(np.abs(X @ Jn - Jn @ X - expected_c).max()),
            float(np.abs(X @ Jn + Jn @ X - expected_a).max()),
        )
    even = rng.normal(size=(4, 4))
    even[:2, 2:] = 0.0
    even[2:, :2] = 0.0
    odd = rng.normal(size=(4, 4))
    odd[:2, :2] = 0.0
    odd[2:, 2:] = 0.0
    even_comm = float(np.abs(even @ Jn - Jn @ even).max())
    odd_anti = float(np.abs(odd @ Jn + Jn @ odd).max())

    # -I ist linear, nicht antiunitär: Gegenbeispiel mit alpha=i.
    Jm = -np.eye(2, dtype=complex)
    alpha = 1j
    vector = np.array([1.0 + 0.0j, 0.0 + 0.0j])
    linear_image = Jm @ (alpha * vector)
    antiunitary_image = np.conjugate(alpha) * (Jm @ vector)
    antiunitary_error = float(np.linalg.norm(linear_image - antiunitary_image))

    result = {
        'comm_structure': bool(comm_structure),
        'anti_structure': bool(anti_structure),
        'comm_zero_iff_BC': bool(comm_structure and comm_bc_zero and comm_generic_nonzero),
        'anti_zero_iff_AD': bool(anti_structure and anti_ad_zero and anti_generic_nonzero),
        'one_sided_lower_iff_B': bool(lower_input_upper_output),
        'one_sided_upper_iff_C': bool(upper_input_lower_output),
        'restricted_comm_zero': bool(restricted_comm),
        'restricted_anti_plus_2E_zero': bool(restricted_anti),
        'random_max': random_max,
        'even_comm': even_comm,
        'odd_anti': odd_anti,
        'antiunitary_error': antiunitary_error,
    }
    result['A1_pass'] = bool(
        result['comm_zero_iff_BC'] and result['anti_zero_iff_AD']
        and result['one_sided_lower_iff_B'] and result['one_sided_upper_iff_C']
        and random_max < 1e-12 and even_comm < 1e-12 and odd_anti < 1e-12
    )
    result['A2_pass'] = bool(
        result['restricted_comm_zero'] and result['restricted_anti_plus_2E_zero']
        and antiunitary_error > 1.0
    )
    return result


# Native OP2-Algebra über die Fano-Tabelle (Gegenprobe nutzt rekursives CD).
FANO = [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5)]


def omul(x, y):
    z = np.zeros(8)
    z[0] = x[0] * y[0] - sum(x[i] * y[i] for i in range(1, 8))
    for i in range(1, 8):
        z[i] += x[0] * y[i] + y[0] * x[i]
    for i, j, k in FANO:
        z[k] += x[i] * y[j] - x[j] * y[i]
        z[i] += x[j] * y[k] - x[k] * y[j]
        z[j] += x[k] * y[i] - x[i] * y[k]
    return z


def oconj(x):
    z = x.copy()
    z[1:] = -z[1:]
    return z


def cdmul(x, y):
    a, b, c, d = x[:8], x[8:], y[:8], y[8:]
    return np.concatenate([omul(a, c) - omul(oconj(d), b), omul(d, a) + omul(b, oconj(c))])


E16 = np.eye(16)


def Lm(a):
    return np.array([cdmul(a, E16[j]) for j in range(16)]).T


def Rm(a):
    return np.array([cdmul(E16[j], a) for j in range(16)]).T


def basis(i):
    vector = np.zeros(16)
    vector[i] = 1.0
    return vector


OCT_E = [basis(i) for i in range(1, 8)]
E8 = basis(8)
L8 = Lm(E8)
R8 = Rm(E8)


def uvec(theta, q):
    return np.concatenate([np.cos(theta) * q[:8], np.sin(theta) * q[:8]])


def gammas(theta):
    return [Lm(uvec(theta, q)) for q in OCT_E] + [L8]


def native_checks():
    rng = np.random.default_rng(SEED)
    J = -L8 @ R8
    C = 0.5 * (np.eye(16) + J)
    A = 0.5 * (np.eye(16) - J)
    idx = [i for i in range(16) if i not in (0, 8)]
    expected_diag = -np.ones(16)
    expected_diag[[0, 8]] = 1.0
    diag_error = float(np.abs(np.diag(J) - expected_diag).max())
    j2_error = float(np.abs(J @ J - np.eye(16)).max())
    rank_c = int(np.linalg.matrix_rank(C))
    rank_a = int(np.linalg.matrix_rank(A))

    odd_fracs = []
    for theta in (0.0, 0.37, 2 * np.pi / 3, 1.1):
        gs = gammas(theta)
        odd = 0.0
        total = 0.0
        for g in gs:
            go = 0.5 * (g - J @ g @ J)
            odd += float(np.sum(go ** 2))
            total += float(np.sum(g ** 2))
        odd_fracs.append(odd / total)
    odd_error = max(abs(value - 7 / 32) for value in odd_fracs)

    def evaluate(theta, k):
        H = sum(k[m] * 1j * gammas(theta)[m] for m in range(8))
        D_full = A @ H @ A
        Dm = D_full[np.ix_(idx, idx)]
        K = (A @ H @ C @ H @ A)[np.ix_(idx, idx)]
        Jm = J[np.ix_(idx, idx)]
        return {
            'k': k,
            'comm_JH': float(np.abs(J @ H - H @ J).max()),
            'comm_DJ': float(np.abs(J @ D_full - D_full @ J).max()),
            'projector': float(np.abs(A @ D_full @ A - D_full).max()),
            'hermitian': float(np.abs(D_full - D_full.conj().T).max()),
            'comm_Dm': float(np.abs(Dm @ Jm - Jm @ Dm).max()),
            'anti_Dm': float(np.abs(Dm @ Jm + Jm @ Dm).max()),
            'D2': float(np.abs(Dm @ Dm - ((k @ k) * np.eye(14) - K)).max()),
            'rank_K': int(np.linalg.matrix_rank(K, tol=1e-9)),
            'directional': bool(np.linalg.norm(k[:7]) > 1e-9),
        }

    fixed_k = np.array([0.3, -0.2, 0.5, 0.7, -0.4, 0.1, 0.6, 0.8])
    fixed = evaluate(0.37, fixed_k)
    trials = [evaluate(rng.uniform(0, 2 * np.pi), rng.normal(size=8)) for _ in range(24)]
    pure_k = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])
    pure = evaluate(0.37, pure_k)
    all_runs = [fixed] + trials + [pure]
    generic_runs = [fixed] + trials
    directional_ranks = sorted({run['rank_K'] for run in generic_runs if run['directional']})

    G = -0.5 * L8 - R8
    GA = (A @ G @ A)[np.ix_(idx, idx)]
    charge_abs = np.abs(np.linalg.eigvals(GA).imag)
    charge_error = float(np.max(np.abs(charge_abs - 0.5)))
    charge_values = sorted({round(float(value), 6) for value in charge_abs})
    S2pi = expm(2 * np.pi * G)
    holonomy_error = float(np.abs(S2pi[np.ix_(idx, idx)] + np.eye(14)).max())

    result = {
        'diag_error': diag_error,
        'J2_error': j2_error,
        'rank_C': rank_c,
        'rank_A': rank_a,
        'odd_fracs': odd_fracs,
        'odd_error': float(odd_error),
        'comm_JH_fixed': fixed['comm_JH'],
        'comm_DJ_max': max(run['comm_DJ'] for run in all_runs),
        'projector_max': max(run['projector'] for run in all_runs),
        'hermitian_max': max(run['hermitian'] for run in all_runs),
        'comm_Dm_max': max(run['comm_Dm'] for run in all_runs),
        'anti_Dm_fixed': fixed['anti_Dm'],
        'D2_max': max(run['D2'] for run in all_runs),
        'directional_ranks': directional_ranks,
        'pure_e8_rank_K': pure['rank_K'],
        'charge_error': charge_error,
        'charge_values': charge_values,
        'holonomy_error': holonomy_error,
        'offset': 0.5,
        'beta_minus_offset': BETA_SYM - 0.5,
    }
    result['C1_pass'] = bool(
        diag_error < 1e-12 and j2_error < 1e-12 and rank_c == 2 and rank_a == 14
        and odd_error < 1e-12 and fixed['comm_JH'] > 1e-6
        and result['comm_DJ_max'] < 1e-12 and result['projector_max'] < 1e-12
        and result['hermitian_max'] < 1e-12 and result['comm_Dm_max'] < 1e-12
        and fixed['anti_Dm'] > 1e-6
    )
    result['C2_pass'] = bool(
        result['D2_max'] < 1e-10 and directional_ranks == [2] and pure['rank_K'] == 0
    )
    result['C3_pass'] = bool(
        charge_error < 1e-8 and charge_values == [0.5]
        and holonomy_error < 1e-10 and abs(result['beta_minus_offset'] - 0.0494056410) < 1e-12
    )
    return result


OLD18 = 'sources/research/parts/v470/18_op1_op2_mathematics.tex'
OLD10 = 'sources/research/parts/v470/10_sphaera_and_physics.tex'
H270 = 'notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md'
H274 = 'notes/research/hilbert_shift_felder_2026_11_24/j_eindeutig_h274/Ergebnis_H274_J_Eindeutigkeit.md'
H676 = 'notes/research/op2_dirac_dminus_h676/Ergebnis_H676_Dirac_Dminus.md'
R79 = 'notes/research/v4_10_0_r79_op2_dirac/rounds/v4100_r79_round.tex'
CURRENT = 'paper/physics-standalone/sections/09-open.tex'


def quote(qid, path, needle):
    return {'id': qid, 'path': path, 'needle': needle}


QUOTES = [
    quote('old_d1_formula', OLD18, "D_{-}J=-JD_{-}"),
    quote('old_d1_gloss', OLD18, 'preserves the $J$-antisymmetric sector'),
    quote('old_d1_remark', OLD18, 'must anticommute with $J$'),
    quote('old_t1_commute', OLD18, 'JL_0J^{-1} = L_0'),
    quote('old_d2_restriction', OLD18, r'D_{-}^2 = L_0^2|_{\Hplusminus}'),
    quote('old_d3_riemann', OLD18, 'imaginary parts of the Riemann zeros'),
    quote('old_d4_prime', OLD18, 'prime lattice structure'),
    quote('old_t2_block', OLD18, 'JL_0 = L_0 J'),
    quote('old_goe_antiunitary', OLD10, 'anti-unitary involution'),
    quote('old_goe_d1', OLD10, 'By condition~(D1)'),
    quote('old_unitary_open', OLD10, 'open (v4.8.0-r04)'),
    quote('old_corollary_closed', OLD18, 'OP~2 is closed except for (T4)'),
    quote('native_h270_noncomm', H270, '[J, L₀] ≠ 0'),
    quote('native_h270_odd', H270, 'Gesamtanteil **7/32**'),
    quote('native_h270_compression', H270, 'D₋(k) = A H_θ(k) A'),
    quote('native_h270_d3', H270, 'Der native Versatz ist ½'),
    quote('native_h270_d4', H270, 'kein natives Gegenstück'),
    quote('native_h274_schur', H274, 'keine Lösungen der vollen Gleichung'),
    quote('native_r79_d1', R79, 'do not agree for a grading'),
    quote('native_h676_hermitian', H676, 'D₋ = A L₀ A ist auf H₋'),
    quote('current_op2_open', CURRENT, 'That OP2 asks for such an involution is not derived.'),
]


def quote_checks():
    cache = {}
    results = {}
    for spec in QUOTES:
        path = spec['path']
        if path not in cache:
            cache[path] = read_norm(path)
        needle = norm(spec['needle'])
        count = cache[path].count(needle)
        results[spec['id']] = {**spec, 'count': count, 'found': count > 0}
    return results


def matrix_rows():
    return [
        {'id': 'D1', 'alte_prämisse': 'Sektorerhalt und Anticommutation werden gleichgesetzt', 'alt_status': 'inkonsistent', 'nativ_status': 'korrigiert: Sektorerhalt/[D,J]=0; ungerader Operator getrennt', 'quotes': ['old_d1_formula', 'old_d1_gloss', 'old_d1_remark', 'native_r79_d1']},
        {'id': 'D2', 'alte_prämisse': 'L0|H-_Restriktion und tautologische Korrektur', 'alt_status': 'nicht wohldefiniert', 'nativ_status': 'D2 als A L0^2 A-K mit Rang-2-K bestätigt', 'quotes': ['old_d2_restriction', 'native_h270_compression', 'native_h274_schur']},
        {'id': 'D3', 'alte_prämisse': 'Riemann-Nullstellen, Stone-von Neumann und beta-Spektrallücke', 'alt_status': 'Quelle zurückgezogen/offen', 'nativ_status': 'nicht erfüllt: nativer Versatz 1/2', 'quotes': ['old_d3_riemann', 'native_h270_d3', 'native_h274_schur']},
        {'id': 'D4', 'alte_prämisse': 'Prime-Lattice-Pi_n ohne native Definition', 'alt_status': 'im geprüften nativen Quellensatz nicht registriert', 'nativ_status': 'offen; nur S(theta)-Kovarianz bekannt', 'quotes': ['old_d4_prime', 'native_h270_d4']},
        {'id': 'T1', 'alte_prämisse': '[J,L0]=0 für die Restriktion', 'alt_status': 'nativ widerlegt (7/32)', 'nativ_status': 'Existenz nur in Kompressionsform', 'quotes': ['old_t1_commute', 'native_h270_noncomm', 'native_h270_odd']},
        {'id': 'T2', 'alte_prämisse': 'Blockdiagonale, Riemann-Nullstellen und offene Unitary Equivalence', 'alt_status': 'alter Beweis nicht tragfähig', 'nativ_status': 'Selbstadjungiertheit der Kompression unabhängig bestätigt', 'quotes': ['old_t2_block', 'old_d3_riemann', 'old_unitary_open', 'native_h676_hermitian']},
        {'id': 'T3', 'alte_prämisse': 'D1 und angeblich antiunitäres J=-I', 'alt_status': 'inkonsistent; -I ist nicht antiunitär', 'nativ_status': 'GOE-Statistik offen/nicht gerechnet', 'quotes': ['old_goe_d1', 'old_goe_antiunitary', 'native_h270_noncomm']},
        {'id': 'T4', 'alte_prämisse': 'Offene Unitary Equivalence, Riemann-Quelle und externer Scale-Ratio', 'alt_status': 'keine Closure', 'nativ_status': 'Offsetfrage als OP1-Rest/Lesart, nicht geschlossen', 'quotes': ['old_unitary_open', 'old_d3_riemann', 'current_op2_open']},
        {'id': 'cor:op2-status', 'alte_prämisse': 'T1-T3 als closed vorausgesetzt', 'alt_status': 'nicht gedeckt', 'nativ_status': 'OP2 bleibt offen', 'quotes': ['old_corollary_closed', 'current_op2_open']},
    ]


def pi_search():
    native_paths = [
        H270, H274, H676,
        'notes/research/op2_d3_spektral_h684/Ergebnis_H684_D3_Spektral.md',
        'notes/research/op2_d3_rest_h689/Ergebnis_H689_OP2_D3_Rest.md',
        'notes/research/v4_10_0_r79_op2_dirac/README.md', R79, CURRENT,
        'sources/research/parts/v4100-post-release-layers.tex',
        'sources/research/parts/v5-research-layers.tex',
    ]
    occurrence_patterns = [re.compile(r'Pi_n'), re.compile(r'\\Pi_n'), re.compile('Πₙ|Π_n'), re.compile('Kaskadenprojektion|cascade projection', re.I)]
    definition_pattern = re.compile(r'\\begin\{definition\}|\\newcommand|\\def\\Pi|Pi_n\s*:=|\\Pi_n\s*:=', re.I)
    occurrences = []
    candidates = []
    for relative in native_paths:
        with (ROOT / relative).open('r', encoding='utf-8', newline='') as handle:
            for number, line in enumerate(handle, 1):
                if any(pattern.search(line) for pattern in occurrence_patterns):
                    item = {'path': relative, 'line': number, 'text': norm(line)[:500]}
                    occurrences.append(item)
                    if definition_pattern.search(line):
                        candidates.append(item)
    return {'scope': native_paths, 'occurrences': occurrences, 'definition_candidates': candidates}


def main():
    log('== H724/k999: OP2 D1-Audit, Vorab 85f885cd ==')
    grading = grading_checks()
    log(f"Grading: A1={grading['A1_pass']} A2={grading['A2_pass']} random_max={grading['random_max']:.3e} antiunitary_error={grading['antiunitary_error']:.3e}")
    native = native_checks()
    log(f"Native: C1={native['C1_pass']} C2={native['C2_pass']} C3={native['C3_pass']} odd_error={native['odd_error']:.3e} D2_max={native['D2_max']:.3e}")
    log(f"Native: comm_JH_fixed={native['comm_JH_fixed']:.6e} anti_Dm_fixed={native['anti_Dm_fixed']:.6e} ranks={native['directional_ranks']} pure_e8={native['pure_e8_rank_K']}")
    log(f"Native: charge_values={native['charge_values']} charge_error={native['charge_error']:.3e} holonomy_error={native['holonomy_error']:.3e}")

    quotes = quote_checks()
    missing = [qid for qid, item in quotes.items() if not item['found']]
    log(f"Quotes: {len(quotes) - len(missing)}/{len(quotes)} gefunden; fehlend={missing}")
    rows = matrix_rows()
    for row in rows:
        row['quotes_found'] = all(quotes[qid]['found'] for qid in row['quotes'])
        log(f"Matrix {row['id']}: quotes={row['quotes_found']} alt={row['alt_status']} nativ={row['nativ_status']}")
    pi = pi_search()
    log(f"Pi-Suche: occurrences={len(pi['occurrences'])} definition_candidates={len(pi['definition_candidates'])} (Scope begrenzt auf native Dateien)")

    a3_ids = ['old_d1_formula', 'old_d1_gloss', 'old_d1_remark', 'old_t1_commute', 'native_r79_d1']
    a3_pass = all(quotes[qid]['found'] for qid in a3_ids)
    a_pass = bool(grading['A1_pass'] and grading['A2_pass'] and a3_pass)
    matrix_quotes_ok = sum(1 for row in rows if row['quotes_found'])
    b_pass = bool(
        len(rows) == 9 and matrix_quotes_ok == 9 and not missing
        and all(row['alt_status'] != 'closed' for row in rows)
        and native['C1_pass'] and native['C2_pass'] and native['C3_pass']
        and grading['antiunitary_error'] > 1.0 and len(pi['definition_candidates']) == 0
    )
    c4_pass = bool(len(pi['scope']) > 0 and len(pi['definition_candidates']) == 0)
    c_pass = bool(native['C1_pass'] and native['C2_pass'] and native['C3_pass'] and c4_pass)
    core_ok = bool(grading['A1_pass'] and grading['A2_pass'] and native['C1_pass'] and native['C2_pass'] and native['C3_pass'])
    if not core_ok:
        verdict = 'widerlegt'
    elif a_pass and b_pass and c_pass:
        verdict = 'trägt'
    else:
        verdict = 'trägt teilweise'

    checks = {
        'A1': grading['A1_pass'], 'A2': grading['A2_pass'], 'A3': a3_pass,
        'A': a_pass, 'B': b_pass, 'C1': native['C1_pass'], 'C2': native['C2_pass'],
        'C3': native['C3_pass'], 'C4': c4_pass, 'C': c_pass,
        'matrix_rows': len(rows), 'matrix_quotes_ok': matrix_quotes_ok,
        'quote_found_total': len(quotes) - len(missing), 'quote_required_total': len(quotes),
        'native_pi_definitions': len(pi['definition_candidates']),
    }
    log(f"Checks: {checks}")
    log(f"Urteil nach Vorab (nur Audit): {verdict}")

    data = {
        'test': 'H724', 'script': 'k999_d1_audit.py', 'seed': SEED,
        'vorab_commit': '85f885cdb2aa60be6acadfd0b0279e1ca38e6fd6',
        'grading': grading, 'native': native, 'quotes': quotes,
        'matrix': rows, 'pi_search': pi, 'checks': checks, 'verdict': verdict,
    }
    with (HERE / 'k999_daten.json').open('w', encoding='utf-8', newline='') as handle:
        json.dump(data, handle, ensure_ascii=False, indent=1)
    key_values = {
        'grading_random_max': grading['random_max'],
        'antiunitary_error': grading['antiunitary_error'],
        'quote_found_total': checks['quote_found_total'],
        'quote_required_total': checks['quote_required_total'],
        'matrix_rows': len(rows), 'matrix_quotes_ok': matrix_quotes_ok,
        'native_odd_error': native['odd_error'],
        'native_comm_JH_fixed': native['comm_JH_fixed'],
        'native_comm_DJ_max': native['comm_DJ_max'],
        'native_projector_max': native['projector_max'],
        'native_comm_Dm_max': native['comm_Dm_max'],
        'native_anti_Dm_fixed': native['anti_Dm_fixed'],
        'native_D2_max': native['D2_max'],
        'native_pure_e8_rank_K': native['pure_e8_rank_K'],
        'native_charge_error': native['charge_error'],
        'native_holonomy_error': native['holonomy_error'],
        'native_pi_definitions': len(pi['definition_candidates']),
        'A_pass': int(a_pass), 'B_pass': int(b_pass), 'C_pass': int(c_pass),
    }
    for key, value in key_values.items():
        log(f'{key} = {value}')
    log(f'verdict = {verdict}')
    with (HERE / 'k999_out.txt').open('w', encoding='utf-8', newline='') as handle:
        handle.write('\n'.join(OUT) + '\n')
    all_ok = bool(a_pass and b_pass and c_pass and verdict == 'trägt')
    print(f'PASS={all_ok}; verdict={verdict}')
    return 0 if all_ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
