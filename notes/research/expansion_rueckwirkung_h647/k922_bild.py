# H647 / k922: Bild zu ln(a/a0) unter der Rückwirkung (f = t und q = 3). Liest k922_daten.json, schreibt k922_expansion.png.
import os, json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(H, 'k922_daten.json')))['bild']
t = np.array(B['t']); t0 = t[0]
fig, ax = plt.subplots(1, 2, figsize=(10, 4), dpi=200, constrained_layout=True)
for a, key, title, ref, lab, yl in (
        (ax[0], 'qm1', 'Bestand f = t: Expansion endet früh', -np.log(t / t0) / 3, r'$-\frac{1}{3}\ln(t/t_0)$', (-1.6, 0.9)),
        (ax[1], 'q3', 'q = 3 (neue Setzung): a wächst im Mittel', np.log(t / t0), r'$\ln(t/t_0)$: Original a = t', (-4.0, 7.5))):
    L = np.array(B[key]['linien'])
    for k, row in enumerate(L):
        a.plot(t, row, color='0.6', lw=0.4, alpha=0.6, label='einzelne Läufe (30)' if k == 0 else None)
    a.plot(t, B[key]['median'], color='C0', lw=1.8, label='Median (141 Läufe)')
    a.plot(t, ref, color='C3', ls='--', lw=1.4, label=lab)
    a.axhline(0, color='k', lw=0.5)
    a.set_xscale('log'); a.set_xlim(t0, t[-1]); a.set_ylim(*yl)
    a.set_xticks([0.5, 1, 2, 4, 8, 16, 32, 64], ['0,5', '1', '2', '4', '8', '16', '32', '64']); a.minorticks_off()
    a.set_xlabel('t'); a.set_ylabel(r'$\ln(a/a_0)$'); a.set_title(title, fontsize=10)
    a.legend(fontsize=8, loc='lower left' if key == 'qm1' else 'upper left', frameon=False)
ax[1].text(0.98, 0.03, 'sehr schmale, tiefe Einbrüche (a fast 0)\nsind durch die Abtastung nicht aufgelöst', transform=ax[1].transAxes, ha='right', va='bottom', fontsize=7,
           bbox=dict(facecolor='white', edgecolor='none', alpha=0.85))
fig.savefig(os.path.join(H, 'k922_expansion.png'), dpi=200)
