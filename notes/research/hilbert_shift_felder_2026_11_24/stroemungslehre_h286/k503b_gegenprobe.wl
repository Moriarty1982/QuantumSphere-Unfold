(* k503b: Gegenprobe zu H286 (Stroemungslehre an der Wand). Eigene 2x2-Darstellung, Fixpunkt des Modells S3 (c) analytisch mit Jacobi-Matrix,
   NDSolve an drei Gitterpunkten, Rayleigh-Gleichung mit anderem Gitter.
   Aufruf: wolframscript -file k503b_gegenprobe.wl (keine Argumente). Ausgabe: k503b_out.txt
   Gelaufen am 29.11.2026 ueber den Wolfram-Language-Evaluator in zwei Bloecken (W1-W6, W7-W8). *)
jj = {{1, 0}, {0, -1}}; ii = {{0, 1}, {-1, 0}}; kk = jj . ii; id = IdentityMatrix[2];
u = a ii + b jj + c kk;
om = u[[2, 1]] - u[[1, 2]]; st = (u + Transpose[u])/2;
q = Simplify[(om^2 - 2 Tr[st . st])/4];
Print["W1 S1: u^2 = ", Simplify[u . u], "; Wirbelstaerke ", om, "; Q = ", q, "; Q - Det[u] = ", Simplify[q - Det[u]]];
bas = {ii, jj, kk};
adm[z_] := Transpose[Table[SolveValues[Thread[Flatten[x1 ii + x2 jj + x3 kk] == Flatten[z . bb - bb . z]], {x1, x2, x3}][[1]], {bb, bas}]];
Print["   Killing-Form (Matrix in der Basis i, j, k): ", Table[Tr[adm[p] . adm[r]], {p, bas}, {r, bas}]];
Print["   feste Punkte auf der Hoehenlinie: V_i: ", Solve[(1 + t^2)/2 == 0, t, Reals], "; V_k: ", Solve[(1 - t^2)/2 == 0, t, Reals]];
g = D[{y f1[x, y], y f2[x, y]}, {{x, y}}] /. y -> 0;
Print["W2 S2: Gradient an der Wand: ", g, "; g.g - Tr[g] g = ", Simplify[g . g - Tr[g] g]];
tau = {t1, t2, t3}; nv = {n1, n2, n3}; m3 = Outer[Times, tau, nv];
Print["   3D: M.M - (n.tau) M = ", Simplify[m3 . m3 - (nv . tau) m3], "; ebene spurfreie Matrix mit Kern: Det = ", Det[u], " = -u^2"];
rot = RotationMatrix[kap s/2]; ml = m (jj Cos[kap s] + kk Sin[kap s]);
Print["W3 S3a: mitgedrehter Rahmen: ", FullSimplify[Transpose[rot] . ml . rot - Transpose[rot] . D[rot, s]], " (= m j + (K/2) i)"];
aa = {{0, 2 w}, {-(2 w - sh), 0}};
Print["   S3b: A.A = ", Factor[aa . aa], "; A - ((2w - S/2) i + (S/2) k) = ", Simplify[aa - ((2 w - sh/2) ii + sh/2 kk)]];
v = m {Cos[kap z], Sin[kap z], 0};
Print["W4 S4: rot v + K v = ", Simplify[Curl[v, {x, y, z}] + kap v], "; v x rot v = ", Simplify[Cross[v, Curl[v, {x, y, z}]]], "; Gradient^2 = ", Simplify[D[v, {{x, y, z}}] . D[v, {{x, y, z}}]]];
uu = Tanh[y]; ps = Sech[y];
Print["W5 S5: Rayleigh-Rest bei alpha = 1, c = 0, psi = sech y: ", FullSimplify[uu (D[ps, {y, 2}] - ps) - D[uu, {y, 2}] ps]];
fp[m0_, ga_, ep_, nu_] := Module[{ms = Sqrt[1 + nu^2], vec, sj, amp, jac, p1, p2, mm, f},
  vec = Normalize[First[NullSpace[N[ms jj + ii - nu id, 40]]]];
  sj = vec . jj . vec; amp = Sqrt[ga (m0 - ms)/(ep sj)];
  f = {(mm jj + ii - nu id) . {p1, p2}, {ga (m0 - mm) - ep {p1, p2} . jj . {p1, p2}}} // Flatten;
  jac = D[f, {{p1, p2, mm}}] /. Thread[{p1, p2, mm} -> Join[amp vec, {ms}]];
  {N[ms, 10], N[amp, 6], N[Max[Re[Eigenvalues[N[jac, 30]]]], 4]}];
Print["W6 S3c: Fixpunkt {m*, |psi*|, groesster Realteil der Jacobi-Eigenwerte} fuer (m0, gamma, eps, nu) = (1.2, 0.1, 0.1, 0.3), (2, 1, 10, 0.1), (5, 0.1, 0.1, 0.01), (2, 0.1, 0.1, 0.01): ",
  {fp[12/10, 1/10, 1/10, 3/10], fp[2, 1, 10, 1/10], fp[5, 1/10, 1/10, 1/100], fp[2, 1/10, 1/10, 1/100]}];

p0 = Log[3]/2;
les[u2_] := Which[u2 > 0, Tanh[Sqrt[u2] p0]/Sqrt[u2], u2 < 0, Tan[Sqrt[-u2] p0]/Sqrt[-u2], True, p0];
run[m0_, ga_, ep_, nu_, T_] := Module[{sol},
  sol = NDSolveValue[{p1'[s] == (mm[s] - nu) p1[s] + p2[s], p2'[s] == -p1[s] - (mm[s] + nu) p2[s], mm'[s] == ga (m0 - mm[s]) - ep (p1[s]^2 - p2[s]^2),
     p1[0] == 1/1000, p2[0] == 1/1000, mm[0] == m0}, {mm, p1, p2}, {s, 0, T}, MaxSteps -> Infinity, PrecisionGoal -> 10, AccuracyGoal -> 12];
  {sol[[1]][T], Sqrt[sol[[2]][T]^2 + sol[[3]][T]^2]}];
Print["W7 S3c NDSolve bis s = 3000, {m, |psi|}: (1.2, 0.1, 0.1, 0.3): ", NumberForm[run[1.2, 0.1, 0.1, 0.3, 3000], 10], "; (2, 1, 10, 0.1): ", NumberForm[run[2, 1, 10, 0.1, 3000], 10], "; (0.5, 1, 1, 0.1): ", run[0.5, 1, 1, 0.1, 3000]];
Print["   Schwellen sqrt(1 + nu^2): ", NumberForm[N[Sqrt[1 + {0.3, 0.1, 0.03, 0.01}^2], 10], 10], "; Lesart bei u^2 = nu^2: ", N[les /@ ({3/10, 1/10, 3/100, 1/100}^2), 6],
  "; nu-Grenze des Fensters: ", N[Sqrt[u2 /. FindRoot[Tanh[Sqrt[u2] p0]/Sqrt[u2] == 0.549074, {u2, 0.004}]], 4]];
gro[al_, L_, n_] := Module[{h = 2 L/(n + 1), ys, d2, bm, am},
  ys = N[Range[-L + h, L - h/2, h]];
  d2 = SparseArray[{{i_, i_} -> -2., {i_, j_} /; Abs[i - j] == 1 -> 1.}, {n, n}]/h^2;
  bm = Normal[d2] - al^2 IdentityMatrix[n];
  am = DiagonalMatrix[Tanh[ys]] . bm - DiagonalMatrix[-2 Tanh[ys] Sech[ys]^2];
  al Max[Im[Eigenvalues[{am, bm}]]]];
tab = Table[{al, gro[al, 10, 400]}, {al, 0.36, 0.52, 0.02}];
fit = Fit[tab, {1, x, x^2}, x];
amax = x /. First[Solve[D[fit, x] == 0, x]];
Print["W8 S5: groesste Anfachung (L = 10, n = 400): alpha_max = ", N[amax, 4], ", Rate = ", N[fit /. x -> amax, 4]];
Print["   Lesarten K = 1, 2, alpha_max, 2 alpha_max: ", N[les /@ (1 - {1, 2, amax, 2 amax}^2/4), 6]];
