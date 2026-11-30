(* k535b (Test H311): Gegenprobe, exakt. Eigene 2x2-Darstellung der Zwei-Wand-Algebra: i = {{0,-1},{1,0}}, j = {{1,0},{0,-1}}, k = j.i *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {s}]];
id = IdentityMatrix[2]; ii = {{0, -1}, {1, 0}}; jj = {{1, 0}, {0, -1}}; kk = jj . ii;
pr["A  Quadrate i, j, k: ", {ii . ii, jj . jj, kk . kk} == {-id, id, id}];
pr["A  Projektor c + d j idempotent: ", Solve[(c id + d jj) . (c id + d jj) == c id + d jj, {c, d}]];
ep = (id + jj)/2; em = (id - jj)/2; np = em . ii . ep; nm = ep . ii . em;
pr["A  n+ = i e+ = (i - k)/2: ", np == ii . ep && np == (ii - kk)/2, "; n+^2 = 0, n-^2 = 0: ", np . np == 0 id && nm . nm == 0 id,
   "; [j, n+] = -2 n+: ", jj . np - np . jj == -2 np, "; [j, n-] = 2 n-: ", jj . nm - nm . jj == 2 nm];
pr["A  unscharfer HC: (i (p e+ + q e-))^2 = ", Simplify[(ii . (p ep + q em)) . (ii . (p ep + q em))]];
(* Teil B *)
rot[t_] := {{Cos[t], -Sin[t]}, {Sin[t], Cos[t]}};
m[x_, a_, d_] := (1 - x) DiagonalMatrix[{1 - d, 1}] . rot[2 a];
disc = FullSimplify[Tr[m[x, a, d]]^2 - 4 Det[m[x, a, d]]];
pr["B  Diskriminante von M: ", disc];
pr["B  Diskriminante = 0 <=> Sin[2a]^2 = d^2/(2-d)^2: ", FullSimplify[(disc /. Cos[2 a]^2 -> 1 - s2) == 0 /. s2 -> d^2/(2 - d)^2, 0 < d <= 1 && 0 < x < 1],
   "; Probe: ", FullSimplify[disc /. a -> ArcSin[d/(2 - d)]/2, 0 < d < 1 && 0 < x < 1]];
pr["B  d = 1: M bei 2a = Pi/2: ", m[x, Pi/4, 1], ", M^2 = ", Simplify[m[x, Pi/4, 1] . m[x, Pi/4, 1]]];
a0 = {{-kap/2, -om}, {om, kap/2}};
pr["B  stetig: spurfreier Teil^2 = ", Simplify[a0 . a0], "; Null bei kap = 2 om"];
(* Teil C *)
f[{bs_, bc_}, d_, xx_, aa_] := m[xx, aa, d] . {bs, bc} + {0, xx};
jac[loop_, d_] := Module[{xx, aa, ff},
   {xx, aa} = Switch[loop, "L0", {1/3, Pi/6}, "L2", {(1 - bc)/(1 + bc), Pi/6}, "L3", {(1 - bc)/(1 + bc), ArcTan[Sqrt[(1 - bc)/(1 + bc)]]}];
   ff = f[{bs, bc}, d, xx, aa];
   {ff, D[ff, {{bs, bc}}]}];
Do[Module[{ff, jm, j1},
   {ff, jm} = jac[loop, 1];
   j1 = Simplify[jm /. {bs -> 0, bc -> 1/2}];
   pr["C  ", loop, ", d = 1: Fixpunkt (0, 1/2): ", Simplify[(ff /. {bs -> 0, bc -> 1/2}) == {0, 1/2}], "; Jacobi = ", j1, "; Eigenwerte ", Eigenvalues[j1], "; J^2 = ", Simplify[j1 . j1]]],
  {loop, {"L0", "L2", "L3"}}];
pr["C  L0: Diskriminante als Funktion von d (x = 1/3, a = Pi/6): ", FullSimplify[Tr[m[1/3, Pi/6, d]]^2 - 4 Det[m[1/3, Pi/6, d]]], "; Nullstellen: ",
   d /. Solve[Tr[m[1/3, Pi/6, d]]^2 - 4 Det[m[1/3, Pi/6, d]] == 0, d], " = ", N[d /. Solve[Tr[m[1/3, Pi/6, d]]^2 - 4 Det[m[1/3, Pi/6, d]] == 0, d], 10]];
Do[Module[{ff, jm, sol, j1},
   {ff, jm} = jac["L3", dd];
   sol = FindRoot[ff == {bs, bc}, {{bs, 0}, {bc, 1/2}}, WorkingPrecision -> 30];
   j1 = jm /. sol;
   pr["C  L3, d = ", dd, ": Fixpunkt ", N[{bs, bc} /. sol, 8], ", Eigenwerte ", N[Eigenvalues[j1], 6], ", Diskriminante ", N[Tr[j1]^2 - 4 Det[j1], 6]]],
  {dd, {9/10, 1/2, 1/10}}];
(* Teil D: Kern-Dublett (1, e8) unter S(theta): Drehung um 3 theta/2 in der Amplitude, Messung 1 gegen e8 *)
pr["D  Kern-Dublett: Runde auf (rho11 - rho22, 2 rho12) = diag(1, 0).Rot(3 theta): Eigenwerte ", Eigenvalues[DiagonalMatrix[{1, 0}] . rot[3 th]],
   "; nilpotent bei theta = Pi/6: ", (DiagonalMatrix[{1, 0}] . rot[Pi/2]) . (DiagonalMatrix[{1, 0}] . rot[Pi/2]) == 0 id, ", ungleich null: ", DiagonalMatrix[{1, 0}] . rot[Pi/2]];
(* Teil E *)
pr["E  r = kap/(2 om) = (1 - B/A)/(1 + B/A) fuer B/A = -0.0042, 0.0018, 0.0086: ", N[(1 - #)/(1 + #) & /@ {-42/10000, 18/10000, 86/10000}, 6]];
StringRiffle[out, "\n"]
