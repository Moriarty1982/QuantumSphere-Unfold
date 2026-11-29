(* k479b (Gegenprobe H262): Kernphasen-Produkt M01 M12 M20 fuer M = C(r, d) + k (cos a e1 + sin a e2), alle Ordnungen; Spiegelung a -> -Pi/3 - a; Vorzeichen a -> a + Pi.
   Aufruf: wolframscript -file k479b_gegenprobe.wl > k479b_out.txt *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[p_, q_] := I (E2[p, q] - E2[q, p]);
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]);
prod[a_] := Module[{M = Cm[r, d] + k (Cos[a] e1 + Sin[a] e2)}, M[[1, 2]] M[[2, 3]] M[[3, 1]]];
Print["E2: Produkt M01 M12 M20 (alle Ordnungen in k) = ", FullSimplify[ExpandAll[prod[a]] // TrigReduce]];
Print["E2: Produkt(a) - Produkt(-Pi/3 - a) = ", FullSimplify[ExpandAll[prod[a] - prod[-Pi/3 - a]]]];
Print["E2: Produkt(a) - Produkt(a + Pi) = ", FullSimplify[ExpandAll[prod[a] - prod[a + Pi]]]];
Print["E2: Spiegellagen Versatz (-Pi/6 - x/2) + (-Pi/6 + x/2) = ", -Pi/6 - x/2 + (-Pi/6 + x/2), ", Kraft (-Pi/6 - x) + (-Pi/6 + x) = ", -Pi/6 - x + (-Pi/6 + x), " (Spiegelachse -Pi/6, Summe -Pi/3)"];
Print["E2: sin 3a an den Fensterlagen: Versatz ", FullSimplify[Sin[3 (-Pi/6 - x/2)]], " und ", FullSimplify[Sin[3 (-Pi/6 + x/2)]], "; Kraft ", FullSimplify[Sin[3 (-Pi/6 - x)]], " und ", FullSimplify[Sin[3 (-Pi/6 + x)]]];
