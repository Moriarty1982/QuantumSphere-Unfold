"""Bild zu H652/k927. Links: J(t) in (lambda_H, mu) = (1/2, 1) gegen die H650-Loesung (hier neu exakt integriert).
Rechts: min J/J0 je Konfiguration (alle Laeufe, auch nicht fertige bis zu ihrem Ende).
Aufruf: python3 k927_bild.py   (liest k927_daten.json, schreibt k927_bild.png)"""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import k927_kompensator_kinetik as k

D = json.load(open(os.path.join(HERE, 'k927_daten.json')))
TS = np.array(D['TS'])
U, cd, m0, same = k.aufbau(); assert same
k.init(k.build(), cd, m0, U)
runs = {r['i']: r for r in D['laeufe']['(0.5, 1)']}
sel = [i for i in D['five'] if runs[i]['end'] == 0][:3]
assert sel

fig, (a, b) = plt.subplots(1, 2, figsize=(7, 4.5), gridspec_kw=dict(width_ratios=[1.15, 1]))
col = ['#1b6ca8', '#d1495b', '#3c8d5a']
for c, i in zip(col, sel):
    h = k.lauf(dict(i=i, mode=1, c=1.0, rtol=1e-9, wall=60.0))
    a.plot(TS, np.array(runs[i]['Jg'], float), color=c, lw=1.2, label=f'start {i}: kinetic H')
    a.plot(TS, np.array(h['Jg'], float), color=c, lw=1.2, ls='--', label=f'start {i}: H eliminated (H650)')
a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel("t (values at 131 sample times)"); a.set_ylabel(r'$J = \mathrm{tr}\,u^\dagger C u$')
a.set_title(r'$(\lambda_H,\mu)=(1/2,\,1)$', fontsize=10)
a.set_xticks([0.5, 1, 2, 4, 8], ['0.5', '1', '2', '4', '8']); a.minorticks_off()
yl = a.get_ylim(); a.set_ylim(0.0012, 0.03); a.legend(fontsize=6, frameon=False, loc='lower left')
a.set_yticks([0.003, 0.01, 0.03], ["0.003", "0.01", "0.03"])

names = ['(0.5, 1)', '(0.5, 0.01)', '(0.5, 100)', '(5, 1)']
rng = np.random.default_rng(0)
for n, tg in enumerate(names):
    R = D['laeufe'][tg]
    for end, mk, lab in ((True, 'o', 'reached t = 8'), (False, 'x', 'stopped earlier')):
        y = [r['minJ'] / r['J0'] for r in R if (r['end'] == 0) == end]
        b.scatter(n + rng.uniform(-0.25, 0.25, len(y)), y, s=9, marker=mk, lw=0.7, alpha=0.7,
                  color='#1b6ca8' if end else '#c1703a', label=lab if n == 0 else None)
b.set_xticks(range(4), [t.replace('0.5', '1/2') for t in names], fontsize=7)
b.set_xlabel(r'$(\lambda_H,\mu)$'); b.set_ylabel(r'min $J/J_0$ over computed times'); b.set_ylim(0, 1.05)
b.set_title('all 137 starts per configuration', fontsize=10); b.legend(fontsize=7, frameon=False, loc='lower left')
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'k927_bild.png'), dpi=200)
print('Starts links:', sel)
