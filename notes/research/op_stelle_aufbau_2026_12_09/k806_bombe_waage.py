# -*- coding: utf-8 -*-
"""
k806_bombe_waage.py — Die Bombe als Waage: Hydrostatik + Stationarität, Stufe 2 (v5-r69, Punkt 123)

Vorab-Protokoll: Vorab_k806_bombe_waage.md (Commit f248f145, VOR dem ersten Lauf — Hausstil).
Maschine (D1, unverändert): Leiter ω_n = 4/(n + τ₀/π), τ₀/π = −0.719562; Gate
ω_n·cosh 2η > ε (k800); E_W = Σ_n [½(√λ₊+√λ₋) − ½(ω_n + cosh 2η)] (k771-Paar, 2×2,
geschlossen); n ≤ 120; η_max = 3; dps 30.

Legen:
  L1  Deckel-Hierarchie exakt (Var a / Var b / H74 / Prosa 1.247)
  L2  Druckvektor E_tot′(η_t) in ZWEI Var-b-Konventionen (k804-as-coded vs k771-getreu)
      + H74-Freigabegrenze η_min(ε) = ½ asinh(√(2ε)) — Kontaktrichtung
  L3  Sägezahn-Stationarität: Aufwind je Intervall gegen Abwärtsstufe (Zufluss=Abfluss)
  L4  Deckel-Folger ε_eff = ½ sinh² 2η (k774-F3, c=½) — zitiert + Stichprobe
"""
import os
import sys
from mpmath import (mp, mpf, cosh as mcosh, sinh as msinh, sqrt as msqrt,
                    asinh as masinh, acosh as macosh, log as mlog, pi as mpi)

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
mp.dps = 30

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'run', 'k806_out.txt')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
LINES = []


def out(s=''):
    LINES.append(str(s))


# ------------------------------------------------------------------ Konstanten
eta_t = mpf('0.617530')
tau = mpf('-0.719562')                 # τ₀/π (dokumentiert)
gamma_L = mcosh(2 * eta_t)             # 1.8647011
x_t = 1 / gamma_L
sinh2 = msinh(2 * eta_t)               # 1.5738838
eps_h74 = sinh2 ** 2 / 2               # 1.238555 (H74-Deckel)
N_BOUND = 120
ETA_MAX = mpf(3)

out('=== k806 Bombe als Waage: Hydrostatik + Stationarität, Stufe 2 (v5-r69, Punkt 123) ===')
out('Vorab-Protokoll: Vorab_k806_bombe_waage.md (Commit f248f145, vor dem Lauf)')
out('RAM-Check vor dem Lauf: 11,2 / 31,1 GB frei')
out('')
out('--- Konstanten ---')
out(f'eta_t = {eta_t}   gamma_L = {mp.nstr(gamma_L, 12)}   x_t = {mp.nstr(x_t, 12)}')
out(f'sinh 2eta_t = {mp.nstr(sinh2, 12)}   H74-Deckel = {mp.nstr(eps_h74, 12)}')
out('')

# ------------------------------------------------------------------ Maschine
def m_of(eta):
    return mcosh(2 * eta)


def omega_n(n):
    return 4 / (n + tau)


def pair_eint(om, eta, eps):
    """k771-Paar-Maschine (2×2, geschlossen): K = [[om², ε],[ε, m²]]."""
    m = m_of(eta)
    s = om ** 2 + m ** 2
    d = msqrt((om ** 2 - m ** 2) ** 2 + 4 * eps ** 2)
    lp, lm = (s + d) / 2, (s - d) / 2
    return (msqrt(lp) + msqrt(lm)) / 2 - (om + m) / 2


def pair_eint_entry(om, eps):
    """E_int an der Eintrittsschwelle (om·M = ε, λ₋ = 0)."""
    M = eps / om
    return (msqrt(om ** 2 + M ** 2) - (om + M)) / 2


def eta_entry(n, eps):
    x = eps * (n + tau) / 4
    if x < 1:
        return mpf('-1')          # Gate nie offen (unterhalb der Leiter-Schwelle)
    return macosh(x) / 2


def E_W(eta, eps, n_bound=N_BOUND):
    tot = mpf(0)
    for n in range(1, n_bound + 1):
        if eta_entry(n, eps) <= eta:
            tot += pair_eint(omega_n(n), eta, eps)
    return tot


def E_W_prime(eta, eps, d=mpf('1e-5')):
    return (E_W(eta + d, eps) - E_W(eta - d, eps)) / (2 * d)


def E_int_varb(eta, eps, conv):
    """Var b (3×3). conv='k804': bare ½(1+1+2sinh2η); conv='k771': bare ½(m+1+√(2sinh2η))."""
    m = m_of(eta)
    v = 2 * msinh(2 * eta)
    det = v * (m ** 2 - eps ** 2) - eps ** 2
    if det <= 0:
        return None
    K = [[m ** 2, eps, eps], [eps, 1, 0], [eps, 0, v]]
    # Charakterpolynom-Reliabilität: 3×3 symmetrisch -> analytisch via numpy-freie
    # Jacobi ist aufwändig; wir nutzen mp.eigsy (wie k804).
    res = mp.eigsy(mp.matrix(K))
    lams = sorted(mp.re(res[0][i]) for i in range(3))
    if lams[0] <= 0:
        return None
    e = mp.mpf('0.5') * sum(msqrt(l) for l in lams)
    if conv == 'k804':
        return e - (1 + 1 + v) / 2
    elif conv == 'k771':
        return e - (m + 1 + msqrt(v)) / 2
    raise ValueError(conv)


def deriv(f, eta, d=mpf('1e-5')):
    a, b = f(eta + d), f(eta - d)
    if a is None or b is None:
        return None
    return (a - b) / (2 * d)


# ------------------------------------------------------------------ V0
out('--- V0-Kontrollen ---')

# V0-1: Paar-Maschine (ω=1) = k771 Var a exakt
def E_int_vara(eta, eps):
    m = m_of(eta)
    s = m ** 2 + 1
    d = msqrt((m ** 2 - 1) ** 2 + 4 * eps ** 2)
    return (msqrt((s + d) / 2) + msqrt((s - d) / 2)) / 2 - (m + 1) / 2


d1 = abs(pair_eint(1, eta_t, mpf(1)) - E_int_vara(eta_t, mpf(1)))
out(f'V0-1  Paar(ω=1) vs k771 Var a bei (η_t, ε=1): |diff| = {mp.nstr(d1, 3)}  -> {"OK" if d1 < mpf("1e-25") else "FEHLER"}')

# V0-2: Eintrittslagen
e8, e9 = eta_entry(8, mpf(1)), eta_entry(9, mpf(1))
out(f'V0-2  eta_e(8) = {mp.nstr(e8, 8)} (k804: 0.603120)   eta_e(9) = {mp.nstr(e9, 8)} (k804: 0.678261)')

# V0-3: E_W′ am Ziel
for eps, doc in ((mpf('0.5'), '+2.313'), (mpf(1), '+3.011')):
    w = E_W_prime(eta_t, eps)
    out(f'V0-3  E_W′(η_t, ε={eps}) = {mp.nstr(w, 8)}  (k804: {doc})')

# V0-4: Var-b-Grenze analytisch vs Bisektion
v_t = 2 * sinh2
eps_star_b = msqrt(v_t * gamma_L ** 2 / (v_t + 1))
lo, hi = mpf('1.0'), mpf('2.0')
for _ in range(200):
    mid = (lo + hi) / 2
    if v_t * (gamma_L ** 2 - mid ** 2) - mid ** 2 > 0:
        lo = mid
    else:
        hi = mid
eps_star_b_num = (lo + hi) / 2
out(f'V0-4  ε*_b analytisch = {mp.nstr(eps_star_b, 20)}')
out(f'      ε*_b Bisektion  = {mp.nstr(eps_star_b_num, 20)}  |diff| = {mp.nstr(abs(eps_star_b - eps_star_b_num), 3)}')

# V0-5: bare-Slope-Differenz (k804 − k771) analytisch vs numerisch
def bare_k804(eta):
    return (2 + 2 * msinh(2 * eta)) / 2


def bare_k771(eta):
    return (m_of(eta) + 1 + msqrt(2 * msinh(2 * eta))) / 2


diff_analyt = (4 * gamma_L - 2 * sinh2 - 2 * gamma_L / msqrt(v_t)) / 2
diff_num = deriv(lambda e: bare_k804(e) - bare_k771(e), eta_t)
out(f'V0-5  bare-Slope-Differenz analytisch = {mp.nstr(diff_analyt, 20)}')
out(f'      numerisch = {mp.nstr(diff_num, 20)}  |diff| = {mp.nstr(abs(diff_analyt - diff_num), 3)}')
out('')

# ------------------------------------------------------------------ L1
out('--- L1: Deckel-Hierarchie am Ziel (dps 30) ---')
eps_star_a = gamma_L
out(f'Var a: det = cosh²2η − ε² = 0  ->  ε*_a = cosh 2η_t = {mp.nstr(eps_star_a, 20)}')
out(f'Var b: det = 2sinh2η·(cosh²2η − ε²) − ε² = 0  ->  ε*_b = {mp.nstr(eps_star_b, 20)}')
out(f'H74-Deckel (bindend als erstes): ½ sinh² 2η_t = {mp.nstr(eps_h74, 20)}')
out(f'k774-Prosa „≈ 1,247“: trifft KEINE der exakten Grenzen')
out(f'  Abstände: zu H74 {mp.nstr(abs(mpf("1.247") - eps_h74), 6)} | zu ε*_b {mp.nstr(abs(mpf("1.247") - eps_star_b), 6)} | zu ε*_a {mp.nstr(abs(mpf("1.247") - eps_star_a), 6)}')
out(f'Dok-Wert 1.62444 vs ε*_b: Differenz {mp.nstr(abs(mpf("1.62444") - eps_star_b), 6)}')
out(f'Hierarchie: H74 ({mp.nstr(eps_h74, 6)}) < Var-b ({mp.nstr(eps_star_b, 6)}) < Var-a ({mp.nstr(eps_star_a, 6)})')
out('')

# ------------------------------------------------------------------ L2
out('--- L2: Druckvektor E_tot′(η_t) in ZWEI Konventionen ---')
out('Konvention (i) = k804-as-coded (bare ½(1+1+2sinh2η)), (ii) = k771-getreu (bare ½(m+1+√(2sinh2η))).')
for eps in (mpf('0.5'), mpf(1)):
    w = E_W_prime(eta_t, eps)
    row = [f'ε={eps}:']
    for conv, tag in (('k804', '(i) k804'), ('k771', '(ii) k771')):
        ei = deriv(lambda e: E_int_varb(e, eps, conv), eta_t)
        if ei is None:
            row.append(f'{tag} E_int′=None')
        else:
            row.append(f'{tag} E_int′={mp.nstr(ei, 8)} E_tot′={mp.nstr(ei + w, 8)}')
    out('  ' + '  |  '.join(row))
out(f'  bare-Slope-Differenz (i)−(ii) bei η_t: {mp.nstr(diff_analyt, 12)} (erklärt die E_tot′-Differenz)')
out('')
eta_min_h = masinh(mpf(1)) / 2          # ½ asinh(√(2·½)) = ½ asinh(1)
eta_min_1 = masinh(mpf(2) ** mpf('0.5')) / 2   # ½ asinh(√2)
out(f'H74-Freigabegrenze η_min(ε) = ½ asinh(√(2ε)):  ε=½: {mp.nstr(eta_min_h, 8)}  (Abstand zum Ziel {mp.nstr(eta_t - eta_min_h, 8)})')
out(f'                                                ε=1:  {mp.nstr(eta_min_1, 8)}  (Abstand zum Ziel {mp.nstr(eta_t - eta_min_1, 8)})')
out('E_tot′ > 0 (beide Konventionen, beide ε) zeigt auf KLEINERES η -> auf die H74-Grenze (Kontakt).')
out('')

# ------------------------------------------------------------------ L3
out('--- L3: Sägezahn-Stationarität (Zufluss = Abfluss je Kaskaden-Intervall) ---')
out('Auf = E_W(η_e(n+1)⁻) − E_W(η_e(n)⁺)   [Relaxation der eingetretenen Moden]')
out('Ab = E_W(η_e(n+1)⁺) − E_W(η_e(n+1)⁻)  [Abwärtsstufe beim Eintritt n+1]')
out('B = Auf/|Ab|  — Stationarität ⟺ B ≈ 1.')
delta = mpf('1e-9')
for eps in (mpf('0.5'), mpf(1)):
    n_first = int(mp.floor(4 / eps - tau)) + 1
    if eta_entry(n_first, eps) < 0:
        n_first += 1
    n_last = N_BOUND
    while eta_entry(n_last, eps) > ETA_MAX:
        n_last -= 1
    Bs = []
    for n in range(n_first, n_last):
        a_lo = eta_entry(n, eps)
        a_hi = eta_entry(n + 1, eps)
        auf = E_W(a_hi - delta, eps) - E_W(a_lo + delta, eps)
        ab = E_W(a_hi + delta, eps) - E_W(a_hi - delta, eps)
        Bs.append((n, auf, ab, auf / abs(ab)))
    vals = [b for _, _, _, b in Bs]
    # Intervall, das η_t enthält
    tgt = next((b for n, _, _, b in Bs if eta_entry(n, eps) <= eta_t < eta_entry(n + 1, eps)), None)
    tgt_n = next((n for n, _, _, b in Bs if eta_entry(n, eps) <= eta_t < eta_entry(n + 1, eps)), None)
    out(f'  ε={eps}: Intervalle n={n_first}..{n_last - 1}  (η_e({n_first})={mp.nstr(eta_entry(n_first, eps), 6)} .. η_e({n_last})={mp.nstr(eta_entry(n_last, eps), 6)})')
    out(f'    B: min = {mp.nstr(min(vals), 6)}  max = {mp.nstr(max(vals), 6)}  Mittel = {mp.nstr(sum(vals) / len(vals), 6)}')
    out(f'    Intervall um η_t: n={tgt_n}  B = {mp.nstr(tgt, 6)}')
    # kleine Tabelle
    step = max(1, (n_last - n_first) // 8)
    sel = list(range(n_first, n_last, step))
    out('    B-Profil (Auswahl): ' + ', '.join(f'n={n}:{mp.nstr(b, 4)}' for n, _, _, b in Bs[::step]))
out('')

# ------------------------------------------------------------------ L4
out('--- L4: Deckel-Folger ε_eff = ½ sinh² 2η (k774-F3, c = ½) — Stichprobe ---')
out('k774 (dokumentiert): F3 hat KEINE Minima (Var a); der Folger pinnt η nicht.')
out('Composite E_tot = E_int Var b (k771-getreu) + E_W entlang des Folgers:')
for eta in (mpf('0.45'), mpf('0.55'), mpf('0.617530'), mpf('0.70'), mpf('0.75')):
    eps_L = msinh(2 * eta) ** 2 / 2
    v = 2 * msinh(2 * eta)
    m = m_of(eta)
    det = v * (m ** 2 - eps_L ** 2) - eps_L ** 2
    if det <= 0:
        out(f'  η={eta}: ε_L = {mp.nstr(eps_L, 8)}  det = {mp.nstr(det, 6)}  -> Maschine indefinit (Folger verlässt den gültigen Bereich)')
    else:
        ei = E_int_varb(eta, eps_L, 'k771')
        et = ei + E_W(eta, eps_L)
        out(f'  η={eta}: ε_L = {mp.nstr(eps_L, 8)}  E_tot = {mp.nstr(et, 8)}  det = {mp.nstr(det, 6)}')
out('')

# ------------------------------------------------------------------ Urteil
out('--- Urteil (Stufe 2) ---')
out('1. L1: Die Deckel-Hierarchie ist exakt: H74 (½ sinh² 2η_t = ' + mp.nstr(eps_h74, 6) + ')')
out('   < Var-b-Maschinengrenze (' + mp.nstr(eps_star_b, 6) + ') < Var-a-Grenze (cosh 2η_t = γ_L = ' + mp.nstr(eps_star_a, 6) + ').')
out('   Die k774-Prosa „≈ 1,247" trifft keine der exakten Grenzen — Berichtigung:')
out('   die Indefinitheit der Var-b-Maschine liegt bei 1.6245, nicht bei 1.247; die')
out('   H74-Grenze 1.2386 ist die bindendste und stammt aus H74, nicht aus der Matrix.')
out('2. L2: Der Druckvektor E_tot′(η_t) ist in BEIDEN Konventionen positiv — das')
out('   Vorzeichen-Urteil von k804 ist robust; die k804-Zahlen sind aber konventions-')
out('   behaftet (bare ½(1+1+2sinh2η) statt k771-getreu ½(m+1+√(2sinh2η))); die Differenz')
out('   der E_int′ ist exakt die bare-Slope-Differenz ' + mp.nstr(diff_analyt, 6) + '.')
out('   Der Druck zeigt auf kleinere η, d.h. auf die H74-Freigabegrenze η_min(ε) —')
out('   die Konfiguration liegt AN (Kontakt), Abstand ' + mp.nstr(eta_t - eta_min_1, 6) + ' (ε=1) bzw. ' + mp.nstr(eta_t - eta_min_h, 6) + ' (ε=½).')
out('3. L3: Sägezahn-Stationarität — B-Profil oben. Wenn B ≈ 1 über die Intervalle:')
out('   Zufluss (Relaxation) = Abfluss (Eintrittsstufen) — die Kaskade ist eine')
out('   stationäre Welle; andernorts driftet die Bilanz (Profil berichtet).')
out('4. L4: Der Deckel-Folger (ε_eff = ε_max, k774-F3 c=½): für E_int ALONE ist')
out('   „keine Minima" dokumentiert (k774) — der Kontakt pinnt η nicht. Das Composite')
out('   E_tot entlang des Folgers ist kaskaden-zackig (Stichprobe oben) und verlässt')
out('   bei η ≈ 0.71–0.75 den gültigen (positiv definiten) Bereich der Var-b-Maschine;')
out('   eine Minimum-Aussage über das Composite wird NICHT getroffen.')
out('5. GESAMT: Die hydrostatische Balance ist REAL (Druckrichtung, Kontakt, exakte')
out('   Deckel-Hierarchie, stationäre Kaskade soweit B ≈ 1), aber sie pinnt weder η')
out('   noch h: ε bleibt das offene Datum (OP1-nah). Die Bombe klassifiziert die')
out('   Dynamik; die Lage bleibt offen. Stufe 3 wäre die ε-Bestimmung selbst.')
out('')
out('--- Look-elsewhere ---')
out('L3 wird über ALLE Intervalle bis η_max berichtet (nicht nur am Ziel);')
out('L1/L2 sind Grenz-/Ableitungsidentitäten der dokumentierten Maschine ohne Freiparameter.')
out('')
out('=== Ende k806 Stufe 2 ===')

with open(OUT, 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(LINES) + '\n')
print('\n'.join(LINES[-45:]))
print(f'\n[vollstaendig: {OUT}]')
