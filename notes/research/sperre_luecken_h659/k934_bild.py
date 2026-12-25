# Bild zu H659 / k934: Ausnahmelösung für s = +1 (q = 5/3) in zwei Fällen (n3 und n16, je Datensatz 1). Aufruf: python k934_bild.py
import os, sys
sys.dont_write_bytecode = True
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import k934_sperre_luecken as K

XMAX, EPS = 0.012, 1e-7                                          # eps = 1e-7: an |x| = 0,01 auskonvergiert (k934_out.txt, N4)
K.k929.build_d()
_, jobs = K.faelle()
faelle = [j for j in jobs if j[3]['k'] == 1]                     # n3 und n16, Datensatz 1

plt.rcParams.update({'font.size': 8, 'axes.titlesize': 8.5, 'legend.fontsize': 7, 'xtick.labelsize': 7, 'ytick.labelsize': 7})
fig = plt.figure(figsize=(7.2, 7.0), layout='constrained')
gs = fig.add_gridspec(3, 2, height_ratios=[1, 1, 0.9])
ax_s = fig.add_subplot(gs[2, :])
stil = [dict(color='C0', ls='-'), dict(color='C3', ls='--')]
for i, (var, M, C, d) in enumerate(faelle):
    sy = K.k929.Sys(M, C, 5/3)
    xs, J, p, s = [], [], [], []
    for vz in (-1, 1):
        betr = np.linspace(2*EPS, XMAX, 600)
        out, res = K.cR(sy, K.start(sy, d, vz*EPS), vz*EPS, vz*betr, wall=200.0)
        n = int(res[4]); print(var, vz, n, 'von', len(betr), 'Punkten erreicht')
        X = vz*betr[:n]; Z = [K.zust(sy, y) for y in out[:n]]
        teil = [X, [sy.J(z[0]) for z in Z], [abs(x)**3*np.linalg.norm(z[3]) for x, z in zip(X, Z)], [z[2] for z in Z]]
        if vz < 0: teil = [np.asarray(t)[::-1] for t in teil]
        for ziel, t in zip((xs, J, p, s), teil): ziel.extend(t)
    xs = np.asarray(xs); tt = xs**3
    name = f"Fall {var}/{d['k']}"
    for zeile, (werte, titel, ylab) in enumerate(((J, 'Vorzeichenwechsel von J bei T', 'J'),
                                                  (p, 'p = ‖P‖ wird bei T null', 'p = ‖P‖$_F$'))):
        ax = fig.add_subplot(gs[zeile, i])
        ax.plot(tt, werte, **stil[i])
        ax.axvline(0, color='0.5', lw=0.6, ls=':')
        if zeile == 0: ax.axhline(0, color='0.5', lw=0.6, ls=':')
        ax.set_title(f"{name}: {titel}")
        ax.set_xlabel('t − T'); ax.set_ylabel(ylab)
        ax.ticklabel_format(axis='both', style='sci', scilimits=(-2, 2), useMathText=True)
        ax.xaxis.get_offset_text().set_fontsize(7); ax.yaxis.get_offset_text().set_fontsize(7)
    ax_s.plot(xs, s, label=f"{name}: s", lw=1.4, **stil[i])
    ax_s.axhline(d['jT']/K.T, color=stil[i]['color'], ls=':' if i == 0 else '-.', lw=1.0, label=f"{name}: j$_T$/T = {d['jT']/K.T:.3f}")
ax_s.axhline(0, color='black', lw=0.8)
ax_s.axvline(0, color='0.5', lw=0.6, ls=':')
ax_s.set_title('s = σ/(t − T) bleibt bei x = 0 endlich und ungleich null')
ax_s.set_xlabel('x, mit t − T = x³'); ax_s.set_ylabel('s')
ax_s.legend(loc='upper center', bbox_to_anchor=(0.5, -0.27), ncol=2, frameon=False)
fig.savefig(os.path.join(HERE, 'k934_bild.png'), dpi=400)
