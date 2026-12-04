(* k656b (H426): unabhaengige Gegenprobe der vier Welten, symbolisch im kanonischen Fall t = (e1,e2,e4). Ohne Urteil. *)
(* Cayley-Dickson-Konvention wie k655: mul(x,y) = {mul(a,c) - mul(conj d, b), mul(d,a) + mul(b, conj c)}; Indizes 0..15 -> 1..16 *)
cj[x_List] := Prepend[-Rest[x], First[x]];
mu[x_, y_] /; Length[x] == 1 := x y;
mu[x_List, y_List] := Module[{h = Length[x]/2, a, b, c, d},
  a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mu[a, c] - mu[cj[d], b], mu[d, a] + mu[b, cj[c]]]];
bas[i_] := UnitVector[16, i + 1];
uu[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
t = {bas[1], bas[2], bas[4]};
fld[dl_] := Table[uu[2 Pi k/3 - dl, t[[k + 1]]], {k, 0, 2}];
n3 = mu[mu[t[[1]], t[[2]]], t[[3]]];
word[o_, dl_] := Module[{U = fld[dl]}, mu[mu[U[[o[[1]] + 1]], U[[o[[2]] + 1]]], U[[o[[3]] + 1]]]];
kern[o_, dl_] := mu[n3, word[o, dl]];
Print["Massenamplituden 1+Sqrt2 Cos(2Pi k/3 - d), schwerste Generation (numerisch, d = -59..59 Grad Schritt 1): ",
  Union@Table[First@Ordering[N@Table[1 + Sqrt[2] Cos[2 Pi k/3 - d Degree], {k, 0, 2}], -1] - 1, {d, -59, 59}]];
ordc[1] = {0, 1, 2}; ordc[-1] = {0, 2, 1};
Do[
  v = FullSimplify[kern[ordc[sc], dl], Assumptions -> Element[dl, Reals]];
  Print["--- sign(c) = ", sc, ", Wort ((U", ordc[sc][[1]], "U", ordc[sc][[2]], ")U", ordc[sc][[3]], ")"];
  Print["Kernvektor (Komponenten 1 und 9, Rest): ", Simplify[{v[[1]], v[[9]]}], "; Rest = ", Simplify[Delete[v, {{1}, {9}}] // Flatten // Union]];
  c2 = FullSimplify[v[[1]]^2/(v[[1]]^2 + v[[9]]^2), Assumptions -> Element[dl, Reals]];
  Print["cos^2(psi) = ", c2, "  (|Kern|^2 = ", FullSimplify[v[[1]]^2 + v[[9]]^2], ")"];
  Print["psi(delta) = ", FullSimplify[ArcTan[v[[1]], v[[9]]], Assumptions -> -Pi/3 < dl < Pi/3]];
  Do[
    sol = Quiet@Solve[c2 == 1/2 && w[[1]] Degree < dl < w[[2]] Degree, dl, Reals];
    Print["  Fenster (", w[[1]], ",", w[[2]], ") Grad: cos^2 = 1/2 bei delta = ", sol, " = ", N[(dl /. sol)/Degree], " Grad"],
    {w, {{0, 60}, {-60, 0}}}];
  Print["  delta=15 Grad: cos^2 = ", Simplify[c2 /. dl -> 15 Degree], "; delta=-15 Grad: cos^2 = ", Simplify[c2 /. dl -> -15 Degree]],
  {sc, {1, -1}}];
(* Symmetrie (c,d)->(-c,-d), k->-k: t' = (e1,e4,e2) *)
tp = {bas[1], bas[4], bas[2]};
fldp[dl_] := Table[uu[2 Pi k/3 - dl, tp[[k + 1]]], {k, 0, 2}];
n3p = mu[mu[tp[[1]], tp[[2]]], tp[[3]]];
kernp[o_, dl_] := Module[{U = fldp[dl]}, mu[n3p, mu[mu[U[[o[[1]] + 1]], U[[o[[2]] + 1]]], U[[o[[3]] + 1]]]]];
vp = FullSimplify[kernp[ordc[-1], -dl], Assumptions -> Element[dl, Reals]];
v1 = FullSimplify[kern[ordc[1], dl], Assumptions -> Element[dl, Reals]];
Print["Symmetrie: Komponenten (c=+,d): ", {v1[[1]], v1[[9]]}, "; (c=-,-d,t'): ", {vp[[1]], vp[[9]]}];
Print["Differenz der Komponenten 1: ", Simplify[v1[[1]] - vp[[1]]], "; Summe der Komponenten 9: ", Simplify[v1[[9]] + vp[[9]]], "; Differenz Komponenten 9: ", Simplify[v1[[9]] - vp[[9]]]];
Print["cos^2-Differenz: ", Simplify[v1[[1]]^2 - vp[[1]]^2], "; Rest beider: ", Union[Flatten[Simplify[{Delete[v1, {{1}, {9}}], Delete[vp, {{1}, {9}}]}]]]];
Print["Ende k656b."]
