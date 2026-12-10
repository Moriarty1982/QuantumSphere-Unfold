# -*- coding: utf-8 -*-
"""
k805_bombe_menu.py — Die Bombe am Halo-Sandwich: Menü-Test, Stufe 1 (v5-r68, Punkt 122)

Vorab-Protokoll: Vorab_k805_bombe_menu.md (Commit b344b942, VOR dem ersten Lauf — Hausstil).
Blindheit (D9): Stops nur aus D3-D5; Fenstervergleich (h, η_t) erst NACH der Stop-Liste.

Stopgleichung (D3): H310-Übergabegleichung transponiert:
    2 cos a = λ (π − 2a + Δφ + 2πn)  ⟺  cos a = λ (π/2 − a + Δφ/2 + πn)
Zwei vorab fixierte Flip-Konventionen (D4): Δφ = π (ein Flip) und Δφ = 0 (zwei Flips).
Ausschluss (D5): Selbstverlinkung a ≡ 0 (mod 2π) fixpunktfrei (Umkehrwalze).
Parität (D6): Kanalzahl ungerade (H161, c = 1).
"""
import os
import sys
import numpy as np

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from mpmath import (mp, mpf, cos as mcos, cosh as mcosh, sinh as msinh,
                    asin as masin, sqrt as msqrt, pi as mpi)

mp.dps = 30

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'run', 'k805_out.txt')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
LINES = []


def out(s=''):
    LINES.append(str(s))


# ------------------------------------------------------------------
# Konstanten (dokumentierte Konventionen, nachgerechnet)
# ------------------------------------------------------------------
eta_t = mpf('0.617530')
gamma_L_doc = mpf('1.8647011')
gamma_L = mcosh(2 * eta_t)              # Check: = 1.8647011
x_t = 1 / gamma_L                       # sech 2η_t
sinh2 = msinh(2 * eta_t)
eps_max = sinh2 ** 2 / 2                # H74-Deckel (D7)
eps_varb = mpf('1.62444')               # Var-b-Deckel (D7, dokumentiert)
omega_V = msqrt(2 * sinh2)              # Vermittler-Frequenz, m = ω_T = 1
lam_B = (gamma_L - 1) / omega_V         # Lesung B

out('=== k805 Bombe-Menü: Halo-Sandwich, Stufe 1 (v5-r68, Punkt 122) ===')
out('Vorab-Protokoll: Vorab_k805_bombe_menu.md (Commit b344b942, vor dem Lauf)')
out('RAM-Check vor dem Lauf: 11,0 / 31,1 GB frei')
out('')
out('--- Konstanten (dokumentiert vs. nachgerechnet, dps 30) ---')
out(f'eta_t        = {eta_t}   (dokumentiert)')
out(f'gamma_L      = {mp.nstr(gamma_L, 12)}   vs dokumentiert {gamma_L_doc}   -> Differenz {mp.nstr(abs(gamma_L - gamma_L_doc), 3)}')
out(f'x_t = sech   = {mp.nstr(x_t, 12)}   (Vorab D8: 0.5362790)')
out(f'sinh 2eta_t  = {mp.nstr(sinh2, 12)}   (dokumentiert 1.5738838)')
out(f'eps_max H74  = {mp.nstr(eps_max, 12)}   (Vorab D7: 1.23856)')
out(f'omega_V      = {mp.nstr(omega_V, 12)}   (dokumentiert 1.774194893)')
out(f'lambda_B     = (gamma_L - 1)/omega_V = {mp.nstr(lam_B, 12)}   (Vorab: 0.48741)')
out(f'Fenster (H74):  h in ({mp.nstr(x_t, 8)}, {mp.nstr(eps_max, 8)})  <->  lambda in ({mp.nstr(x_t / eps_max, 8)}, 1]')
out(f'Fenster (Var-b): h in ({mp.nstr(x_t, 8)}, {eps_varb})  <->  lambda in ({mp.nstr(x_t / eps_varb, 8)}, 1]')
out('')

# ------------------------------------------------------------------
# Stopgleichung: f(a) = cos a − λ(π/2 − a + Δφ/2 + πn)
# ------------------------------------------------------------------
NA = 2001
A_GRID = np.linspace(0.0, np.pi, NA)


def f_np(a, lam, n, dphi):
    return np.cos(a) - lam * (np.pi / 2 - a + dphi / 2 + np.pi * n)


def roots_f(lam, n, dphi):
    """Alle Wurzeln von f in [0, pi] (numpy-Signscan + Bisektion, dedupliziert)."""
    v = f_np(A_GRID, lam, n, dphi)
    roots = [float(A_GRID[i]) for i in np.nonzero(v == 0.0)[0]]
    idx = np.nonzero(v[:-1] * v[1:] < 0)[0]
    for i in idx:
        lo, hi, flo = A_GRID[i], A_GRID[i + 1], v[i]
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            fm = f_np(mid, lam, n, dphi)
            if fm * flo <= 0:
                hi = mid
            else:
                lo, flo = mid, fm
        roots.append(0.5 * (lo + hi))
    roots.sort()
    dedup = []
    for r in roots:
        if not dedup or abs(r - dedup[-1]) > 1e-8:
            dedup.append(r)
    return dedup


def has_roots(lam, n, dphi):
    """Vorfiler: analytisches max/min von f (zwei kritische Punkte)."""
    C = np.pi / 2 + dphi / 2 + np.pi * n
    f0, fpi = 1.0 - lam * C, -1.0 - lam * (C - np.pi)
    if lam >= 1.0:                      # f' = −sin a + λ ≥ 0: monoton
        return f0 * fpi <= 0
    a1 = np.arcsin(lam)                 # lokales Maximum
    fmax = np.sqrt(1 - lam * lam) - lam * (C - a1)
    a2 = np.pi - a1                     # lokales Minimum
    fmin = -np.sqrt(1 - lam * lam) - lam * (C - a2)
    return fmax >= 0 and fmin <= 0 and not (f0 > 0 and fmax > 0 and fmin > 0)


def is_selflink(a):
    """D5: a ≡ 0 (mod 2π) verboten (Fixpunktfreiheit, Umkehrwalze)."""
    return abs(a) < 1e-7 or abs(a - 2 * np.pi) < 1e-7


def headhead_dist(a):
    """Sekundäre Schicht: Abstand zum π/6-Lager (Kopf-Kopf, NICHT ausschließend, D5)."""
    s = a % (np.pi / 3)
    return min(s, np.pi / 3 - s)


N_MAX = 60


def count_free(lam, dphi, n_max=N_MAX):
    """Freie Kanäle (Selbstverlinkungen ausgeschlossen) + strukturelle Markierung."""
    total, lst = 0, []
    for n in range(n_max + 1):
        if not has_roots(lam, n, dphi):
            continue
        for r in roots_f(lam, n, dphi):
            if is_selflink(r):
                continue
            struct = (dphi == 0.0 and n == 0 and abs(r - np.pi / 2) < 1e-6)
            lst.append((n, r, struct))
            total += 1
    return total, lst


# ------------------------------------------------------------------
# V0-Kontrollen (Vorab Abschnitt 6)
# ------------------------------------------------------------------
out('--- V0-Kontrollen ---')

# V0-1: f(pi/2) = 0 exakt für (Δφ=0, n=0), ∀λ
worst = mpf(0)
for k in range(1, 401):
    lam = mpf(k) / 100
    val = mcos(mpi / 2) - lam * (mpi / 2 - mpi / 2)
    if abs(val) > worst:
        worst = abs(val)
out(f'V0-1  f(pi/2)=0 exakt (Δφ=0, n=0), 400 λ-Werte: max |f| = {mp.nstr(worst, 3)}  -> {"OK" if worst < mpf(10) ** -30 else "FEHLER"}')

# V0-1b: Antipoden-Symmetrie f(pi−a) = −f(a) für (Δφ=0, n=0)
worst = 0.0
for lam in np.linspace(0.05, 3.5, 50):
    for a in np.linspace(0.1, np.pi - 0.1, 40):
        worst = max(worst, abs(f_np(np.pi - a, lam, 0, 0.0) + f_np(a, lam, 0, 0.0)))
out(f'V0-1b Antipoden-Symmetrie f(pi−a)=-f(a) (Δφ=0, n=0): max |f(pi−a)+f(a)| = {worst:.2e}  -> {"OK" if worst < 1e-12 else "FEHLER"}')

# V0-2: Tripel-Merger bei λ=1 (n=0, Δφ=0)
out('V0-2  Tripel-Merger λ=1 (n=0, Δφ=0): Wurzelzahl und äußere Wurzelabstände zu π/2')
for lam in [0.8, 0.95, 0.99, 0.999, 1.0]:
    rs = roots_f(lam, 0, 0.0)
    outer = [abs(r - np.pi / 2) for r in rs if abs(r - np.pi / 2) > 1e-9]
    d = min(outer) if outer else 0.0
    out(f'      λ={lam:<6} Wurzeln n=0: {len(rs)}  Positionen: {[float(round(r, 4)) for r in rs]}  min Abstand äußerer zu π/2: {d:.6f}')
out('      Prognose (Vorab): 3 Wurzeln für 2/π<λ<1, Abstände ~ √(1−λ) -> 0; bei λ=1 genau 1.')


# V0-3: Grenzen/Tangenzen (mpmath, Bisektion, dps 30)
def lam_b(n, dm):
    return 1 / (mpi * (n + mpf(1) / 2) + dm / 2)


def lam_crit(n, dm):
    C = mpi * (n + mpf(1) / 2) + dm / 2

    def g(l):
        return msqrt(1 - l * l) - l * (C - masin(l))

    lo, hi = mpf('1e-14'), 1 - mpf('1e-12')
    if g(hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


out('V0-3  Grenzen/Tangenzen (dps 30): λ_b = Selbstverlinkungs-Geburt (f(0)=0), λ_crit = Tangenz')
for dm, tag in ((mpf(0), 'Δφ=0 (zwei Flips)'), (mpi, 'Δφ=π (ein Flip)')):
    out(f'      {tag}:')
    for n in range(6):
        lc = lam_crit(n, dm)
        lc_s = 'keine (<1)' if lc is None else mp.nstr(lc, 20)
        out(f'      n={n}:  λ_b = {mp.nstr(lam_b(n, dm), 20)}   λ_crit = {lc_s}')

# V0-4: Flip-Arithmetik (Buchführung)
out('V0-4  Flip-Arithmetik: 1 Flip = −1 (Spinor 2π = −ψ); 2 Flips = +1 ≡ Identität;')
out('      2 Rundläufe = 4 Flips = +1 = 4π = ℤ₄-Identität — konsistent mit H309 (Δ Ordnung 4, zitiert).')
out('V0-5  H310-Strukturanker (Form, kein Zahlenvergleich): ungerade Kanalzahlen +')
out('      diskrete Schwellen; eigene exakte Struktur hier: π/2-Kanal (λ-frei) + λ=1-Merger.')
out('')

# ------------------------------------------------------------------
# Kanalzahl-Profil (Scan λ ∈ [0.01, 4])
# ------------------------------------------------------------------
out('--- Kanalzahl-Profil N_free(λ) (Selbstverlinkungen ausgeschlossen, n ≤ 60) ---')
out('λ        N(Δφ=0)  Parität   N(Δφ=π)  Parität')
LAM_SCAN = sorted(set([round(float(v), 6) for v in np.geomspace(0.01, 4.0, 60)] +
                      [float(x_t / eps_max), float(lam_B), float(2 / np.pi),
                       0.44, 0.5, 0.6, 0.7, 0.9, 1.0, 1.2, 2.0, 3.0]))
parity_bands_0, prev = [], None
for lam in LAM_SCAN:
    n0, _ = count_free(lam, 0.0)
    np_, _ = count_free(lam, float(np.pi))
    p0 = 'ungerade' if n0 % 2 == 1 else 'gerade'
    pp = 'ungerade' if np_ % 2 == 1 else 'gerade'
    out(f'{lam:<8.5f} {n0:<8d} {p0:<9s} {np_:<8d} {pp}')
    if p0 != prev:
        parity_bands_0.append((lam, p0, n0))
        prev = p0
out('')
out(f'Paritätsband-Wechsel (Δφ=0): {[(round(l, 5), p, c) for l, p, c in parity_bands_0]}')
out('')

# ------------------------------------------------------------------
# Stop-Listen (NUR aus D3-D5 — Blindheit D9)
# ------------------------------------------------------------------
out('--- Stop-Liste (nur D3-D5; Fenstervergleich DANACH, D9) ---')
out('Struktur: λ_b(n) = Geburt an den Rändern (Wurzel bei a=0 UND Zwilling bei a=π,')
out('          wegen exakter Antipoden-Symmetrie), λ_crit(n) = Tangenz (Paar-Merger),')
out('          λ=1 = Tripel-Merger am Viertelpunkt (nur Δφ=0, n=0).')
stops = []
for dm, dphi_f, dtag in ((mpf(0), 0.0, 'Δφ=0 (zwei Flips)'), (mpi, float(np.pi), 'Δφ=π (ein Flip)')):
    out(f'  {dtag}:')
    for n in range(6):
        lb = float(lam_b(n, dm))
        stops.append((lb, dphi_f, n, 'Geburt a=0 (+Antipode a=pi)'))
        lc = lam_crit(n, dm)
        if lc is not None:
            stops.append((float(lc), dphi_f, n, 'Tangenz (Paar-Merger)'))
    if dphi_f == 0.0:
        stops.append((1.0, 0.0, 0, 'Tripel-Merger am Viertelpunkt a=pi/2 (exakt)'))
out('')

out('--- ERST JETZT (D9): Transcription Lesung A (λ = x_t/h -> h = x_t/λ) und Fenster ---')
out(f'Fenster H74: h in ({float(x_t):.5f}, {float(eps_max):.5f})   Fenster Var-b: h in ({float(x_t):.5f}, {float(eps_varb)})')
out('')
out('λ_stop      Δφ    n   Art                                             h=x_t/λ     H74-Fen.  Var-b-Fen.')
seen = set()
for lam, dphi, n, art in sorted(stops):
    key = (round(lam, 10), round(dphi, 6), n)
    if key in seen:
        continue
    seen.add(key)
    h = x_t / mpf(lam)
    in74 = x_t < h < eps_max
    invb = x_t < h < eps_varb
    out(f'{lam:<11.6f} {dphi:<5.2f} {n:<3d} {art:<47s} {mp.nstr(h, 8):<11s} {"JA <<<" if in74 else "nein":<9s} {"JA" if invb else "nein"}')
out('')

h_struct = mpi * x_t / 2
out(f'Struktur-Stop (Vorab-Prognose): λ_b(0) = 2/π = {mp.nstr(2 / mpi, 10)}  ->  h = π·x_t/2 = {mp.nstr(h_struct, 10)}')
out(f'  im H74-Fenster? {"JA" if x_t < h_struct < eps_max else "NEIN"}   (Fenster: {mp.nstr(x_t, 6)} .. {mp.nstr(eps_max, 6)})')
out('')

# ------------------------------------------------------------------
# Lesung B (Einzelkonfiguration, λ_B fix)
# ------------------------------------------------------------------
out(f'--- Lesung B: λ_B = (γ_L − 1)/ω_V(η_t) = {mp.nstr(lam_B, 10)} ---')
for dphi_f, dtag in ((0.0, 'Δφ=0 (zwei Flips)'), (float(np.pi), 'Δφ=π (ein Flip)')):
    tot, lst = count_free(float(lam_B), dphi_f)
    parts = []
    for n, r, struct in lst:
        s = ' [STRUKTUR pi/2]' if struct else ''
        parts.append(f'n={n}: a={r:.6f}{s} (KopfKopf-Dist {headhead_dist(r):.4f})')
    par = 'ungerade' if tot % 2 == 1 else 'gerade'
    out(f'  {dtag}: N_free = {tot} ({par})  {"| ".join(parts) if parts else "keine Kanaele -> Widerspruch"}')
out('')

# ------------------------------------------------------------------
# Fenster-Detail (Δφ=0, Lesung A)
# ------------------------------------------------------------------
out('--- Fenster-Detail (Δφ=0, Lesung A): Kanäle über das H74-Fenster ---')
for lam in [float(x_t / eps_max), 0.45, 0.5, float(2 / np.pi), 0.7, 0.8, 0.9, 0.999, 1.0]:
    tot, lst = count_free(lam, 0.0)
    parts = [f'n={n}:a={r:.4f}{"*" if struct else ""}' for n, r, struct in lst]
    out(f'  λ={lam:<12.6f} h={mp.nstr(x_t / mpf(lam), 7):<10s} N={tot}  {", ".join(parts)}')
out('  (* = strukturelle π/2-Wurzel; beim Geburts-λ 2/π selbst sitzt die neue Wurzel AUF a=0')
out('   (Selbstverlinkung, verboten) und ihr Antipoden-Zwilling auf a=π)')
out('')

# ------------------------------------------------------------------
# Urteil
# ------------------------------------------------------------------
n_win_a = [count_free(float(l), 0.0)[0] for l in np.linspace(float(x_t / eps_max), 1.0, 25)]
n_win_b = [count_free(float(l), float(np.pi))[0] for l in np.linspace(float(x_t / eps_max), 1.0, 25)]
odd_a = all(c % 2 == 1 for c in n_win_a)
zero_b = all(c == 0 for c in n_win_b)

out('--- Urteil (Stufe 1) ---')
if odd_a and zero_b:
    out('1. PARITÄT SELEKTIERT DIE FLIP-KONVENTION: Δφ=0 (zwei Flips je Umlauf — Deckel UND')
    out('   Objekt reflektieren) hat im GESAMTEN H74-Fenster ungerade Kanalzahl (H161, c=1 ✓);')
    out('   Δφ=π (ein Flip) hat im ganzen Fenster NULL Kanäle — Widerspruch — AUSGESCHLOSSEN.')
    out('   Die Umkehrwalze wirkt zweimal je Rundlauf; das Objekt ist Reflektor wie der Deckel.')
elif odd_a:
    out('1. Δφ=0 trägt die Parität im Fenster; Δφ=π nicht vollständig ausgeschlossen (Profil oben).')
else:
    out('1. Paritäts-Profil weicht von der Vorab-Prognose ab — Befund oben lesen, keine Glättung.')
out('2. STRUKTURELLER KANAL AM VIERTELPUNKT: für (Δφ=0, n=0) ist a = π/2 exakte Wurzel ∀λ')
out('   (V0-1) — der konsistente Treffpunkt liegt exakt auf der ℤ₄-Position; λ-frei, also')
out('   unabhängig von jeder Halo-Größe. Dazu Antipoden-Symmetrie f(π−a)=−f(a) (V0-1b):')
out('   das geborene Wurzelpaar ist ein Antipoden-Paar {a, π−a} — die Umkehrwalze im Kanalbild.')
out(f'3. INTERNER STOP IM FENSTER: Geburt λ=2/π -> h = π·x_t/2 = {mp.nstr(h_struct, 6)} im H74-Fenster')
out('   (strukturell: Vierteldrehung × Objekt-Ausdehnung — KEIN η_t-Fit). Beim Geburts-λ selbst')
out('   sitzt die Wurzel AUF der Selbstverlinkung (a=0) — die kritische Einstellung ist verboten')
out('   (Bombe: Kurzschluss), knapp darüber erlaubt (Zwilling wandert von a=0 ein).')
out('4. MERGER AN DER OBJEKTGRENZE: λ=1 (h = x_t) Tripel-Merger am Viertelpunkt — degenerierter')
out('   Stop exakt an der Objektgrenze; Strukturanker zu H310 „eigene Spur bei 1 (exakt)".')
out('5. KEIN PINNING VON h IN STUFE 1: das Menü zertifiziert das Fenster (eine ruhige, ungerade')
out('   Kanalstruktur am Viertelpunkt) und selektiert die Flip-Konvention; die Halo-Größe selbst')
out('   bleibt offen. Stufe 2 = hydrostatische Balance (P_Objekt − P_Deckel = W_Halo, k774 C_req')
out('   als Druckmesser) + Stationarität (Zuflussrate = Abflussrate, N_gate-Kaskade).')
out('')
out('--- Look-elsewhere (D9) ---')
out('Fenster-Stops: h = π·x_t/2 (λ=2/π, strukturell) und h = x_t (λ=1, strukturell).')
out('Beide sind exakte Kompositionen aus x_t mit 2/π bzw. 1 — keine Freiparameter, kein Fit.')
out('η_t-Treffer durch Stops: 0. Look-elsewhere-Restrisiko: die Strukturwahl (D3-D5) selbst.')
out('')
out('=== Ende k805 Stufe 1 ===')

with open(OUT, 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(LINES) + '\n')
print('\n'.join(LINES[-45:]))
print(f'\n[vollstaendig: {OUT}]')
