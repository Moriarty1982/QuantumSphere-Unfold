(* k754b: Gegenprobe Wolfram (ausgefuehrt ueber den Wolfram-MCP-Evaluator, 07.12.2026) *)
xM = x /. FindRoot[Sum[2 Exp[-x Sqrt[n/2 (n/2 + 1)]], {n, 1, 3000}] == 1, {x, 149/100}, WorkingPrecision -> 40];
gL = (xM/(2 Pi))/(Log[2]/(Pi Sqrt[3]));
hor[mu_] := Sort[Select[r /. NSolve[r^3 - r + 2 mu/(3 Sqrt[3]) == 0, r, WorkingPrecision -> 40], Re[#] > 0 &] // Re];
ratA[mu_?NumericQ] := (hor[mu][[2]]/hor[mu][[1]])^2;
ratT[mu_?NumericQ] := Module[{M = mu/(3 Sqrt[3]), h = hor[mu]}, Abs[2 M/h[[1]]^2 - 2 h[[1]]]/Abs[2 M/h[[2]]^2 - 2 h[[2]]]];
muA = m /. FindRoot[ratA[m] == gL, {m, 95/100, 97/100}, WorkingPrecision -> 30];
muT = m /. FindRoot[ratT[m] == gL, {m, 74/100, 76/100}, WorkingPrecision -> 30];
t34 = ratT[3/4];
d = Abs[muT - 3/4]/(3/4);
tg = Union[Flatten[Table[p/q, {q, 1, 4}, {p, 1, 10 q}]]];
fT[mu_] := Module[{a = ArcCos[-mu], rb, rc, M = mu/(3 Sqrt[3.])}, rc = 2/Sqrt[3.] Cos[a/3]; rb = 2/Sqrt[3.] Cos[(a + 4 Pi)/3]; {(rc/rb)^2, Abs[2 M/rb^2 - 2 rb]/Abs[2 M/rc^2 - 2 rc]}];
(* Mass der g in [1.5, 2.5] mit Treffer (Fenster im mu-Raum auf g abgebildet), G2, q <= 4 *)
len[k_] := Total[Table[If[t < 1, Module[{lo = fT[t (1 + d)][[k]], hi = fT[t (1 - d)][[k]]}, Max[0, Min[hi, 2.5] - Max[lo, 1.5]]], 0], {t, N[tg]}]];
Print[{N[gL, 12], N[muA, 12], N[muT, 12], N[d, 6], N[t34, 15], N[(t34 - gL)/gL, 6], len[1], len[2], len[1] + len[2]}]
