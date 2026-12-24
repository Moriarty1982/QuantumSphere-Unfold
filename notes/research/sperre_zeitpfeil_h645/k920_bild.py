# Bild zu H645: k920_daten.json -> k920_sperre.png (keine neue Rechnung)
import os, json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(H, 'k920_daten.json')))['b']
ts = [p['t'] for p in B[0]['pts']]
L = np.array([[p['L'] for p in r['pts']] for r in B])
bd = np.array([[p['bound'] for p in r['pts']] for r in B])
plt.rcParams.update({'font.size': 8.5, 'axes.titlesize': 9})
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.3), constrained_layout=True)
x = np.arange(len(ts))
rng = np.random.default_rng(0)
for k in x:
    a.plot(k + rng.uniform(-0.16, 0.16, len(B)), L[:, k], '.', ms=3, color='#2a6f97', alpha=0.45, mew=0)
a.boxplot(L, positions=x, widths=0.5, showfliers=False, medianprops=dict(color='#c1121f', lw=1.4),
          boxprops=dict(lw=0.8), whiskerprops=dict(lw=0.8), capprops=dict(lw=0.8))
a.axhline(0, color='black', lw=0.8, ls='--')
a.set_xticks(x, [f'{t:g}' for t in ts])
a.set_xlabel('time t')
a.set_ylabel(r'$\ln\,J(t)/J(t_0)$')
a.set_title(f'Seed 645, {len(B)} runs')
cols = plt.cm.viridis(np.linspace(0, 0.85, len(ts)))
for k, t in enumerate(ts):
    b.loglog(bd[:, k], np.maximum(np.abs(L[:, k]), 1e-16), '.', ms=3.5, color=cols[k], mew=0, label=f't = {t:g}')
lo = max(np.abs(L).min() * 0.5, 1e-5); hi = bd.max() * 2
b.plot([lo, hi], [lo, hi], color='black', lw=0.8, ls='--', label='equality')
b.set_xlim(bd.min() * 0.5, hi); b.set_ylim(lo, hi)
b.set_xlabel(r'bound $\lambda\kappa B(t)$')
b.set_ylabel(r'$|\ln J(t)-\ln J(t_0)|$')
b.set_title('Every run lies below the bound')
b.legend(fontsize=7, ncol=2, loc='upper left', frameon=False)
fig.savefig(os.path.join(H, 'k920_sperre.png'), dpi=220)
print('min |L|', np.abs(L).min(), 'max |L|/bound', (np.abs(L) / bd).max(), 'bound range', bd.min(), bd.max())
