(* k531b (H307): Gegenprobe in Wolfram Language.
   1. Ueberlappung zweier Gauss-Pakete gleicher Breite symbolisch: F = Exp[-Delta^2/(4 s^2)], -4 Log F = (Delta/s)^2.
   2. Mit Kovarianz (Beispiel {{1,3/5},{3/5,4}}): -4 Log F = Delta.Inverse[Sigma].Delta.
   3. chi^2 und p-Wert (4 FG) des Registers v5.7.0 gegen die Daten, beide Vorzeichen von delta. *)
psi[x_, m_, s_] := Exp[-(x - m)^2/(4 s^2)];
ov = Integrate[psi[x, 0, s] psi[x, d, s], {x, -Infinity, Infinity}, Assumptions -> s > 0 && Element[d, Reals]];
nn = Integrate[psi[x, 0, s]^2, {x, -Infinity, Infinity}, Assumptions -> s > 0];
Print["1. |<psi_M|psi_H>|^2 = ", FullSimplify[ov^2/nn^2, s > 0 && Element[d, Reals]], ";  -4 Log F = ", PowerExpand[FullSimplify[-4 Log[ov^2/nn^2], s > 0]]];
sg = {{1, 3/5}, {3/5, 4}}; dv = {d1, d2}; xv = {x1, x2};
f[m_] := Exp[-1/4 (xv - m) . Inverse[sg] . (xv - m)];
ov2 = Integrate[f[{0, 0}] f[dv], {x1, -Infinity, Infinity}, {x2, -Infinity, Infinity}, Assumptions -> Element[{d1, d2}, Reals]];
nn2 = Integrate[f[{0, 0}]^2, {x1, -Infinity, Infinity}, {x2, -Infinity, Infinity}];
Print["2. Kovarianz {{1,3/5},{3/5,4}}: Rest -4 Log F - Delta.Inverse[Sigma].Delta = ", Simplify[PowerExpand[-4 Log[ov2^2/nn2^2]] - dv . Inverse[sg] . dv]];
z = {(30405/100000 - 3036/10000)/(64/10000), (2180/100000 - 2248/100000)/(56/100000), (49449/100000 - 470/1000)/(17/1000)};
c1 = N[Total[Append[z, (2585/10 - 212)/34]^2], 20]; c2 = N[Total[Append[z, (1015/10 - 212)/34]^2], 20];
Print["3. chi^2 (258,5 Grad) = ", NumberForm[c1, 12], ", p = ", NumberForm[N[1 - CDF[ChiSquareDistribution[4], c1]], 8],
  "; chi^2 (101,5 Grad) = ", NumberForm[c2, 12], ", p = ", NumberForm[N[1 - CDF[ChiSquareDistribution[4], c2]], 8]];
Print["   Abweichung zu k531_out.txt (chi^2 direkt, 10 Stellen): ", ScientificForm[Max[Abs[{c1 - 5.4251865848, c2 - 14.1172281072}]], 3]];
