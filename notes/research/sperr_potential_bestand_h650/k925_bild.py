# H650 / k925: figure for the runs. Reads k925_daten.json, writes k925_bild.png (English labels).
# Left: J(t) for six starts, c = 0 (no compensator term, stopped at J < 1e-8) against c = 0.1 (exact integrator).
# Right: per case the share of the 137 runs with J > 1e-8 up to t = 32, split by the integrator that reached t = 32.
import os, json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'k925_daten.json')))
t = np.array(D['TS']); t0 = t[0]
arr = lambda v: np.array([np.nan if x is None else x for x in v], float)
plt.rcParams.update({'font.size': 8})
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.9), gridspec_kw={'width_ratios': [1, 1.05]})
B = D['bild']
for y0, end, y1 in zip(B['c0'], B['c0end'], B['c01']):
    y0 = arr(y0); ok = np.isfinite(y0) & (t < end[0])
    ax.plot(np.append(t[ok], end[0]), np.append(y0[ok], end[1]), color='C3', lw=0.9)
    ax.plot(end[0], end[1], 'o', color='C3', ms=3.5, clip_on=False, zorder=5)
    ax.plot(t, arr(y1), color='C0', lw=0.9)
ax.plot([], [], color='C3', label='c = 0 (stopped at J < 1e-8)')
ax.plot([], [], color='C0', label='c = 0.1')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(t0, 32); ax.set_ylim(1e-8, 1)
ax.set_xticks([0.5, 1, 2, 4, 8, 16, 32]); ax.set_xticklabels(['0.5', '1', '2', '4', '8', '16', '32']); ax.minorticks_off()
ax.set_xlabel('t'); ax.set_ylabel('J(t)'); ax.grid(alpha=0.25); ax.tick_params(labelsize=7.5)
ax.set_title('Six of 137 starts', fontsize=8.5)
ax.legend(frameon=False, fontsize=7.5, loc='upper right')

cases = [('c = 0', 'none (c = 0)'), ('c = 1', 'full form, c = 1'), ('c = 0.1', 'full form, c = 0.1'),
         ('c = 0.01', 'full form, c = 0.01'), ('c = -1', 'full form, c = −1'), ('Kanal {1}', '{1}, c = 1'),
         ('Kanal spurfrei', 'traceless, c = 1'), ('Kanal {1,C}', '{1, C}, c = 1'), ('Kanal {C}', '{C}, c = 1'),
         ('Kanal {M}', '{M}, c = 1'), ('Kanal {C,M}', '{C, M}, c = 1')]
for i, (key, lab) in enumerate(cases):
    a = D['anteile'][key]; N = a['N']; fx = 100*a['fx']/N; pos = 100*a['pos']/N
    if pos > 0:
        bx.barh(i, fx, color='C0', height=0.68)
        bx.barh(i, pos - fx, left=fx, color='#c6dbef', height=0.68)
    bx.text(pos + 1.5, i, f"{a['pos']}/{N}", va='center', ha='left', fontsize=7)
bx.set_yticks(range(len(cases))); bx.set_yticklabels([l for _, l in cases], fontsize=7.5); bx.set_ylim(len(cases) - 0.3, -0.7)
bx.set_xlim(0, 121); bx.set_xticks([0, 25, 50, 75, 100]); bx.tick_params(axis='x', labelsize=7.5)
bx.set_xlabel('runs with J > 1e-8 up to t = 32 (%)')
bx.set_title('Compensator channel (all 137 starts)', fontsize=8.5)
for s in ('top', 'right'): bx.spines[s].set_visible(False)
h = [Patch(color='C0', label='exact integrator reached t = 32'), Patch(color='#c6dbef', label='only adiabatic approximation reached t = 32')]
fig.tight_layout(rect=(0, 0.075, 1, 1), w_pad=1.5)
fig.legend(handles=h, loc='lower right', ncol=2, frameon=False, fontsize=7.5)
fig.savefig(os.path.join(HERE, 'k925_bild.png'), dpi=350)
