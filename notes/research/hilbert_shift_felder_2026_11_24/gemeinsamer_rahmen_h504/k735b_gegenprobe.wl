(* k735b: Wolfram-Gegenprobe zu H504: K1 (F1, F2 exakt), K3 (a) exakt, K2 (Klassenanteile von X_nu) *)
Print["=== Teil A: Aufbau (Basis D, Umlauf-Eigenbasis) ==="];
eps = LeviCivitaTensor[3];
Lk = Table[-I eps[[k]], {k, 3}];  (* (L_k)_ab = -i eps_kab *)
nv = {1, 1, 1}/Sqrt[3]; e1 = {1, -1, 0}/Sqrt[2]; e2 = Cross[nv, e1];
Ldot[v_] := Sum[v[[k]] Lk[[k]], {k, 3}];
Lp = Ldot[e1] + I Ldot[e2]; Lm = Ldot[e1] - I Ldot[e2];
v0 = nv; vp = Simplify[Lp . v0/Sqrt[2]]; vm = Simplify[Lm . v0/Sqrt[2]];
Dm = DiagonalMatrix[{1, -1, 1}];
WE = Simplify[Dm . Transpose[{v0, vp, vm}]];
Print["WE = ", MatrixForm[WE]];
Print["WE^+ WE - 1 = ", Simplify[ConjugateTranspose[WE] . WE - IdentityMatrix[3]]];
Sig = {{1, 0, 0}, {0, 0, -1}, {0, -1, 0}};
Print["conj(WE) - WE Sigma = ", Simplify[Conjugate[WE] - WE . Sig]];
Print["=== Teil B: (F1) monomial, exakt ==="];
z = {z0, z1, z2};
Dz = Simplify[(WE . DiagonalMatrix[z] . ConjugateTranspose[WE]) /. z0 -> 1];   (* globale Phase: z0 = 1 *)
Do[
  eqs = Flatten[Table[If[j != perm[[i]], Dz[[i, j]] == 0, Nothing], {i, 3}, {j, 3}]];
  sol = Solve[eqs, {z1, z2}];
  If[sol === {},
    Print["Permutation ", perm, ": keine Loesung"],
    s1 = First[sol];
    Print["Permutation ", perm, ": z1 = ", z1 /. s1, ", z2 = ", z2 /. s1, "; |z1|, |z2| = ", Simplify[Abs[z1 /. s1]], ", ", Simplify[Abs[z2 /. s1]], "; e^(i psi) = z1 z2/z0^2 = ", Simplify[(z1 z2) /. s1]]],
  {perm, Permutations[{1, 2, 3}]}];
Print["=== Teil C: (F2) conj(D) = e^(i th) D ==="];
zz = Exp[I {a0, ap, am}];
Dzz = WE . DiagonalMatrix[zz] . ConjugateTranspose[WE];
Print["conj(D) = WE diag(conj z0, conj z-, conj z+) WE^+ : Rest = ",
  Simplify[ComplexExpand[Conjugate[Dzz]] - ComplexExpand[WE . DiagonalMatrix[Exp[-I {a0, am, ap}]] . ConjugateTranspose[WE]]]];
Print["Bedingung mit x = e^(i a0), p = e^(i ap), m = e^(i am), t = e^(i th): 1/x = t x, 1/m = t p, 1/p = t m. Loesung nach {t, m}:"];
solC = Solve[1/x == t x && 1/m == t p && 1/p == t m, {t, m}];
Print[solC];
Print["e^(i psi) = p m / x^2 auf der Loesung: ", Simplify[p m/x^2 /. solC]];
Print["Numerischer Rest min_th ||conj(D) - e^(i th) D||^2 = 6 - 2|tr(D^+ conj D)| fuer psi = 0, 90, 180 Grad (a0 = 0.37, ap = (psi+0.74)/2 + 0.2, am = (psi+0.74)/2 - 0.2):"];
Do[
  ps = psi Degree; ap1 = (ps + 0.74)/2 + 0.2; am1 = (ps + 0.74)/2 - 0.2; a01 = 0.37;
  Dn = WE . DiagonalMatrix[Exp[I {a01, ap1, am1}]] . ConjugateTranspose[WE];
  Print["  psi = ", psi, ": Rest = ", N[Sqrt[Max[6 - 2 Abs[Tr[ConjugateTranspose[Dn] . Conjugate[Dn]]], 0]], 12]],
  {psi, {0, 90, 180}}];
Print["=== Teil D: K3 (a) exakt ==="];
Tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
C0 = IdentityMatrix[3] + rho/Sqrt[2] (Exp[I dl] Tm + Exp[-I dl] Tm . Tm);
AC = ConstantArray[0, {3, 3}]; AC[[3, 2]] = 2 Sqrt[2] I;
LC1 = (AC + ConjugateTranspose[AC])/2; LC2 = (AC - ConjugateTranspose[AC])/(2 I);
LCo = WE . (u1 LC1 + u2 LC2) . ConjugateTranspose[WE];
w0 = WE[[All, 1]];
M = C0 + s LCo;
Assuming[{rho \[Element] Reals, dl \[Element] Reals, s \[Element] Reals, u1 \[Element] Reals, u2 \[Element] Reals},
  Print["M w0 - (1 + Sqrt2 rho cos dl) w0 = ", FullSimplify[ComplexExpand[M . w0 - (1 + Sqrt[2] rho Cos[dl]) w0]]];
  Print["L_C(u) w0 = ", FullSimplify[LCo . w0]]];
Print["=== Teil E: K2: X_nu und Klassenanteile (Praezision 40) ==="];
PHI = 0.0395773407`40;
dnu = Pi/6 - PHI; K = 2/3; w = Sqrt[6 K - 2];
l[d_, k_] := 1 + w Cos[d + 2 Pi k/3];
ord = Ordering[Abs[Table[l[dnu, k], {k, 0, 2}]]]; Print["Ordnung nach |l|: ", ord];
Nhat[d_] := Module[{ls = Table[l[d, k], {k, 0, 2}][[ord]], c, b},
  c = ls[[1]] - 1; b = Sqrt[((ls[[2]] - ls[[3]])^2 - c^2)/8];
  {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
dN = D[Nhat[d], d] /. d -> dnu;
Nh = Nhat[dnu];
Print["N^ = ", N[Nh, 10]]; Print["dN^/d delta (analytisch) = ", N[dN, 10]];
{ev, V} = Eigensystem[N[Nh, 40]]; ordE = Ordering[ev]; ev = ev[[ordE]]; V = V[[ordE]];
V = Table[V[[i]]/Norm[V[[i]]], {i, 3}];   (* Zeilen = Eigenvektoren *)
Vm = Transpose[V];
dNt = Transpose[Vm] . N[dN, 40] . Vm; Offd = dNt - DiagonalMatrix[Diagonal[dNt]];
Xt = Table[If[m == n, 0, -I Offd[[m, n]]/(ev[[n]] - ev[[m]])], {m, 3}, {n, 3}];
Xnu = Vm . Xt . Transpose[Vm];
Print["i[X_nu, N^] - Offd(orig): ", N[Max[Abs[Flatten[I (Xnu . Nh - Nh . Xnu) - Vm . Offd . Transpose[Vm]]]], 5]];
Print["X_nu = ", N[Xnu, 10]];
WEn = N[WE, 40];
B = ConjugateTranspose[WEn] . Xnu . WEn;
tot = Total[Abs[Flatten[B]]^2];
mv = {0, 1, -1};
Do[Print["Klasse q = ", q, ": Anteil ", N[Sum[If[mv[[i]] - mv[[j]] == q, Abs[B[[i, j]]]^2, 0], {i, 3}, {j, 3}]/tot, 10]], {q, {0, 1, -1, 2, -2}}];
A1 = {{0, 0, B[[1, 3]]}, {B[[2, 1]], 0, 0}, {0, B[[3, 2]], 0}};
AS = {{0, 0, 2}, {2, 0, 0}, {0, 0, 0}}; AT = {{0, 0, -2}, {2, 0, 0}, {0, 0, 0}}; ACm = {{0, 0, 0}, {0, 0, 0}, {0, 2 Sqrt[2] I, 0}};
Do[Print["Z3-Klasse +1, Anteil ", pr[[1]], ": ", N[Abs[Tr[ConjugateTranspose[pr[[2]]] . A1]]^2/Tr[ConjugateTranspose[pr[[2]]] . pr[[2]]]/Tr[ConjugateTranspose[A1] . A1], 10]], {pr, {{"S", AS}, {"T", AT}, {"C", ACm}}}];
Print["Z3-Klasse +1: Anteil an ||X_nu||^2 = ", N[Tr[ConjugateTranspose[A1] . A1]/tot, 10]];
Print["Re(X_nu) max = ", N[Max[Abs[Re[Flatten[Xnu]]]], 5], "; Im antisymmetrisch Rest = ", N[Max[Abs[Flatten[Im[Xnu] + Transpose[Im[Xnu]]]]], 5]];
