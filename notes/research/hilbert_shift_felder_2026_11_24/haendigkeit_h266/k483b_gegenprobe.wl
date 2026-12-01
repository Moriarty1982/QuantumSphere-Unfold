(* k483b (Gegenprobe H266): L(e8), R(e8) auf Kern und Kopien-Richtungen, symbolisch (p und theta symbolisch, eigene Cayley-Dickson-Implementierung).
   Aufruf: wolframscript -file k483b_gegenprobe.wl > k483b_out.txt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
ml[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, x y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[ml[a, c] - ml[cj[d], b], ml[d, a] + ml[b, cj[c]]]]];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
e8v = UnitVector[16, 9]; one = UnitVector[16, 1];
pv = Join[{0}, Array[p, 7]];
x = uu[t, pv];
Print["T1: Kern: L(e8)1 - R(e8)1 = ", Union[ml[e8v, one] - ml[one, e8v]], ", L(e8)e8 - R(e8)e8 = ", Union[ml[e8v, e8v] - ml[e8v, e8v]]];
Print["T1: Richtungen (p symbolisch, theta symbolisch): L(e8)u + R(e8)u = ", Union[Simplify[ml[e8v, x] + ml[x, e8v]]]];
Print["T1: L(e8)u_theta(p) - u_(theta - Pi/2)(p) = ", Union[Simplify[ml[e8v, x] - uu[t - Pi/2, pv]]]];
