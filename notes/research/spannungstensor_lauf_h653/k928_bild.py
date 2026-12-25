"""Bild zu H653/k928. Links: J(t)/J0 in (lambda_H, mu) = (1/2, 1), s = -1 (durchgezogen) gegen s = 0 (H652, gestrichelt),
an drei Starts. Rechts: min J/J0 in (1/2, 1) für s = -1, 0, +1 über alle 137 Starts.
Aufruf: python3 k928_bild.py   (liest k928_daten.json und ../kompensator_kinetik_h652/k927_daten.json, schreibt k928_bild.png)"""
import json, os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'k928_daten.json')))
K = json.load(open(os.path.join(os.path.dirname(HERE), 'kompensator_kinetik_h652', 'k927_daten.json')))
TS = np.array(D['TS'])
S = {-1: D['laeufe']['s = -1, (0.5, 1)'], 0: K['laeufe']['(0.5, 1)'], 1: D['laeufe']['s = +1, (0.5, 1)']}
sel = [i for i in D['five'] if S[-1][i]['end'] == 0 and S[0][i]['end'] == 0][:3]

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 5.2), gridspec_kw=dict(width_ratios=[1.25, 1]))
for c, i in zip(['#1b6ca8', '#d1495b', '#3c8d5a'], sel):
    for s, ls in ((-1, '-'), (0, '--')):
        a.plot(TS, np.array(S[s][i]['Jg'], float)/S[s][i]['J0'], color=c, lw=1.2, ls=ls, label=f'Start {i}, s = {s}')
a.set_xscale('log'); a.set_xticks([0.5, 1, 2, 4, 8], ['0,5', '1', '2', '4', '8']); a.minorticks_off()
a.set_xlabel('t (Werte an 131 Stützstellen)'); a.set_ylabel(r'$J(t)/J_0$')
a.set_title(r'$(\lambda_H,\mu)=(1/2,\,1)$, drei Starts', fontsize=10)
a.set_ylim(bottom=0); a.legend(fontsize=7, frameon=False, ncol=3, loc='upper center', bbox_to_anchor=(0.5, -0.14))

rng = np.random.default_rng(0)
for n, s in enumerate((-1, 0, 1)):
    for end, mk, col, lab in ((True, 'o', '#1b6ca8', 'bis t = 8 gerechnet'), (False, 'x', '#c1703a', 'vorher abgebrochen')):
        y = [r['minJ']/r['J0'] for r in S[s] if (r['end'] == 0) == end]
        b.scatter(n + rng.uniform(-0.25, 0.25, len(y)), y, s=10, marker=mk, lw=0.7, alpha=0.7, color=col, label=lab if n == 0 else None)
    med = np.median([r['minJ']/r['J0'] for r in S[s]])
    b.plot([n - 0.32, n + 0.32], [med, med], color='black', lw=1.6, label='Median' if n == 0 else None)
b.set_xticks(range(3), ['s = −1\n(kovariant fest)', 's = 0\n(Rahmen, H652)', 's = +1\n(kontravariant fest)'], fontsize=8)
b.set_ylabel(r'min $J/J_0$ über die gerechneten Zeiten'); b.set_ylim(0, 1.08)
b.set_title('alle 137 Starts, (1/2, 1)', fontsize=10); b.legend(fontsize=7, frameon=False, loc='lower right')
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'k928_bild.png'), dpi=180)
print('Starts links:', sel)
