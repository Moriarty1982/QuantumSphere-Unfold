(* k476b (Gegenprobe H259): Reihe der Kernphase arg(M01 M12 M20) fuer M = C(r, d) + eps k (cos a e1 + sin a e2), exakt.
   Aufruf: wolframscript -file k476b_gegenprobe.wl > k476b_out.txt *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[a_, b_] := I (E2[a, b] - E2[b, a]);
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
M = Cm[r, d] + eps (k Cos[a] e1 + k Sin[a] e2);
prod = M[[1, 2]] M[[2, 3]] M[[3, 1]];
ser = Series[ComplexExpand[Arg[prod /. {r -> 1, d -> 133 Pi/180}]], {eps, 0, 2}] // Normal;
Print["H259: Kernphase(eps) - Kernphase(0), Reihe (r = 1, delta_e = 133 Grad): ", FullSimplify[ser - (ser /. eps -> 0)]];
pr2 = ComplexExpand[Im[Log[prod/(prod /. eps -> 0)]]];
s2 = FullSimplify[Normal[Series[pr2, {eps, 0, 2}]], Element[{r, d, k, a}, Reals] && r > 0];
Print["H259 allgemein (r, delta_e beliebig): Im log(Produkt/Produkt0) bis eps^2 = ", s2, ";  haengt von a ab? ", FreeQ[s2, a]];
Mu = Cm[r, d] + eps um; pu = Mu[[1, 2]] Mu[[2, 3]] Mu[[3, 1]];
Print["Kontrolle Umlauf: erste Ordnung = ", FullSimplify[D[ComplexExpand[Im[Log[pu]]], eps] /. eps -> 0, r > 0 && Element[d, Reals]]];
