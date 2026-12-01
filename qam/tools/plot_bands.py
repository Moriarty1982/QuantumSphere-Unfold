"""HS bands on the sphere (H192/k400, figures k420): positions, figure 1 (bands) and figure 2 (deformation).

Exploration figures, not tests. The positions are recomputed from the k400 model
E = sum w_i w_j / sin^s theta_ij on rigid great circles; nothing is put in by hand.
Figure 2 adds a tension law that is set by hand (S1-S4 in the figure text).
"""

import itertools
import math

import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
from numpy.polynomial import legendre as L
from scipy.optimize import minimize

from qam.tools import plot_style as ps
from qam.tools.plot_export import Rendered
from qam.tools.plot_sphere import circle_pts, draw_band, draw_line, view_basis

NAMES = ps.BAND_NAMES
SYM = ps.BAND_SYMBOLS
DIM = np.array([float(d) for d in ps.BAND_DIMENSIONS])
COL = ps.BAND_COLOURS
INK, SOFT = ps.INK, ps.SOFT
VARIANTS = [('dim', 1), ('dim', 2), ('sqrt', 1), ('sqrt', 2)]
LMAX = 80


# --------------------------------------------------------------------------- positions (k400 model)
def unit(x):
    v = x.reshape(-1, 3)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def energy(x, w, s):
    v = unit(x)
    e = 0.0
    for i, j in itertools.combinations(range(len(v)), 2):
        c = abs(np.clip(v[i] @ v[j], -1, 1))
        e += w[i] * w[j] / max(math.sqrt(1 - c * c), 1e-9) ** s
    return e


def solve(w, s, rng, tries=300):
    best = None
    for _ in range(tries):
        r = minimize(energy, rng.standard_normal(15), args=(w, s), method='BFGS', options={'maxiter': 500})
        if best is None or r.fun < best.fun - 1e-9:
            best = r
    return unit(best.x)


def angles(v):
    return np.degrees(np.arccos(np.clip(np.abs(v @ v.T), 0, 1)))


def align(v):
    """S normal to z, O normal into the xz plane, reflection so that the H normal has y > 0."""
    ez = v[4]
    ex = v[3] - (v[3] @ ez) * ez
    ex /= np.linalg.norm(ex)
    ey = np.cross(ez, ex)
    u = v @ np.array([ex, ey, ez]).T
    u = u * np.where(u[:, 2:3] < 0, -1, 1)
    if u[2, 1] < 0:
        u[:, 1] *= -1
    return u


def solutions(tries=300, seed=11):
    """Aligned band normals for the four settings, in the order of VARIANTS, with one shared generator."""
    rng = np.random.default_rng(seed)
    return {(wl, s): align(solve(DIM if wl == 'dim' else np.sqrt(DIM), s, rng, tries)) for wl, s in VARIANTS}


def angle_lines(sols):
    lines = []
    for (wl, s), v in sols.items():
        M = angles(v)
        lines.append(f'{wl:5s} 1/sin^{s}: ' + '  '.join(f'{NAMES[i]}{NAMES[j]} {M[i, j]:.2f}'
                                                        for i, j in itertools.combinations(range(5), 2)))
    return lines


def angle_data(sols):
    return {f'{wl}/sin^{s}': {f'{NAMES[i]}{NAMES[j]}': round(float(angles(v)[i, j]), 2)
                               for i, j in itertools.combinations(range(5), 2)}
            for (wl, s), v in sols.items()}


# --------------------------------------------------------------------------- figure 1
TXT_SPHERE = {
    'de': dict(title='Fünf Bänder auf der Sphäre: die Stufen des HS-Turms (H192, k400)',
               sub=r'Lage aus der Minimierung von $E=\sum_{i<j} w_i w_j/\sin\theta_{ij}$, Gewicht $w$ = Dimension. Kein Winkel eingegeben.',
               robust='robust: bleibt bei allen vier Setzungen', gesetzt='läuft mit der Setzung (Gewicht, Gesetz)',
               ghost='dünne Linien: dieselben Bänder bei den drei anderen Setzungen',
               right='Winkel zwischen je zwei Bändern', xl='Winkel in Grad',
               leg_main='Gewicht = Dimension, 1/sin (gezeichnet)', leg_span='Spanne über vier Setzungen',
               okt='Oktant 90°', pre='vorab benannt', width='Bandbreite ~ log₂ Dimension (nur Darstellung)',
               foot=('Modell gesetzt: starre Großkreise auf einer gemeinsamen S², Gewicht 1, 2, 4, 8, 16, Abstoßung 1/sin. '
                     '\nHergeleitet: 𝕆 senkrecht zu 𝕊 (87,9° bis 89,5°). Angepasst: die kleinen Winkel, z. B. ℂ–ℍ 49° bis 59°.'),
               setz=['dim, 1/sin', 'dim, 1/sin²', '√dim, 1/sin', '√dim, 1/sin²'], dimlab='Dim.'),
    'en': dict(title='Five bands on the sphere: the levels of the HS tower (H192, k400)',
               sub=r'Positions from minimising $E=\sum_{i<j} w_i w_j/\sin\theta_{ij}$, weight $w$ = dimension. No angle put in.',
               robust='robust: holds for all four settings', gesetzt='moves with the setting (weight, law)',
               ghost='thin lines: the same bands for the three other settings',
               right='Angle between each pair of bands', xl='angle in degrees',
               leg_main='weight = dimension, 1/sin (drawn)', leg_span='range over four settings',
               okt='octant 90°', pre='named in advance', width='band width ~ log₂ dimension (display only)',
               foot=('Model set by hand: rigid great circles on one common S², weights 1, 2, 4, 8, 16, repulsion 1/sin. '
                     '\nDerived: 𝕆 perpendicular to 𝕊 (87.9° to 89.5°). Fitted: the small angles, e.g. ℂ–ℍ 49° to 59°.'),
               setz=['dim, 1/sin', 'dim, 1/sin²', '√dim, 1/sin', '√dim, 1/sin²'], dimlab='dim'),
}


def baender_sphaere(lang='de', tries=300):
    """Figure 1 of k420: five bands as great circles, positions from the H192 minimisation."""
    import matplotlib.pyplot as plt

    T = TXT_SPHERE[ps.check_language(lang)]
    sols = solutions(tries)
    log = angle_lines(sols)
    main_v = sols[('dim', 1)]
    Ms = np.array([angles(v) for v in sols.values()])

    fig = plt.figure(figsize=(15, 8.6))
    fig.patch.set_facecolor('white')
    ax = fig.add_axes([0.01, 0.09, 0.56, 0.79])
    ax.set_aspect('equal')
    ax.axis('off')
    B = view_basis(22, 38)
    ax.add_patch(Circle((0, 0), 1, fc=ps.SPHERE_FILL, ec=INK, lw=1.6, zorder=1))
    for (wl, s), v in sols.items():
        if (wl, s) == ('dim', 1):
            continue
        for i in range(5):
            draw_line(ax, v[i], COL[i], B, lw=0.9, alpha=0.55)
    hw = np.radians(1.2 + 0.75 * np.log2(DIM))
    for i in np.argsort(-DIM):
        draw_band(ax, main_v[i], hw[i], COL[i], B, z0=2)
    r, up, d = B
    lab = {0: (-1.30, 0.62), 1: (-1.32, 0.25), 2: (-1.30, -0.62), 3: (1.18, 0.86), 4: (1.20, -0.42)}
    for i in range(5):
        p = circle_pts(main_v[i])
        f = (p @ d) > 0.25
        q = p[f]
        xy = np.c_[q @ r, q @ up]
        k = np.argmin(np.hypot(xy[:, 0] - lab[i][0], xy[:, 1] - lab[i][1]))
        ax.annotate(f"{SYM[i]}  {T['dimlab']} {int(DIM[i])}", xy=xy[k], xytext=lab[i], color=COL[i], fontsize=17,
                    fontweight='bold', ha='center', va='center',
                    arrowprops=dict(arrowstyle='-', color=COL[i], lw=1.2), zorder=20)
    ax.set_xlim(-1.6, 1.5)
    ax.set_ylim(-1.22, 1.12)
    ax.text(-1.58, -1.02, T['ghost'] + '\n' + T['width'], fontsize=10.5, color=INK, va='top')

    bx = fig.add_axes([0.63, 0.27, 0.35, 0.57])
    pairs = list(itertools.combinations(range(5), 2))
    order = sorted(pairs, key=lambda p: -Ms[0][p])
    for y, (i, j) in enumerate(order[::-1]):
        vals = Ms[:, i, j]
        rob = vals.max() - vals.min() < 3
        bx.plot([vals.min(), vals.max()], [y, y], color=INK if rob else ps.RED, lw=7, alpha=0.30, solid_capstyle='round')
        bx.plot(vals[1:], [y] * 3, '|', color=INK, ms=9, mew=1.0, alpha=0.7)
        bx.plot(vals[0], y, 'o', color=INK, ms=7, zorder=5)
        pre = '  ◄ ' + T['pre'] if {NAMES[i], NAMES[j]} in ({'O', 'S'}, {'C', 'H'}) else ''
        bx.text(vals.max() + 1.2, y, ps.decimal(lang, f'{vals[0]:.1f}°') + pre, va='center', fontsize=10, color=INK)
        bx.text(27.5, y, SYM[i], color=COL[i], fontsize=15, ha='right', va='center')
        bx.text(28.3, y, '–', ha='center', va='center', fontsize=11)
        bx.text(29.2, y, SYM[j], color=COL[j], fontsize=15, ha='left', va='center')
    bx.axvline(90, color=SOFT, lw=1, ls=':')
    bx.text(90, 9.75, T['okt'], ha='center', va='bottom', fontsize=9.5, color=INK)
    bx.set_xlim(32, 118)
    bx.set_ylim(-0.7, 10.2)
    bx.set_yticks([])
    bx.set_xticks([40, 50, 60, 70, 80, 90])
    for sp in ('left', 'right', 'top'):
        bx.spines[sp].set_visible(False)
    bx.set_xlabel(T['xl'], fontsize=11)
    bx.set_title(T['right'], fontsize=13, fontweight='bold', loc='left', pad=18)
    h = [Line2D([], [], marker='o', color=INK, ls='', ms=7, label=T['leg_main']),
         Line2D([], [], marker='|', color=INK, ls='', ms=9, label=', '.join(T['setz'][1:])),
         Line2D([], [], color=INK, lw=7, alpha=0.30, label=T['robust'] + ' (< 3°)'),
         Line2D([], [], color=ps.RED, lw=7, alpha=0.30, label=T['gesetzt'])]
    bx.legend(handles=h, loc='upper center', bbox_to_anchor=(0.42, -0.13), fontsize=9.5, frameon=False, ncol=1)
    fig.text(0.02, 0.955, T['title'], fontsize=19, fontweight='bold', color='black')
    fig.text(0.02, 0.915, T['sub'], fontsize=12, color=INK)
    fig.text(0.02, 0.018, T['foot'], fontsize=10, color=INK)
    return Rendered(fig, {'angles_deg': angle_data(sols), 'view': {'elev': 22, 'azim': 38}},
                    {'dpi': 170}, log, tolerance=0.011)


# --------------------------------------------------------------------------- figure 2
def green(c, m2, lmin=2):
    co = np.zeros(LMAX + 1)
    for l in range(lmin, LMAX + 1, 2):
        co[l] = (2 * l + 1) / 2 * L.legval(0.0, [0] * l + [1]) / (l * (l + 1) + m2)
    return L.legval(c, co), co


def field(x, V, w, m2):
    return sum(w[i] * green(np.clip(x @ V[i], -1, 1), m2)[0] for i in range(5))


TXT_DEFORM = {
    'de': dict(title='Die Sphäre unter den fünf Bändern: Erkundung mit gesetztem Spannungsgesetz',
               sub='Auf der runden Sphäre sind alle fünf Großkreise schon gleichzeitig maximal lang (k399). Eine Verformung entsteht erst mit einem gesetzten Zug je Band.',
               A='A  Verformte Sphäre, Blick wie in Grafik 1', B='B  Blick von oben auf den Pol von $\\mathbb{S}$', C='C  Schnitte gegen den Kreis',
               cutS='entlang Band $\\mathbb{S}$', cutO='entlang Band $\\mathbb{O}$', cutP='senkrecht zu beiden', ref='runde Sphäre',
               cb='Auslenkung nach außen / innen',
               setz=('Gesetzt (nicht hergeleitet):\n'
                     'S1  Jedes Band will möglichst lang sein, Zug nach außen ~ Gewicht = Dimension.\n'
                     'S2  Die Sphäre ist eine elastische Haut mit festem Volumen (Steifigkeit $m^2$ = {m2:g}).\n'
                     'S3  Die Bänder bleiben auf den Lagen aus H192 (keine Rückwirkung).\n'
                     'S4  Die Stärke der Kopplung ist frei: gezeichnet mit größter Auslenkung {amp:.0f} %.'),
               res='Form bei dieser Steifigkeit:  {res}.\nGrößte Beule immer an der Kreuzung von $\\mathbb{{O}}$ und $\\mathbb{{S}}$; Verhältnis Delle zu Beule −0,26 bis −0,38 für $m^2$ = 20 bis 2.'),
    'en': dict(title='The sphere under the five bands: exploration with a tension law set by hand',
               sub='On the round sphere all five great circles already have maximal length at once (k399). A deformation only arises once a pull per band is set.',
               A='A  Deformed sphere, view as in figure 1', B='B  View from above onto the pole of $\\mathbb{S}$', C='C  Sections against the circle',
               cutS='along band $\\mathbb{S}$', cutO='along band $\\mathbb{O}$', cutP='perpendicular to both', ref='round sphere',
               cb='displacement outward / inward',
               setz=('Set by hand (not derived):\n'
                     'S1  Each band wants maximal length, outward pull ~ weight = dimension.\n'
                     'S2  The sphere is an elastic skin with fixed volume (stiffness $m^2$ = {m2:g}).\n'
                     'S3  The bands stay at their H192 positions (no back-reaction).\n'
                     'S4  The coupling strength is free: drawn with largest displacement {amp:.0f} %.'),
               res='Shape at this stiffness:  {res}.\nHighest bulge always at the crossing of $\\mathbb{{O}}$ and $\\mathbb{{S}}$; ratio dent to bulge −0.26 to −0.38 for $m^2$ = 20 to 2.'),
}


def render_deformed(ax, V, w, m2, scale, B, hw, nth=320, nph=640):
    import matplotlib.pyplot as plt

    r, up, d = B
    th = np.linspace(0, np.pi, nth + 1)
    ph = np.linspace(0, 2 * np.pi, nph + 1)
    TH, PH = np.meshgrid(th, ph, indexing='ij')
    X = np.stack([np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)], -1)
    U = field(X.reshape(-1, 3), V, w, m2).reshape(TH.shape) * scale
    P = X * (1 + U)[..., None]
    q = np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]], 2).reshape(-1, 4, 3)
    xc = np.stack([X[:-1, :-1], X[1:, :-1], X[1:, 1:], X[:-1, 1:]], 2).reshape(-1, 4, 3).mean(1)
    xc /= np.linalg.norm(xc, axis=1, keepdims=True)
    uc = np.stack([U[:-1, :-1], U[1:, :-1], U[1:, 1:], U[:-1, 1:]], 2).reshape(-1, 4).mean(1)
    nrm = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1])
    nn = np.linalg.norm(nrm, axis=1)
    ok = nn > 1e-12
    nrm[ok] /= nn[ok][:, None]
    nrm[~ok] = xc[~ok]
    nrm *= np.sign(np.einsum('ij,ij->i', nrm, xc))[:, None]
    um = np.abs(U).max()
    cm = plt.get_cmap('RdBu_r')
    col = cm(0.5 + 0.38 * uc / um)[:, :3]
    for i in np.argsort(w):
        m = np.abs(xc @ V[i]) < math.sin(hw[i])
        col[m] = to_rgb(COL[i])
    light = np.array([-0.35, 0.45, 0.82])
    light = light[0] * r + light[1] * up + light[2] * d
    light /= np.linalg.norm(light)
    sh = 0.50 + 0.50 * np.clip(nrm @ light, 0, 1)
    col = np.clip(col * sh[:, None], 0, 1)
    depth = q.mean(1) @ d
    vis = (nrm @ d) > 0
    idx = np.argsort(depth[vis])
    xy = np.stack([q[vis] @ r, q[vis] @ up], -1)[idx]
    ax.add_collection(PolyCollection(xy, facecolors=col[vis][idx], edgecolors=col[vis][idx], linewidths=0.25,
                                     antialiaseds=False, rasterized=True))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color='#555555', lw=0.9, ls=(0, (4, 3)), zorder=5)
    ax.set_aspect('equal')
    ax.axis('off')
    lim = 1 + um + 0.06
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    return um


def baender_verformung(lang='de', amp=0.28, m2=6.0, tries=300):
    """Figure 2 of k420 (exploration): deformation of the sphere under a tension law set by hand."""
    import matplotlib.pyplot as plt

    T = TXT_DEFORM[ps.check_language(lang)]
    rng = np.random.default_rng(11)
    V = align(solve(DIM, 1, rng, tries))
    w = DIM
    log, shape = [], {}
    g = np.random.default_rng(1).standard_normal((200000, 3))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    for stiffness in (2.0, m2, 20.0):
        u = field(g, V, w, stiffness)
        imax, imin = u.argmax(), u.argmin()
        co = green(0.0, stiffness)[1]
        pw = {}
        for l in range(2, 9, 2):
            c1 = np.zeros(LMAX + 1)
            c1[l] = co[l]
            ul = sum(w[i] * L.legval(np.clip(g @ V[i], -1, 1), c1) for i in range(5))
            pw[l] = (ul ** 2).mean()
        tot = (u ** 2).mean()
        log.append(f'm2 = {stiffness:5.1f}: max bei {np.round(g[imax], 2)} (u = {u[imax]:+.3f}), min bei {np.round(g[imin], 2)} (u = {u[imin]:+.3f}), '
                   f'min/max = {u[imin] / u[imax]:+.3f}; Anteil l=2: {pw[2] / tot:.3f}, l=4: {pw[4] / tot:.3f}, l=6: {pw[6] / tot:.3f}; Mittel {u.mean():+.4f}')
        shape[f'{stiffness:g}'] = {'u_max': round(float(u[imax]), 3), 'u_min': round(float(u[imin]), 3),
                                   'ratio': round(float(u[imin] / u[imax]), 3),
                                   'l2': round(float(pw[2] / tot), 3), 'l4': round(float(pw[4] / tot), 3)}
        if stiffness == m2:
            U0 = u
    scale = amp / np.abs(U0).max()
    imax, imin = U0.argmax(), U0.argmin()
    ex, ey, ez = np.eye(3)
    ax_vals = {k: field(np.array([v]), V, w, m2)[0] * scale for k, v in (('x', ex), ('y', ey), ('z', ez))}
    log.append('Auslenkung auf den Achsen (x = Pol von O, y = Kreuzung O/S, z = Pol von S): '
               + str({k: round(float(v), 3) for k, v in ax_vals.items()}))

    fig = plt.figure(figsize=(16, 9.2))
    fig.patch.set_facecolor('white')
    hw = np.radians(1.2 + 0.75 * np.log2(DIM))
    axA = fig.add_axes([0.005, 0.20, 0.40, 0.66])
    render_deformed(axA, V, w, m2, scale, view_basis(22, 38), hw)
    axB = fig.add_axes([0.385, 0.24, 0.31, 0.58])
    render_deformed(axB, V, w, m2, scale, view_basis(89.9, 38), hw)
    axC = fig.add_axes([0.715, 0.24, 0.27, 0.58])
    t = np.linspace(0, 2 * np.pi, 721)
    axC.plot(np.cos(t), np.sin(t), color='#555555', lw=1.0, ls=(0, (4, 3)), label=T['ref'])
    for (e1, e2), c, lab in (((ex, ey), COL[4], T['cutS']), ((ey, ez), COL[3], T['cutO']), ((ex, ez), INK, T['cutP'])):
        pts = np.outer(np.cos(t), e1) + np.outer(np.sin(t), e2)
        rr = 1 + field(pts, V, w, m2) * scale
        axC.plot(rr * np.cos(t), rr * np.sin(t), color=c, lw=2.2, label=lab)
    axC.set_aspect('equal')
    axC.axis('off')
    axC.set_xlim(-1.45, 1.45)
    axC.set_ylim(-1.45, 1.45)
    axC.legend(loc='upper center', bbox_to_anchor=(0.5, 0.0), frameon=False, fontsize=10.5, ncol=2)
    for ax_, k in ((axA, 'A'), (axB, 'B'), (axC, 'C')):
        fig.text(ax_.get_position().x0 + 0.012, 0.865, T[k], fontsize=13, fontweight='bold')
    fig.text(0.02, 0.955, T['title'], fontsize=19, fontweight='bold')
    fig.text(0.02, 0.918, T['sub'], fontsize=11.5, color=INK)
    fig.text(0.02, 0.035, T['setz'].format(m2=m2, amp=100 * amp), fontsize=10.5, color=INK, va='bottom', linespacing=1.45)
    if lang == 'de':
        res = ps.decimal(lang, f'größte Beule {100 * U0[imax] * scale:+.0f} %, tiefste Delle {100 * U0[imin] * scale:+.0f} %')
    else:
        res = f'highest bulge {100 * U0[imax] * scale:+.0f} %, deepest dent {100 * U0[imin] * scale:+.0f} %'
    fig.text(0.50, 0.035, T['res'].format(res=res), fontsize=10.5, color=INK, va='bottom')
    data = {'shape': shape, 'axes': {k: round(float(v), 3) for k, v in ax_vals.items()},
            'amp': amp, 'm2': m2}
    return Rendered(fig, data, {'dpi': 160}, log, tolerance=0.0011)
