# H649 / k924: figure. Draws the 3x3 grid of the 9 octonionic copies of level 5 and the six orbits of triples.
# Orbit lengths and kernel dimensions are those of k924_out.txt. English labels.
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9.5})
C_ROW, C_COL, C_TR = '#0072B2', '#D55E00', '#009E73'
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 4.0), gridspec_kw={'width_ratios': [1, 1.15]})

# grid: x = b (level-4 factor), y = a (level-5 factor), row a = 0 on top
for a in range(3):
    for b in range(3):
        ax.plot(b, a, 'o', ms=9, color='0.25', zorder=3)
ax.plot([-0.25, 2.25], [0, 0], '-', color=C_ROW, lw=7, alpha=0.45, solid_capstyle='round',
        label='row a = 0: the sedenion copies')
ax.plot([2, 2, 2], [0, 1, 2], '--', color=C_COL, lw=2.2, marker='D', ms=15, mfc='none', mew=1.6,
        label='a column (b = 2)')
ax.plot([1, 2, 0], [0, 1, 2], ':', color=C_TR, lw=2.2, marker='s', ms=21, mfc='none', mew=1.8,
        label='a transversal (1 of 6)')
ax.set_xlim(-0.45, 2.45); ax.set_ylim(2.45, -0.45)
ax.set_xticks(range(3)); ax.set_yticks(range(3))
ax.set_xlabel('b (level-4 factor)\n' + r'moved by $\psi_4$, $\varepsilon_4$')
ax.set_ylabel('a (level-5 factor)\n' + r'moved by $\psi_5$, $\varepsilon_5$')
ax.set_aspect('equal')
ax.set_title(r'9 octonionic copies $v = f_a \otimes f_b$')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.25), frameon=False, fontsize=8,
          handlelength=2.6, labelspacing=1.0, borderpad=0.2, markerscale=0.45)

# orbits of the 84 triples
orbits = [('row', 3, 9), ('column', 3, 9), ('transversal', 6, 2), ('pair in column\n+ free point', 18, 2),
          ('pair in row\n+ free point', 18, 2), ('corner', 36, 2)]
cols = [C_ROW, C_COL, C_TR, '0.55', '0.55', '0.55']
for i, ((name, n, k), c) in enumerate(zip(orbits, cols)):
    bx.barh(i, n, color=c, height=0.62)
    bx.text(n + 0.8, i, f'{n}   (kernel {k})', va='center', fontsize=8)
bx.set_yticks(range(len(orbits))); bx.set_yticklabels([o[0] for o in orbits], fontsize=8)
bx.invert_yaxis()
bx.set_xlim(0, 52); bx.set_xticks([0, 12, 24, 36])
bx.set_xlabel('orbit length (84 triples in all)')
bx.set_title(r'Orbits of triples under $\Sigma_5 \cong S_3\times S_3$')
for s in ('top', 'right'):
    bx.spines[s].set_visible(False)
fig.tight_layout(w_pad=1.5)
fig.savefig(os.path.join(HERE, 'k924_gitter.png'), dpi=350, bbox_inches='tight')
