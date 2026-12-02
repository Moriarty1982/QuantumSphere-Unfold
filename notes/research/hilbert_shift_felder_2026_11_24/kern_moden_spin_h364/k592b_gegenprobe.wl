(* k592b / H364: Gegenprobe in Wolfram Language, exakt. Wandprodukt (a,b)(c,d) = (ac + g conj(d) b, d a + b conj(c)). *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_, gs_] := If[Length[x] == 1, x*y,
   Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
    a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c, in] + g*mul[cj[d], b, in], mul[d, a, in] + mul[b, cj[c], in]]]];
lm[v_, gs_] := Transpose[Table[mul[v, UnitVector[Length[v], j], gs], {j, Length[v]}]];
rm[v_, gs_] := Transpose[Table[mul[UnitVector[Length[v], j], v, gs], {j, Length[v]}]];
co[a_, b_] := a . b - b . a;
vf[m_, f_, xs_] := Expand[(m . xs) . D[f, {xs}]];
cas[gens_, f_, xs_] := Expand[-Total[vf[#, vf[#, f, xs], xs] & /@ gens]];
Do[Module[{nn = 2^n, gs, h, e, xs, w0, w1, res},
   gs = ConstantArray[-1, n]; h = nn/2; e = UnitVector[nn, h + 1]; xs = Array[x, nn];
   w0 = x[1] - I x[h + 1]; w1 = I x[3] + x[h + 3];
   Print["Dimension ", nn, ": w0 Eigenfunktion von G mit ", Simplify[vf[-lm[e, gs]/2 - rm[e, gs], w0, xs]/w0],
     ", w1 mit ", Simplify[vf[-lm[e, gs]/2 - rm[e, gs], w1, xs]/w1]];
   Do[Module[{fn = If[side == "L", lm, rm], a, b, c, ok},
      res = Table[If[u == h + 1, Nothing,
         a = fn[e, gs]/2; b = fn[UnitVector[nn, u], gs]/2; c = co[a, b];
         ok = (co[b, c] === a) && (co[c, a] === b);
         {u - 1, ok, If[ok, Table[{Expand[cas[{a, b, c}, w0^k, xs] - k (k + 2)/4 w0^k] === 0,
               Expand[cas[{a, b, c}, w1^k, xs] - k (k + 2)/4 w1^k] === 0}, {k, 1, 3}], {}]}], {u, 2, nn}];
      Print["  ", side, ": su(2) geschlossen fuer ", Count[res, {_, True, _}], " von ", Length[res],
       " u; Kern und Richtung rein (k=1..3) fuer ", Count[res, {_, True, t_} /; AllTrue[Flatten[t], TrueQ]], " u"]], {side, {"L", "R"}}];
   Module[{a = lm[UnitVector[nn, 2], gs]/2, b = lm[UnitVector[nn, 3], gs]/2, c},
    c = co[a, b];
    Print["  ohne e (L(e_1), L(e_2)): geschlossen ", (co[b, c] === a) && (co[c, a] === b), "; C w0^2 - 2 w0^2 = ",
      cas[{a, b, c}, w0^2, xs] - 2 w0^2]]], {n, 2, 4}];
