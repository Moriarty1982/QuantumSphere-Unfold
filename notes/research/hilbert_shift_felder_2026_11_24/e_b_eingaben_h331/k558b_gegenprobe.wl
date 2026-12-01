(* k558b: Gegenprobe zu k558 und k558c (Test H331), Wolfram Language; eigenes Produkt; Stichproben mit 30 Stellen, Lichtgerade mit Maschinenzahlen *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
gm = -ll[8]/2 - rr[8];
nn = {1, 2, 4};
vk[k_] := {1, 9, nn[[k + 1]] + 1, nn[[k + 1]] + 9};
xop[x_] := If[x == "R8", rr[8], ll[8]]; pop[p_, k_] := If[p == "Rn", rr[nn[[k + 1]]], ll[nn[[k + 1]]]];
wz[x_, p_, th_, e_, b_, prec_] := Sort[Table[Module[{ix = vk[k], a, f, ph = 2 Pi k/3},
     a = (gm + b xop[x] + I e pop[p, k])[[ix, ix]];
     f = MatrixExp[N[th a, prec]] . N[{1, 0, Cos[ph], Sin[ph]}, prec]; Abs[f[[1]] + f[[3]]]], {k, 0, 2}]];
vh[w_] := {w[[2]]^2/w[[1]]^2, w[[3]]^2/w[[2]]^2, Total[w^2]/Total[w]^2};
Print["=== Teil A ==="];
Print["V_k fest fuer G, R8, L8, R(n), L(n), n = 1, 2, 4: ", And @@ Flatten[Table[Module[{ix = vk[k], rest}, rest = Complement[Range[16], ix];
     Table[m[[rest, ix]] == ConstantArray[0, {12, 4}], {m, {gm, rr[8], ll[8], rr[nn[[k + 1]]], ll[nn[[k + 1]]]}}]], {k, 0, 2}]]];
Print["E = B = 0, theta = pi/6: Wurzeln ", InputForm[N[wz["R8", "Rn", Pi/6, 0, 0, 30], 6]], ", K = ", InputForm[N[With[{w = wz["R8", "Rn", Pi/6, 0, 0, 30]}, Total[w^2]/Total[w]^2], 6]]];
Print["E = 0, B = 1/2, X = R8, theta = pi/6: Wurzeln ", InputForm[N[wz["R8", "Rn", Pi/6, 0, 1/2, 30], 6]]];
Print["=== Teil B (Stichproben; {m2/m1, m3/m2, K}) ==="];
Print["Up PDG, R8, Rn, pi/3, E = -0.025362, B = -2.425995: ", InputForm[N[vh[wz["R8", "Rn", Pi/3, -25362/1000000, -2425995/1000000, 30]], 6]]];
Print["Up MZ, R8, Rn, pi/3, E = -0.018341, B = -2.448359: ", InputForm[N[vh[wz["R8", "Rn", Pi/3, -18341/1000000, -2448359/1000000, 30]], 6]]];
Print["Down PDG, R8, Rn, pi/3, E = +0.027481, B = +0.386020: ", InputForm[N[vh[wz["R8", "Rn", Pi/3, 27481/1000000, 386020/1000000, 30]], 6]]];
Print["Down MZ, L8, Ln, pi/6, E = +0.050642, B = -0.710249: ", InputForm[N[vh[wz["L8", "Ln", Pi/6, 50642/1000000, -710249/1000000, 30]], 6]]];
Print["Ziele: Up PDG {589.35, 135.43}, Up MZ {505.68, 271.63}, Down PDG {19.894, 44.738}, Down MZ {19.870, 53.268}"];
Print["nachgeschaerft (FindRoot, nur numerische Auswertung), Up PDG: "];
ff[e_?NumericQ, b_?NumericQ] := Module[{v = vh[wz["R8", "Rn", Pi/3, e, b, 30]]}, {Log[v[[1]]] - Log[12730/216*10], Log[v[[2]]] - Log[1724/12730*1000]}];
sol = FindRoot[ff[e, b], {{e, -253/10000, -254/10000}, {b, -2426/1000, -2425/1000}}, WorkingPrecision -> 20, MaxIterations -> 200];
Print["  ", InputForm[N[{e, b} /. sol, 8]], "; Rest ", InputForm[N[Norm[ff[e /. sol, b /. sol]], 3]]];
Print["Stichproben zweiter Lauf:"];
Print["Up PDG, R8, Rn, pi/3, E = -0.002972, B = +0.431991: ", InputForm[N[vh[wz["R8", "Rn", Pi/3, -2972/1000000, 431991/1000000, 30]], 6]]];
Print["Up PDG, L8, Ln, pi/6, E = -0.005943, B = -0.636018: ", InputForm[N[vh[wz["L8", "Ln", Pi/6, -5943/1000000, -636018/1000000, 30]], 6]]];
Print["Up PDG, R8, Ln, pi/3, E = +0.005646, B = +2.425895: ", InputForm[N[vh[wz["R8", "Ln", Pi/3, 5646/1000000, 2425895/1000000, 30]], 6]]];
Print["=== Teil C / k558c: Lichtgerade E = B ==="];
bl = Range[-3, 3, 1/2000];
Do[Module[{vals = Table[Quiet[vh[wz[v[[1]], v[[2]], v[[3]], b, b, MachinePrecision]][[2]]], {b, bl}], mx},
   mx = Max[Select[vals, NumericQ[#] && # < 10^20 &]];
   Print["  X = ", v[[1]], ", Psi = ", v[[2]], ", theta = ", InputForm[v[[3]]], ": m3/m2 hoechstens ", InputForm[N[mx, 5]], " bei B = ", InputForm[N[bl[[First[FirstPosition[vals, mx]]]], 5]]]],
  {v, {{"L8", "Ln", Pi/6}, {"R8", "Ln", Pi/3}, {"R8", "Rn", Pi/3}}}];
Print["=== Teil D (Stichprobe): Up PDG unter (E, -B), theta_Down = pi/3 ==="];
Print["  {m2/m1, m3/m2, K} = ", InputForm[N[vh[wz["R8", "Rn", Pi/3, -25362/1000000, 2425995/1000000, 30]], 6]], "; Ziel Down PDG {19.894, 44.738}"];
