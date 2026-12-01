"""k552c (Nachtrag zu H325, nach der Hauptrechnung): Wie haengt das Vorzeichen an der Matrix-Konvention (H266)?
(i)  Flavor-Matrizen wirken wie Linksmultiplikation: Homomorphismus, Strukturkonstanten wie in k552.
(ii) Flavor-Matrizen wirken von rechts: Antihomomorphismus (J_x -> J_x^T = -J_x), Strukturkonstanten mit umgekehrtem Vorzeichen.
Die Pruefgleichung legt nur s = sigma fest. Das Vorzeichen von delta_e in der Matrix legen die Daten fest: sign(delta_e) = s (H268).
Zustand: nach +pi/6, Flavor-i = I = R(e8) (Zeit-Einheit des Zweigs); dort ist die Feldphase delta_I < 0.
Aufruf aus diesem Ordner: python3 k552c_nachtrag_konvention.py > k552c_out.txt
Erster Lauf (k552c_out_lauf1_fehlerhaft.txt): Unter (ii) war sign(delta_e) faelschlich an delta_I statt an s gebunden; offen gelegt, nicht verwendet.
"""
import contextlib
import io

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import k552_test_h325 as h

CF_anti = {k: [-c for c in v] for k, v in h.CF.items()}
for konv, CFx in (("(i) von links", h.CF), ("(ii) von rechts", CF_anti)):
    h.CF = CFx
    for lab, trips in (("(N)", h.NONCOL), ("(G)", h.LINES)):
        cnt = {}
        for trip in h.cases(trips):
            U = [h.ST @ h.u(2 * np.pi * k / 3, trip[k]) for k in range(3)]
            key = str(h.loes(U, h.Iop)); cnt[key] = cnt.get(key, 0) + 1
        sigma = int(list(cnt)[0].strip("[]"))
        f = h.modell(sigma, sigma)
        print(f"Konvention {konv}, Lage {lab}: sigma = {cnt}; Daten verlangen sign(delta_e) = s = {sigma:+d} (Feldphase delta_I < 0: "
              f"{'delta_e = delta_I' if sigma < 0 else 'delta_e = -delta_I'}); sin2 th13 = {f['s13']:.5f}, |U_e1|^2 = {f['Ue1']:.4f}, "
              f"sin delta_CP bezueglich I = {f['sd']:+.6f}, delta_CP = {f['dcp']:.2f} Grad")
print("Lesart: Alle vier Kombinationen treffen dieselben Winkel. sin delta_CP < 0 folgt fuer (i) mit Lage (N) und fuer (ii) mit Lage (G);")
print("dort ist die Matrixphase gleich der Feldphase (delta_e = delta_I, dasselbe i). Fuer (ii) mit (N) und (i) mit (G) ist sie konjugiert.")
