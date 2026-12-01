"""k561c: Nachtrag zu k561 (Erkundung H334), NACH der Hauptrechnung. Ist der in Teil B benutzte Operator Q = 1/2 - (i/6) L(e8) - (i/3) R(e8)
der Ladungsoperator Q_* des Bestands (OP3-Modul op3_family_su2_right_action_2026_11_14.py, setup())? Aufruf aus diesem Ordner:
python k561c_nachtrag_ladung.py > k561c_out.txt
"""
import contextlib
import importlib.util
import io
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("fs", os.path.join(HERE, "..", "..", "op3_family_su2_right_action_2026_11_14.py"))
fs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fs)
    P, SU3, P0, Pc, P3, P3b, Qs = fs.setup()
I16 = np.eye(16)
L8 = fs.L(fs.su(8)); R8 = fs.R(fs.su(8)); L7 = fs.L(fs.su(7)); R7 = fs.R(fs.su(7))
Q8 = 0.5 * I16 - (1j / 6) * L8 - (1j / 3) * R8
Q7 = 0.5 * I16 - (1j / 6) * L7 - (1j / 3) * R7
print("Bestand Q_* (setup): Spektrum", sorted(set(np.round(np.linalg.eigvals(Qs).real, 6))))
print("Q mit e8 (k561):     Spektrum", sorted(set(np.round(np.linalg.eigvals(Q8).real, 6))), "; Vielfachheiten",
      {float(v): int(np.sum(np.isclose(np.linalg.eigvals(Q8).real, v))) for v in (0, 1 / 3, 2 / 3, 1)})
print("Q mit e7:            Spektrum", sorted(set(np.round(np.linalg.eigvals(Q7).real, 6))))
print(f"|Q_* - Q(e8)| = {np.linalg.norm(Qs - Q8):.3f};  |Q_* - Q(e7)| = {np.linalg.norm(Qs - Q7):.3f};  [Q_*, Q(e8)] = {np.linalg.norm(Qs @ Q8 - Q8 @ Qs):.3f}")
HN = [0, 7, 8, 15]; COL = [i for i in range(16) if i not in HN]
print(f"auf dem Leptonblock H_n: |Q_* - Q(e8)| = {np.linalg.norm((Qs - Q8)[np.ix_(HN, HN)]):.3f}; Spektrum Q_* dort {sorted(set(np.round(np.linalg.eigvals(Qs[np.ix_(HN, HN)]).real, 6)))}, "
      f"Q(e8) dort {sorted(set(np.round(np.linalg.eigvals(Q8[np.ix_(HN, HN)]).real, 6)))}")
print(f"auf dem farbigen Block: Spektrum Q_* {sorted(set(np.round(np.linalg.eigvals(Qs[np.ix_(COL, COL)]).real, 6)))}, Q(e8) {sorted(set(np.round(np.linalg.eigvals(Q8[np.ix_(COL, COL)]).real, 6)))}")
KERN = [0, 8]
print(f"Gleichheit auf Teilraeumen: Kern (1, e8): |Q_* - Q(e8)| = {np.linalg.norm((Qs - Q8)[np.ix_(KERN, KERN)]):.3f}; farbiger Block: {np.linalg.norm((Qs - Q8)[np.ix_(COL, COL)]):.3f}; "
      f"(e7, e15): {np.linalg.norm((Qs - Q8)[np.ix_([7, 15], [7, 15])]):.3f}")
print("Ergebnis: Q(e8) = 1/2 + (i/3) G hat dasselbe Spektrum wie Q_* und vertauscht mit ihm, ist aber nicht derselbe Operator.")
