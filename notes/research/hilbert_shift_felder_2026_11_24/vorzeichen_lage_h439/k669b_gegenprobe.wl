(* H439 / k669b: Gegenprobe in Wolfram Language (symbolisch/exakt). Ausfuehrung ueber den Wolfram-Evaluator; Ausgabe in k669b_out.txt *)
E3 = {Ex, Ey, Ez}; B3 = {Bx, By, Bz}; e3 = {ex, ey, ez};
$Assumptions = Element[{Ex, Ey, Ez, Bx, By, Bz, ex, ey, ez}, Reals];
obs = {{"S_A.e", Function[{E, B, e}, Cross[E, B].e]}, {"B_A.e", Function[{E, B, e}, B.e]},
   {"E_A.e", Function[{E, B, e}, E.e]}, {"E_A.B_A", Function[{E, B, e}, E.B]},
   {"r_A ~ E^2-B^2", Function[{E, B, e}, E.E - B.B]}};
opl = {{"P", Function[{E, B, e}, {-E, B, -e}]}, {"Th", Function[{E, B, e}, {E, -B, e}]},
   {"C", Function[{E, B, e}, {-E, -B, e}]}, {"JB", Function[{E, B, e}, {B, E, e}]},
   {"D", Function[{E, B, e}, {-B, E, e}]}};
par[f_, op_] := Module[{a = f[E3, B3, e3], b = f @@ op[E3, B3, e3]},
  If[Simplify[b - a] === 0, 1, If[Simplify[b + a] === 0, -1, "tauscht"]]];
Print["T1 Paritaeten, Spalten (P, Th, C, JB, D):"];
tab = Table[{o[[1]], Table[par[o[[2]], p[[2]]], {p, opl}]}, {o, obs}];
Scan[Print["  ", #[[1]], " : ", #[[2]]] &, tab];
(* Produkte *)
hv = {-1, 1, 1, 1}; sv = {1, -1, 1, 1};
rv = tab[[5, 2, {1, 2, 3, 4}]]; Sv = tab[[1, 2, {1, 2, 3, 4}]];
Print["Vektoren (P,Th,C,JB): h=", hv, " s=", sv, " r_A=", rv, " S.e=", Sv];
prods = Flatten[Table[{StringRiffle[Pick[{"h", "s", "r_A"}, {a, b, c}, 1], "*"],
     hv^a sv^b rv^c}, {a, 0, 1}, {b, 0, 1}, {c, 0, 1}], 2];
Print["Produkte mit Paritaet = S.e: ", Select[prods, #[[2]] === Sv &][[All, 1]], "  (leerer Name = 1)"];
(* T2 *)
JBf[{x_, y_}] := {y, x};
Print["T2 JB^2 = 1: ", JBf[JBf[{E3, B3}]] === {E3, B3}];
bt = 2 b/(1 + b^2); u = 1; b3sym = 2 b/(1 + b^2); (* b3 u = 2|S| fuer M, |E|^2+|B|^2 = 1 *)
EM = {1, 0, 0}/Sqrt[1 + b^2]; BM = {0, b, 0}/Sqrt[1 + b^2];
SM = Simplify[Cross[EM, BM], b > 0]; Print["S_M = ", SM, " ; u_M = ", Simplify[EM.EM + BM.BM]];
ehat = {Sin[th], 0, Cos[th]};
dSA = Simplify[Cross[BM, EM] - Cross[EM, BM], b > 0];
Print["dS_A (Sprung 1) = ", dSA, " ; dS_A.e = ", Simplify[dSA.ehat, b > 0], " ; = -b3 u cos(th) mit b3=2b/(1+b^2): ",
  Simplify[dSA.ehat + b3sym Cos[th], b > 0]];
dSA2 = Simplify[Cross[EM, BM] - Cross[BM, EM], b > 0];
Print["Sprung+Ruecksprung: Summe dS_A = ", Simplify[dSA + dSA2], " ; dS_B = -dS_A: Summe ", Simplify[-(dSA + dSA2)]];
Print["Gesamtimpuls A+B je Sprung: ", Simplify[dSA - dSA]];
Print["Kumulierter Impuls P_A(n), n=1..6 (symbolisch c = b3 u cos th): ", Table[If[OddQ[n], -c, 0], {n, 1, 6}]];
Print["Poisson: P(N(T) ungerade) = ", Simplify[Sum[Exp[-G T] (G T)^(2 k + 1)/(2 k + 1)!, {k, 0, Infinity}]]];
pOdd = (1 - Exp[-2 G T])/2;
Print["E[P_A] = ", Simplify[-c pOdd], " ; Var[P_A] = ", Simplify[c^2 pOdd (1 - pOdd)], " ; Limit T->inf Var = ", Limit[c^2 pOdd (1 - pOdd), T -> Infinity, Assumptions -> G > 0]];
(* T3 *)
Clear[b, t];
Vi = (1 + t^2)/2; Vk = (1 - t^2)/2; Vj = t;
vv = 2 b/(1 + b^2);
F = Vi - Vj/vv;
Print["T3 F = ", Factor[Simplify[F]]];
fp = Solve[F == 0, t]; Print["feste Punkte: ", fp];
Print["Steigung bei beta: ", Simplify[D[F, t] /. t -> b], " ; bei 1/beta: ", Simplify[D[F, t] /. t -> 1/b]];
Print["Vorzeichen Steigung bei beta=0.5494056: ", N[(D[F, t] /. t -> b) /. b -> 0.5494056], " ; bei 1/beta: ", N[(D[F, t] /. t -> 1/b) /. b -> 0.5494056]];
push[f_] := Simplify[(-1/t^2 f) /. t -> 1/t];
Print["J_*F = ", push[F], " ; J_*F + F = ", Simplify[push[F] + F], " (0 => J-ungerade)"];
Print["J_*Vi = ", push[Vi], " ; J_*Vk = ", push[Vk], " ; J_*Vj = ", push[Vj]];
Print["Vorzeichen dt/dtau zwischen beta und 1/beta (Test t=1, b=0.5494056): ", N[F /. {t -> 1, b -> 0.5494056}], " ; unter (a,c)->(-a,-c): ", N[-F /. {t -> 1, b -> 0.5494056}]];
Print["Bedingung dt/dtau<0 auf (beta,1/beta): ", Reduce[F < 0 && 0 < b < 1 && b < t < 1/b, t]];
Print["F(t) ist Skalar auf 1-dim. Mannigfaltigkeit: Tangentialraumdimension = ", 1, " ; Lie-Algebra-Parameter (a,b,c) = 3 Zahlen, keine Ortsrichtung."];
