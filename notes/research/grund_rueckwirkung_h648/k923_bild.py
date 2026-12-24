# H648 / k923: Bild zu den Läufen. Liest k923_daten.json, schreibt k923_bild.png (Beschriftung englisch).
# Solid: the 146 preregistered starts (seed 648). Dashed: 20 extra control starts with J0 > 0.1 (not part of the criteria).
# A curve is drawn only while at least half of the runs of that member are still alive.
import os, json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'k923_daten.json')))
t = np.array(D['TS']); t0 = t[0]
arr = lambda v: np.array([np.nan if x is None else x for x in v], float)
series = [('S_w1', 'W(1) (declared action)', 'k', '-'), ('S_w2', 'W(2)', 'C1', '-'), ('S_whalf', 'W(1/2)', 'C2', '-'),
          ('S_Z', 'Z (time constraint only)', 'C4', '-'), ('S_wm1', 'W(-1)', 'C0', '-'),
          ('G_wm1', 'W(-1), controls', 'C0', '--'), ('G_wmhalf', 'W(-1/2), controls', 'C3', '--')]
plt.rcParams.update({'font.size': 8})
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 4.0))
for key, lab, col, ls in series:
    B = D['bild'][key]
    J, lo, hi, a = (arr(B[k]) for k in ('J50', 'J10', 'J90', 'a50'))
    ax.fill_between(t, lo, hi, color=col, alpha=0.15, lw=0)
    ax.plot(t, J, color=col, ls=ls, lw=1.3, label=lab)
    bx.plot(t, a, color=col, ls=ls, lw=1.3)
    for y, x_ax in ((J, ax), (a, bx)):
        ok = np.nonzero(np.isfinite(y))[0]
        if ok.size and ok[-1] < len(t) - 1: x_ax.plot(t[ok[-1]], y[ok[-1]], 'o', color=col, ms=3.5)
r1, = bx.plot(t, (t/t0)**(-1/3), color='0.55', ls=':', lw=1.1, label=r'reference $t^{-1/3}$')
r2, = bx.plot(t, (t/t0)**(2/3), color='0.55', ls='-.', lw=1.1, label=r'reference $t^{2/3}$')
for x in (ax, bx):
    x.set_xscale('log'); x.set_yscale('log'); x.set_xlabel('t'); x.set_xlim(t0, 32)
    x.set_xticks([0.5, 1, 2, 4, 8, 16, 32]); x.set_xticklabels(['0.5', '1', '2', '4', '8', '16', '32']); x.minorticks_off()
    x.tick_params(labelsize=7.5); x.grid(alpha=0.25)
ax.set_ylabel('J(t)  (median, 10-90 % band)')
bx.set_ylabel(r'$a(t)/a(t_0)$  (median), $a^{3w}=J/t$')
bx.set_yticks([0.25, 0.5, 1, 2, 4, 8, 16]); bx.set_yticklabels(['0.25', '0.5', '1', '2', '4', '8', '16'])
h, l = ax.get_legend_handles_labels()
fig.legend(h + [r1, r2], l + [r1.get_label(), r2.get_label()], loc='lower center', ncol=3, frameon=False, fontsize=7.5)
fig.text(0.5, 0.165, 'solid: 146 preregistered starts; dashed: 20 control starts with J0 > 0.1; dot: fewer than half of the runs reach beyond it',
         ha='center', fontsize=7)
fig.tight_layout(rect=(0, 0.2, 1, 1))
fig.savefig(os.path.join(HERE, 'k923_bild.png'), dpi=200)
