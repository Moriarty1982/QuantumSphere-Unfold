(* H372 / k600, Hauptrechnung in Wolfram Language: Ist die Wand zu M die Tiefe tau = ln r des Kerns? *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
say["WL", $Version];
(* A. Flach <-> Zylinder: r^3 Laplace_4 (r^-1 g) in tau = ln r *)
vars = {x1, x2, x3, x4}; rr = Sqrt[Total[vars^2]];
lap4[f_] := Sum[D[f, {v, 2}], {v, vars}];
(* Test mit g = e^{lam tau} Y_k, Y_k harmonisches Polynom vom Grad k auf S^3 (Y_k(x) = r^k Y_k(Omega)) *)
ytest = {1, x1, x1 x2, x1^2 - x2^2, x1 x2 x3, x1^3 - 3 x1 x2^2};
cylRes = Table[Module[{k = Total[Exponent[First[MonomialList[y]], vars]], g, lhs},
     g = rr^lam y/rr^k; (* e^{lam tau} Y_k(Omega) *)
     lhs = Simplify[rr^3 lap4[g/rr]/g, Assumptions -> Element[vars, Reals]];
     {k, Simplify[lhs - (lam^2 - 1 - k (k + 2))]}], {y, ytest}];
say["A: r^3 Lap4(r^-1 g)/g - (lam^2 - 1 - k(k+2)) fuer g = e^{lam tau} Y_k (k, Rest)", cylRes];
say["A: also (d_tau^2 - Lap_S3 - c) g = 0 <=> (Lap4 + (1 - c)/r^2)(g/r) = 0; c = 1 harmonisch, c = 0 Potential 1/r^2", True];
say["A: Exponenten alpha von r^alpha Y_0 fuer (Lap4 + kappa/r^2): alpha(alpha+2) + kappa = 0, kappa = 1", Solve[al (al + 2) + 1 == 0, al]];
say["A: Hardy-Konstante (d-2)^2/4 bei d = 4", (4 - 2)^2/4];
say["A: Jordan-Loesung r^-1 ln r loest (Lap4 + 1/r^2)", Simplify[lap4[Log[rr]/rr] + Log[rr]/rr^3]];
(* B. Grundmode k = 0: rho(tau) = tanh(lam tau)/lam, lam^2 = c *)
rho[q2_, p_] := Which[q2 > 0, Tanh[Sqrt[q2] p]/Sqrt[q2], q2 == 0, p, q2 < 0, Tan[Sqrt[-q2] p]/Sqrt[-q2]];
p0 = Log[3]/2; korr = {-0.00864015, 0.00420394};
say["B: rho bei tau = 1/2 ln 3 fuer c = 0, 1, 9/4 (k = 0)", N[{rho[0, p0], rho[1, p0], rho[9/4, p0]}, 10]];
say["B: Korridor-Grenzen rho(q2 = -0.00864015), rho(q2 = +0.00420394)", N[{rho[korr[[1]], p0], rho[korr[[2]], p0]}, 10]];
say["B: c im Korridor? (c = 0, 1, 9/4)", (korr[[1]] <= # <= korr[[2]]) & /@ {0, 1, 9/4}];
(* C. Schnittmenge *)
say["C: c mit k(k+2) + c = (k+1)^2 fuer alle k", Solve[ForAll[k, k (k + 2) + cc == (k + 1)^2], cc]];
say["C: c mit Null bei k = 0", Solve[0 (0 + 2) + cc == 0, cc]];
say["C: c mit Null bei irgendeinem k = 0..4", Table[{k, -k (k + 2)}, {k, 0, 4}]];
say["C: Raten lam^2 der Kernmoden k = 0..4 fuer c = 0 und c = 1", {Table[k (k + 2), {k, 0, 4}], Table[k (k + 2) + 1, {k, 0, 4}]}];
(* D. Erste Ordnung: H367-Operator, tau-Erzeuger M = Gamma8 . H_perp *)
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
L[i_] := L[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, 15}]];
Ck = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, 15}]];
spin[k_] := Module[{s = k/2, ms, jp, jz},
   ms = Table[s - m, {m, 0, k}];
   jz = DiagonalMatrix[ms];
   jp = Table[If[i == j - 1, Sqrt[s (s + 1) - ms[[j]] (ms[[j]] + 1)], 0], {i, k + 1}, {j, k + 1}];
   {(jp + ConjugateTranspose[jp])/2, (jp - ConjugateTranspose[jp])/(2 I), jz}];
Hperp[t_, k_] := Module[{J = spin[k]}, Sum[KroneckerProduct[I L[t[[a]]], 2 J[[a]]], {a, 3}]];
Mgen[t_, k_] := KroneckerProduct[L[8], IdentityMatrix[k + 1]].Hperp[t, k];
say["D: L(e8)^2 = -1, also Dirac-Nullmoden d_tau psi = M psi mit M = Gamma8 H_perp (Vorzeichen egal fuer M^2)", L[8].L[8] == -IdentityMatrix[16]];
say["D: k = 0: M = 0 (kein nilpotenter Erzeuger)", Max[Abs[Mgen[{1, 2, 3}, 0]]] == 0];
Do[Module[{m = Mgen[t, k], ev, ck, cm2},
    ev = Union[Chop[N[Eigenvalues[m]], 10^-9]];
    ck = KroneckerProduct[Ck, IdentityMatrix[k + 1]];
    cm2 = Union[Chop[N[Eigenvalues[ck.m.m.ck]], 10^-9]];
    say["D: Tripel " <> ToString[t] <> ", k = " <> ToString[k] <> ": Eigenwerte von M (Raten), Eigenwerte von C M^2 C",
     {ev, cm2}]], {t, {{1, 2, 3}, {1, 2, 4}}}, {k, 1, 3}];
say["D: Nilpotenz: M nilpotent ungleich null fuer k = 1..3 (Tripel {1,2,3})?",
  Table[Module[{m = N[Mgen[{1, 2, 3}, k]]}, Max[Abs[MatrixPower[m, 16 (k + 1)]]] < 10^-8 && Max[Abs[m]] > 0], {k, 1, 3}]];
