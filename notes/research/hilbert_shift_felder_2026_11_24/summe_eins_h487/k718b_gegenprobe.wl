(* k718b Gegenprobe H487, Wolfram Language, exakt. K1 vollstaendig, K3 vollstaendig, K5. K2 (numerischer Turm) NICHT in Wolfram umgesetzt (nur Python k718).
   Konvention: (f o A)(x) = f(A x). Geschuetzte Symbole vermieden. *)
Sh = {{0, 1}, {1, 0}};
(* K1a *)
Print["K1a Solve q: ", Solve[nn q/(1 - q) == 1, q]];
Print["K1a Summe: ", Simplify[Sum[nn q^k, {k, 1, Infinity}, Assumptions -> 0 < q < 1]]];
Print["K1a tanh eta bei q=1/(N+1), eta=-Log[q]/2: ", Simplify[Tanh[-Log[1/(nn + 1)]/2], nn > 0] // FullSimplify];
Do[Print["K1a N=", nn1, ": q=", 1/(nn1 + 1), ", eta=", Log[nn1 + 1]/2, "=", N[Log[nn1 + 1]/2, 12], ", tanh eta=", Simplify[Tanh[Log[nn1 + 1]/2]], ", Summe=", Sum[nn1 (1/(nn1 + 1))^k, {k, 1, Infinity}]], {nn1, 1, 4}];
Print["K1a nn q/(1-q) mit q=(1-th)/(1+th) minus nn(1-th)/(2th): ", Simplify[nn q/(1 - q) /. q -> (1 - th)/(1 + th)] - nn (1 - th)/(2 th) // Simplify];
Print["K1a q/(1-q) bei q=Exp[-2eta] minus (1-Tanh)/(2Tanh): ", FullSimplify[(Exp[-2 et]/(1 - Exp[-2 et])) - (1 - Tanh[et])/(2 Tanh[et])]];
Print["K1a Solve N(1-th)/(2th)=1: ", Solve[nn (1 - th)/(2 th) == 1, th]];
Print["K1a 1/(1-f) Pole: ", Solve[Denominator[Together[1/(1 - nn q/(1 - q))]] == 0, q]];
Print["K1a Anteil k=0 bei Summe=1: ", Simplify[1/(1 + 1)], "; (1-th)/th bei th=N/(N+2): ", Simplify[(1 - th)/th /. th -> nn/(nn + 2)]];
(* K1b *)
g = {{1/2, 1}, {1, 1/2}}; et0 = Log[3]/2;
Print["K1b g - (Sqrt3/2) S MatrixExp[et S]: ", Simplify[g - Sqrt[3]/2 Sh . MatrixExp[et0 Sh] // ExpToTrig]];
Print["K1b ArcTanh[1/2]-Log[3]/2: ", FullSimplify[ArcTanh[1/2] - Log[3]/2]];
Print["K1b Eigensystem g: ", Eigensystem[g], "; Eigensystem g^T: ", Eigensystem[Transpose[g]]];
Do[
  Do[
    A = If[sg == 1, g, Inverse[g]];
    fu = Expand[(x0 + xe)^k]; fv = Expand[(x0 - xe)^k];
    xs = A . {x0, xe};
    iu = Expand[fu /. {x0 -> xs[[1]], xe -> xs[[2]]}]; iv = Expand[fv /. {x0 -> xs[[1]], xe -> xs[[2]]}];
    cu = Simplify[iu/fu]; cv = Simplify[iv/fv];
    Print["K1b k=", k, If[sg == 1, " f o g: ", " f o g^-1: "], "u-Faktor ", cu, ", v-Faktor ", cv, ", |v/u| = ", Abs[cv/cu]],
    {sg, {1, -1}}], {k, 1, 8}];
(* K1c *)
Do[Print["K1c N=", n3, ": ", Sum[n3 3^-k, {k, 1, Infinity}]], {n3, 1, 3}];
(* K1d *)
ga = a IdentityMatrix[2] + Sh;
Print["K1d Eigenwerte g_a: ", Eigenvalues[ga]];
Print["K1d g_a - Sqrt[1-a^2](sinh(artanh a) + cosh(artanh a) S): ", Simplify[ga - Sqrt[1 - a^2] (Sinh[ArcTanh[a]] IdentityMatrix[2] + Cosh[ArcTanh[a]] Sh), 0 < a < 1]];
Print["K1d q_a: ", Simplify[(1 - a)/(1 + a) - Exp[-2 ArcTanh[a]], 0 < a < 1]];
Na = Simplify[nn /. First[Solve[nn qq/(1 - qq) == 1, nn]] /. qq -> (1 - a)/(1 + a)];
Print["K1d N(a): ", Na, "; N(1/2)=", Na /. a -> 1/2];
Print["K1d N=2a+1: ", Solve[Na == 2 a + 1, a]];
Na2 = Simplify[nn /. First[Solve[nn qq/(1 - qq) == 1, nn]] /. qq -> ((1 - a)/(1 + a))^2];
Print["K1d Variante q^2: N(a)=", Na2, "; N(1/2)=", Na2 /. a -> 1/2, "; N=2a+1: ", Solve[Na2 == 2 a + 1, a]];
(* K3 *)
Print["K3 N=1,2,3: ", Table[Sum[n3 3^-k, {k, 1, Infinity}], {n3, 1, 3}]];
Print["K3 N=k+1: ", Sum[(k + 1) 3^-k, {k, 1, Infinity}]];
Print["K3 N=2Ceiling[k/2]: ", Sum[2 Ceiling[k/2] 3^-k, {k, 1, Infinity}], "; Ceiling[k/2]: ", Sum[Ceiling[k/2] 3^-k, {k, 1, Infinity}]];
Print["K3 2*3^-(k+1): ", Sum[2 3^-(k + 1), {k, 1, Infinity}]];
Print["K3 2*3^-Sqrt[k(k+2)] numerisch: ", N[Sum[2 3^-Sqrt[k (k + 2)], {k, 1, 400}], 25]];
Print["K3 2*3^-(Sqrt[k(k+2)]/Sqrt3) numerisch: ", N[Sum[2 3^-(Sqrt[k (k + 2)]/Sqrt[3]), {k, 1, 400}], 25]];
fsum[x_?NumericQ] := Sum[2 x^Sqrt[k (k + 2)/3], {k, 1, 300}];
xsol = x /. FindRoot[fsum[x] == 1, {x, 0.27}, WorkingPrecision -> 30, AccuracyGoal -> 20];
gam = -Log[2, xsol];
Print["K3 Register: x = ", N[xsol, 20], "; gamma_L = ", N[gam, 20]];
ak[k_] := Sqrt[k (k + 2)/3];
Do[Print["K3 Faktor k=", k, "->", k + 1, ": ", N[xsol^(ak[k + 1] - ak[k]), 12]], {k, 1, 6}];
Print["K3 Grenzwert x^(1/Sqrt3) = ", N[xsol^(1/Sqrt[3]), 15], "; k=1000: ", N[xsol^(ak[1001] - ak[1000]), 15]];
(* K5 *)
bsym = Sqrt[(gam - 1)/(gam + 1)];
Print["K5 beta_sym = ", N[bsym, 15], "; |beta - 0.5494056| = ", N[Abs[bsym - 0.5494056], 5]];
Print["K5 Log[3]/2 = ", N[Log[3]/2, 15], "; ArcTanh[1/2] = ", N[ArcTanh[1/2], 15], "; Differenz exakt: ", FullSimplify[ArcTanh[1/2] - Log[3]/2], "; beta-Log[3]/2 = ", N[bsym - Log[3]/2, 8]];
