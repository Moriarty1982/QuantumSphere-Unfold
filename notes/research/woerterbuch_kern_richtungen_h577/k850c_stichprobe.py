# -*- coding: utf-8 -*-
"""k850c: Python-Seite der Stichprobe fuer die Wolfram-Gegenprobe k850b.
Aufruf: python3 k850c_stichprobe.py > k850c_out.txt
Liest den Definitionsteil von k850_test_h577.py (bis vor der ersten Ausgabe), berechnet die komplexe Dimension der
Loesungsraeume fuer feste Zuordnungsindizes (jede 2411. Zuordnung plus jede 128. Zuordnung mit Loesung != 0 des vollen Rasters
[Auswahl: jede 128. unter den Zuordnungen mit Dimension > 0 in Indexreihenfolge]) und die Klassen-Vertreter."""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k850_test_h577.py'), encoding='utf-8').read().split('P("k850 - Test H577')[0]
exec(src)
def dimidx(i):
    ic, il, ir = i // (96 * 96), (i // 96) % 96, i % 96
    w = np.linalg.eigvalsh(hpair(L8, ell[il]['M']) + hpair(R8, rr[ir]['M']) + hpair(C16, cc[ic]['M']))
    return int((w < TOL).sum())
def hpair(Pm, Q):
    M = Mlin(Pm, Q); return M.conj().T @ M
alle = list(range(8 * 96 * 96))
sol = [i for i in alle if dimidx(i) > 0]
print("Zuordnungen mit Loesung != 0 (nochmals gezaehlt):", len(sol))
samp = sorted(set(alle[::2411] + sol[::128]))
print("STICHPROBE (idx, dim):", [(i, dimidx(i)) for i in samp])
