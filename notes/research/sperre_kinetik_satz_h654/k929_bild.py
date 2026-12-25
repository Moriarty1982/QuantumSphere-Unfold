# Bild zu H654 / k929: links die untere Schranke (2b) gegen J(t) an drei gewöhnlichen Läufen (s = -1),
# rechts je eine Ausnahmelösung aus Teil d (Variante n3, Datensatz 1) für s = -1, 0, +1.
# Aufruf: OMP_NUM_THREADS=1 python k929_bild.py   (rechnet die gezeigten Lösungen neu)
import os, sys, json
sys.dont_write_bytecode = True
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import k929_sperre_kinetik_satz as k

plt.rcParams.update({'font.size': 8, 'axes.titlesize': 8, 'axes.labelsize': 8, 'xtick.labelsize': 7, 'ytick.labelsize': 7, 'legend.fontsize': 7})
fig = plt.figure(figsize=(7.2, 4.4), layout='constrained')
links, rechts = fig.subfigures(1, 2, width_ratios=[1.0, 1.55], wspace=0.02)

komma = matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}'.replace('.', ',').replace('-', '−'))
# ---- links
with open(os.path.join(HERE, 'k929_daten.json')) as fh: D = json.load(fh)
fertig = sorted((r for r in D['c']['s']['-1']['laeufe'] if r['end'] == 0), key=lambda r: r['J0'])
wahl = [fertig[len(fertig)*q//4]['i'] for q in (1, 2, 3)]
U, cd, m0, _ = k.aufbau(); k.init(k.build(), cd, m0, U)
ax = links.subplots()
for i, farbe, mark, nr in zip(wahl, ('#000000', '#0072B2', '#D55E00'), ('o', 's', '^'), (1, 2, 3)):
    z = k.integriere(i, -1); _, g = k.auswertung(z, -1)
    t, J, p, Ib, q = g['t'], g['J'], g['p'], g['Ib'], g['q']
    Phi1 = g['Phi'][0]
    schranke = np.log10(t) + np.log10(p**2/(2*k.MU*Phi1))/q - Ib/q/np.log(10)
    ax.plot(t, np.log10(J), '-', color=farbe, lw=0.9, marker=mark, ms=3.5, markevery=(150*nr, 700), label=f'J, Lauf {nr} (Start {i})')
    ax.plot(t, schranke, '--', color=farbe, lw=0.9, marker=mark, mfc='white', ms=3.5, markevery=(150*nr, 700), label=f'Schranke, Lauf {nr}')
ax.set_xlabel('Zeit t'); ax.set_ylabel('log₁₀ von J und von der Schranke')
ax.set_title('Die Schranke gilt,\nist aber sehr grob (s = −1)')
ax.set_ylim(top=8)
h_, l_ = ax.get_legend_handles_labels()
ax.legend(h_, l_, loc='lower left', frameon=False, handlelength=2.6)
u_ = ax.get_ylim()[0]; ax.set_ylim(bottom=u_ - 0.45*(-u_))

# ---- rechts
k.build_d(); M, C = k.matrizen()['n3']; daten = k.daten(M, C)
axs = rechts.subplots(2, 3, sharex='col')
rechts.suptitle('Ausnahmelösungen: J wechselt bei t = T das Vorzeichen,\nder Impuls p verschwindet dort', fontsize=8)
for spalte, (s, xmax) in enumerate(((-1, 0.6), (0, 0.6), (1, 0.006))):
    d = daten[3*spalte]; sy = k.Sys(M, C, 1 + 2*s/3)
    xs = np.linspace(xmax/400, xmax, 400)
    X, J, p = [], [], []
    for vz in (-1, 1):
        Y, _ = k.loese_R(sy, d, 1e-7, vz, xs, wall=120.0)
        for x in xs:
            y = Y.get(round(float(vz*x), 12))
            if y is None: continue
            u, H, sv, R = k.cunpack(sy, y, 0)
            X.append((vz*x)**3); J.append((1 + (vz*x)**3)*(vz*x)**3*sv); p.append(abs(x**3)*np.linalg.norm(R))
    X.append(0.0); J.append(0.0); p.append(0.0)
    o = np.argsort(X); X, J, p = np.array(X)[o], np.array(J)[o], np.array(p)[o]
    a, b = axs[0, spalte], axs[1, spalte]
    ex, eJ, ep = ((0, -2, 0), (0, -2, 0), (-7, -8, -7))[spalte]     # Zehnerpotenzen der Achsen, in der Beschriftung genannt
    hoch = lambda n: '' if n == 0 else '10' + str(n).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
    a.plot(X/10.0**ex, J/10.0**eJ, '-', color='black', lw=1.1); a.axhline(0, color='0.6', lw=0.6); a.axvline(0, color='0.6', lw=0.6, ls=':')
    b.plot(X/10.0**ex, p/10.0**ep, '-', color='black', lw=1.1); b.axvline(0, color='0.6', lw=0.6, ls=':')
    b.set_ylim(bottom=0)
    a.set_title(f"s = {s:+d}".replace('-', '−').replace('+0', '0') + (f'\nJ in {hoch(eJ)}' if eJ else '\nJ'))
    b.set_title(f'p in {hoch(ep)}' if ep else 'p')
    for ax_ in (a, b):
        ax_.locator_params(axis='x', nbins=3); ax_.locator_params(axis='y', nbins=4)
        for achse in (ax_.xaxis, ax_.yaxis): achse.set_major_formatter(komma)
    b.set_xlabel('t − T' + (f' in {hoch(ex)}' if ex else ''))
axs[0, 0].set_ylabel('J'); axs[1, 0].set_ylabel('p (Größe des Impulses P)')
ax.yaxis.set_major_formatter(komma)
fig.savefig(os.path.join(HERE, 'k929_bild.png'), dpi=400)
print('gezeigte Läufe:', wahl)
