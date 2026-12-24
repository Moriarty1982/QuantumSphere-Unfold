# Bild zu H646: k921_daten.json -> k921_startwert.png (keine neue Rechnung)
import os, json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, 'k921_daten.json')))
groups = [('S', 'S\n$f=t$', '#2a6f97'), ('tau2', 'S\n' + r'$\tau=2$', '#2a6f97'), ('tau4', 'S\n' + r'$\tau=4$', '#2a6f97'),
          ('tau16', 'S\n' + r'$\tau=16$', '#2a6f97'), ('fest', 'S\n' + r'$f=t_0$', '#2a6f97'),
          ('Ua', r'$U_a$' + '\n$f=t$', '#c1121f'), ('UH', r'$U_H$' + '\n$f=t$', '#e07a1f')]
n = [len(D[k]) for k, _, _ in groups]
u = [sum(r['under'] for r in D[k]) for k, _, _ in groups]
plt.rcParams.update({'font.size': 8.5, 'axes.titlesize': 9})
fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.4), constrained_layout=True)
x = np.arange(len(groups))
p = [100 * i / j for i, j in zip(u, n)]
a.bar(x, p, color=[c for _, _, c in groups], width=0.65)
for k in x:
    a.text(k, p[k] + 2, f'{u[k]}/{n[k]}', ha='center', va='bottom', fontsize=6.8)
a.set_xticks(x, [l for _, l, _ in groups], fontsize=7.5)
a.set_ylim(0, 115)
a.set_ylabel(r'runs with $J$ below $J(t_0)$ (%)')
a.set_title('Share of runs that undercut the start value')
q = {k: np.array([r['Jmin'] / r['J0'] for r in D[k] if r['Jmin'] is not None]) for k in ('S', 'Ua')}
lo, hi = -2.0, 1.0
bins = np.linspace(lo, hi, 46)
for k, lab, c in (('S', 'S (selected starts)', '#2a6f97'), ('Ua', r'$U_a$ (not selected)', '#c1121f')):
    v = np.log10(q[k])
    w = np.ones(len(v)) / len(q[k]) * 100
    b.hist(np.clip(v, lo, hi), bins=bins, weights=w, color=c, alpha=0.6, label=f'{lab}, {len(v)} runs')
b.axvline(0, color='black', lw=0.9, ls='--')
b.set_xticks([-2, -1, 0, 1], [r'$\leq 0.01$', '0.1', '1', '10'])
b.set_xlabel(r'smallest later $J/J(t_0)$ per run, $f=t$')
b.set_ylabel('share of runs in group (%)')
b.set_title('Where the later minimum lies')
b.legend(fontsize=7, loc='upper left', frameon=False)
fig.savefig(os.path.join(H, 'k921_startwert.png'), dpi=220)
print(dict(zip([k for k, _, _ in groups], zip(u, n))))
print({k: (int((v < 1 - 1e-6).sum()), float(v.min()), len(v), int((v < 0.01).sum())) for k, v in q.items()})
