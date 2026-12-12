(* H582 (k855b): Wolfram-Gegenprobe, exakt. Woerterbuch Kern<->Feld-Dublett.
   Stand 12.12.2026: fertig bereit; der Lauf wartet auf die Reaktivierung der lokalen
   Wolfram Engine (Lizenz). Bis dahin: WA-API-Teilgegenprobe, siehe run/k855b_out.txt.
   W1 reelle Einschraenkungen auf V (Sedenionen per Cayley-Dickson wie k852b),
   W2-W6 Woerterbuch-Identitaeten in der formalen Komplexifizierung (a,b in C^2),
   W7-W10 Frame-Identitaeten, Frames fix, C tauscht M/T, W11 Zahlen. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, {x[[1]] y[[1]]}, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
ee = IdentityMatrix[16];
L8 = Transpose[Table[mul[ee[[9]], ee[[k]]], {k, 16}]]; R8 = Transpose[Table[mul[ee[[k]], ee[[9]]], {k, 16}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16; Gd = -(L8 + R8)/2;
res = {};
ap[s__] := AppendTo[res, StringRiffle[ToString /@ {s}, " "]];

ap["W1 reelle Einschraenkungen auf V (Zeilen/Spalten e0,e8):"];
aps[M_] := FullSimplify[M[[{1, 9}, {1, 9}]]];
ap["  JB|V = ", aps[JB], "   (soll {{0,1},{1,0}})"];
ap["  C|V  = ", aps[C16], "   (soll {{1,0},{0,-1}})"];
ap["  G|V  = ", aps[Gd], "   (soll {{0,1},{-1,0}})"];
ap["  JB e0 = e8: ", JB . ee[[1]] === ee[[9]], ";  JB e8 = e0: ", FullSimplify[JB . ee[[9]]] === ee[[1]],
   ";  C e8 = -e8: ", C16 . ee[[9]] === -ee[[9]], ";  G^2|V = -Id: ", aps[Gd . Gd] === -IdentityMatrix[2]];

Clear[x, y, u, vv, chi, th, b, bsym, eps, gL, al];
a = x + I y; b = u + I vv;
Dct[p_, q_] := {2 Re[Conjugate[p] q], Abs[p]^2 - Abs[q]^2, 2 Abs[Im[Conjugate[p] q]]};
ap["W2 Norm-Identitaet b_C^2+b_S^2+4(Im ab*)^2-(|a|^2+|b|^2)^2 = ",
   FullSimplify[(2 Re[Conjugate[a] b])^2 + (Abs[a]^2 - Abs[b]^2)^2 + (2 Im[Conjugate[a] b])^2 - (Abs[a]^2 + Abs[b]^2)^2, Assumptions -> {x, y, u, vv} ∈ Reals]];
fam = {1, Exp[I chi]}/Sqrt[2];
ap["W3 Familie -> Woerterbuch: ", FullSimplify[Dct @@ fam, Assumptions -> 0 <= chi <= Pi], "   (soll {Cos[chi],0,Sin[chi]})"];
SX = {{0, 1}, {1, 0}}; SZ = DiagonalMatrix[{1, -1}]; Rt[t_] := {{Cos[t], Sin[t]}, {-Sin[t], Cos[t]}};
ap["W4 J_B: D(SX.{a,b}) - (b_C,-b_S,b_3) = ",
   FullSimplify[Dct @@ (SX . {a, b}) - {2 Re[Conjugate[a] b], -(Abs[a]^2 - Abs[b]^2), 2 Abs[Im[Conjugate[a] b]]}, Assumptions -> {x, y, u, vv} ∈ Reals]];
ap["W5 e^{th G}: D(Rt[th].{a,b}) - R_b3(2th).D({a,b}) = ",
   FullSimplify[Dct @@ (Rt[th] . {a, b}) - {2 Re[Conjugate[a] b] Cos[2 th] - (Abs[a]^2 - Abs[b]^2) Sin[2 th],
     2 Re[Conjugate[a] b] Sin[2 th] + (Abs[a]^2 - Abs[b]^2) Cos[2 th], 2 Abs[Im[Conjugate[a] b]]}, Assumptions -> {x, y, u, vv} ∈ Reals]];
ap["W6 C: D(SZ.{a,b}) - (-b_C,b_S,b_3) = ",
   FullSimplify[Dct @@ (SZ . {a, b}) - {-2 Re[Conjugate[a] b], Abs[a]^2 - Abs[b]^2, 2 Abs[Im[Conjugate[a] b]]}, Assumptions -> {x, y, u, vv} ∈ Reals]];

bsym = 5494056/10000000; eps = ArcTanh[bsym]; gL = Cosh[2 eps]; al = ArcTan[bsym];
ap["W7 Identitaeten exakt: Cos[2 ArcTan[b]]-(1-b^2)/(1+b^2) = ",
   FullSimplify[Cos[2 ArcTan[b]] - (1 - b^2)/(1 + b^2), Assumptions -> b > 0], ";  (1-Tanh[u]^2)/(1+Tanh[u]^2)-Sech[2u] = ",
   FullSimplify[(1 - Tanh[u]^2)/(1 + Tanh[u]^2) - Sech[2 u], Assumptions -> u ∈ Reals], ";  2Tanh[u]/(1+Tanh[u]^2)-Tanh[2u] = ",
   FullSimplify[2 Tanh[u]/(1 + Tanh[u]^2) - Tanh[2 u], Assumptions -> u ∈ Reals]];
fr = {{1, 0, 0}, {1/gL, 0, Tanh[2 eps]}, {0, 0, 1}, {-1/gL, 0, Tanh[2 eps]}};
chs = {0, 2 al, Pi/2, Pi - 2 al};
difs = Table[FullSimplify[Dct @@ ({1, Exp[I chs[[j]]]}/Sqrt[2]) - fr[[j]], Assumptions -> 0 < bsym < 1], {j, 4}];
ap["W8 Frames bei chi in {0,2alpha,Pi/2,Pi-2alpha}, Reste: ", difs, "  alle {0,0,0}: ", And @@ Flatten[difs == 0]];
fix = Table[FullSimplify[Dct @@ (SX . ({1, Exp[I chs[[j]]]}/Sqrt[2])) - fr[[j]], Assumptions -> 0 < bsym < 1], {j, 4}];
ap["W9 J_B fixt alle vier Frames, Reste: ", fix, "  alle Null: ", And @@ (# === {0, 0, 0} & /@ fix)];
ap["W10 C(M) = T: ", FullSimplify[Dct @@ (SZ . ({1, Exp[I 2 al]}/Sqrt[2])) - fr[[4]], Assumptions -> 0 < bsym < 1] === {0, 0, 0},
   ";  C(R) = Gegenpol: ", FullSimplify[Dct @@ (SZ . {1, 1}/Sqrt[2])] === {-1, 0, 0}];
ap["W11 Zahlen (N vor Sort): gamma_L = ", N[gL, 10], "; 1/gamma_L = ", N[1/gL, 10], "; chi_M = 2alpha = ",
   N[2 al/Degree, 10], " Grad; tanh 2eps = ", N[Tanh[2 eps], 10], "; Populationen = ", N[{1, bsym^2}/(1 + bsym^2), 10]];

out = StringRiffle[res, "\n"];
Put[out, "C:/Users/marcb/OneDrive/Dokumente/Quantum Sphera/run/k855b_out.txt"];
Print[out];
