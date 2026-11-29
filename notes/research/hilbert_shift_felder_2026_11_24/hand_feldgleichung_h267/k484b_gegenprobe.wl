(* k484b (Gegenprobe H267): G = -1/2 L(e8) - R(e8) auf Kern und Kopien-Richtungen symbolisch; Kernphase von C exakt.
   Aufruf: wolframscript -file k484b_gegenprobe.wl > k484b_out.txt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
ml[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, x y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[ml[a, c] - ml[cj[d], b], ml[d, a] + ml[b, cj[c]]]]];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
e8v = UnitVector[16, 9]; one = UnitVector[16, 1];
g[x_] := -1/2 ml[e8v, x] - ml[x, e8v];
pv = Join[{0}, Array[p, 7]]; x = uu[t, pv];
Print["T1: G(1) + 3/2 L(e8)1 = ", Union[g[one] + 3/2 ml[e8v, one]], ";  G(e8) + 3/2 L(e8)e8 = ", Union[g[e8v] + 3/2 ml[e8v, e8v]]];
Print["T1: G(u_theta(p)) - 1/2 L(e8)u_theta(p) = ", Union[Simplify[g[x] - 1/2 ml[e8v, x]]], " (p, theta symbolisch)"];
Print["T3: C01 C12 C20 / |...| = ", FullSimplify[Module[{T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}, C}, C = IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T); C[[1, 2]] C[[2, 3]] C[[3, 1]]/(r^3/(2 Sqrt[2]))], r > 0]];
