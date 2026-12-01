(* k557b: Gegenprobe zu k557 und k557c (Test H330), Wolfram Language; Struktur exakt, Zahlen mit 30 Stellen; eigenes Produkt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
gm = -ll[8]/2 - rr[8];
nn = {1, 2, 4};
psi[var_, k_] := If[var == "V1", rr[nn[[k + 1]]], ll[nn[[k + 1]]]];
vk[k_] := {1, 9, nn[[k + 1]] + 1, nn[[k + 1]] + 9};
Print["=== Teil A ==="];
Do[Module[{gg = gm + g psi[var, 0], ix = vk[0], rest},
   rest = Complement[Range[16], ix];
   Print[var, ": schiefsymmetrisch: ", gg == -Transpose[gg], "; V_k fest: ", gg[[rest, ix]] == ConstantArray[0, {12, 4}],
    "; Quadrate der Frequenzen: ", InputForm[Union[FullSimplify[-Eigenvalues[gg[[ix, ix]]]^2, g > 0]]]]], {var, {"V1", "V2"}}];
Print["erwartet V1: (Sqrt[1+g^2] -+ 1/2)^2; V2: (Sqrt[1/4+g^2] -+ 1)^2"];
(* Wurzeln auf dem Block, numerisch mit 30 Stellen *)
wz[var_, th_, g_] := Table[Module[{ix = vk[k], f0, f, ph = 2 Pi k/3},
    f0 = {1, 0, Cos[ph], Sin[ph]};
    f = MatrixExp[N[th ((gm + g psi[var, k])[[ix, ix]]), 30]] . N[f0, 30]; f[[1]] + f[[3]]], {k, 0, 2}];
kenn[a_] := Module[{w = Sort[Abs[a]]}, {Total[w^2]/Total[w]^2, w[[2]]^2/w[[1]]^2, w[[3]]^2/w[[2]]^2}];
Print["g = 0, theta = pi/6: Wurzeln ", InputForm[N[Sort[Abs[wz["V1", Pi/6, 0]]], 6]], ", K = ", InputForm[N[kenn[wz["V1", Pi/6, 0]][[1]], 8]]];
Print["=== Teil B ==="];
gl = Range[-5, 5, 1/200];
Do[Module[{ks = Table[kenn[wz[v[[1]], v[[2]], g]][[1]], {g, gl}]},
   Print[v[[1]], ", theta = ", InputForm[v[[2]]], ": K von ", InputForm[N[Min[ks], 4]], " bis ", InputForm[N[Max[ks], 4]], " (g = ", InputForm[N[gl[[First[Ordering[ks, -1]]]], 4]], ")"]],
  {v, {{"V1", Pi/6}, {"V1", Pi/3}, {"V2", Pi/6}, {"V2", Pi/3}}}];
Print["Ziele K: Up PDG 0.8487, Down PDG 0.7313, Up MZ 0.8876, Down MZ 0.7478"];
Print["=== Teil C (Stichproben) ==="];
ff[var_, th_, t2_][g_?NumericQ] := Log[kenn[wz[var, th, g]][[3]]] - Log[t2];   (* nur numerisch auswerten: Sort braucht Zahlen *)
fit[var_, th_, t2_, g0_] := Module[{s = x /. FindRoot[ff[var, th, t2][x], {x, g0 - 1/500, g0 + 1/500}, WorkingPrecision -> 20, MaxIterations -> 200]}, {N[s, 7], N[kenn[wz[var, th, s]], 6]}];
Print["V2, pi/3, Down MZ (m3/m2 = 53.27), Start 0.531: ", InputForm[fit["V2", Pi/3, 1630/306*10, 531/1000]]];
Print["V2, pi/3, Down PDG (m3/m2 = 44.74), Start 0.551: ", InputForm[fit["V2", Pi/3, 4183/935*10, 551/1000]]];
Print["V2, pi/3, Down PDG, Start -4.230: ", InputForm[fit["V2", Pi/3, 4183/935*10, -4230/1000]]];
Print["V2, pi/3, Down PDG, Start -4.514: ", InputForm[fit["V2", Pi/3, 4183/935*10, -4514/1000]]];
Print["V1, pi/6, Down PDG, Start -0.386: ", InputForm[fit["V1", Pi/6, 4183/935*10, -386/1000]]];
Print["V2, pi/3, Up MZ (m3/m2 = 271.6), Start -4.379: ", InputForm[fit["V2", Pi/3, 967/356*100, -4379/1000]]];
Print["=== Nachtrag g = beta ==="];
Print["V2, pi/3, g = 0.5494056: Wurzeln ", InputForm[N[wz["V2", Pi/3, 5494056/10000000], 6]], "; {K, m2/m1, m3/m2} = ", InputForm[N[kenn[wz["V2", Pi/3, 5494056/10000000]], 6]]];
