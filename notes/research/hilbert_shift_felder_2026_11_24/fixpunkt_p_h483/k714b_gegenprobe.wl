(* k714b Gegenprobe H483, Wolfram Language (WolframLanguageEvaluator, zustandslos). Zwei Stuecke, getrennt ausgefuehrt.
   Stueck 1: K1, K3(a)-(d); Stueck 2: K4 (k<=6), K5, K6 (Summe bis k=120). Wortlaut der Ausgaben: k714b_out.txt.
   Nicht umgesetzt in Wolfram: K2 (numerische Cayley-Dickson-Uebertragung, nur Python k714). *)

(* ===== Stueck 1 ===== *)
rep[k_, u_] := Transpose[Table[Module[{m = x0^(k - i) xe^i, ux = u . {x0, xe}}, Coefficient[Expand[-(D[m, x0] ux[[1]] + D[m, xe] ux[[2]])], #] & /@ Table[x0^(k - r) xe^r, {r, 0, k}]], {i, 0, k}]];
mI = {{0, -1}, {1, 0}}; mJ = {{1, 0}, {0, -1}}; mK = {{0, 1}, {1, 0}};
tdot[B_, tau_] := B[[2, 1]] + (B[[2, 2]] - B[[1, 1]]) tau - B[[1, 2]] tau^2;
Do[Print["K1 Konv Punkt, Vorzeichen ", sg, ": Faktoren (i,j,k) = ", {Simplify[sg tdot[mI, sg t]/((1 + t^2)/2)], Simplify[sg tdot[mJ, sg t]/t], Simplify[sg tdot[mK, sg t]/((1 - t^2)/2)]}], {sg, {1, -1}}];
vf[a_, b_] := Expand[a D[b, t] - b D[a, t]];
Print["K1 Kommutatoren V: ", {Expand[vf[(1 + t^2)/2, t] - (1 - t^2)/2], Expand[vf[t, (1 - t^2)/2] + (1 + t^2)/2], Expand[vf[(1 - t^2)/2, (1 + t^2)/2] - t]}];
Print["K1 Matrix-Kommutatoren [i,j]-2k, [j,k]+2i, [k,i]-2j: ", {mI . mJ - mJ . mI - 2 mK, mJ . mK - mK . mJ + 2 mI, mK . mI - mI . mK - 2 mJ}];
Nt = {{-t0, 1}, {-t0^2, t0}};
Print["N^2 = ", Expand[Nt . Nt], "; N.(1,t0) = ", Nt . {1, t0}, "; Vektorfeld t: ", Factor[tdot[Nt, t]]];
Do[Module[{f = (xe - t0 x0)^k, ux = Nt . {x0, xe}}, Print["K1 k=", k, ": rho(N)(xe-t0 x0)^k = ", Expand[-(D[f, x0] ux[[1]] + D[f, xe] ux[[2]])], "; dim ker bei t0=3/11: ", Length[NullSpace[rep[k, Nt /. t0 -> 3/11]]], ", t0=0:", Length[NullSpace[rep[k, Nt /. t0 -> 0]]], ", t0=1:", Length[NullSpace[rep[k, Nt /. t0 -> 1]]], ", t0=I:", Length[NullSpace[rep[k, Nt /. t0 -> I]]], "; Kernpoly(3/11) ~ ", Factor[Table[x0^(k - i) xe^i, {i, 0, k}] . First[NullSpace[rep[k, Nt /. t0 -> 3/11]]]]]], {k, 1, 8}];
Do[Print["K1 K+I k=", k, " dim ker=", Length[NullSpace[rep[k, mK + mI]]], " Kern: ", Factor[Table[x0^(k - i) xe^i, {i, 0, k}] . First[NullSpace[rep[k, mK + mI]]]]], {k, {1, 2, 3}}];
sw[f_] := f /. {x0 -> xe, xe -> x0};
Do[Module[{p = (x0 + s xe)^k, q, mins, gg},
 q = Expand[sw[p]];
 With[{a = Table[Coefficient[Expand[p], x0^(k - i) xe^i], {i, 0, k}], b = Table[Coefficient[Expand[q], x0^(k - i) xe^i], {i, 0, k}]},
 mins = Flatten[Table[a[[i]] b[[j]] - a[[j]] b[[i]], {i, 1, k + 1}, {j, i + 1, k + 1}]];
 gg = PolynomialGCD @@ (Expand /@ mins);
 Print["K3a k=", k, ": ggT Minoren = ", Factor[gg], "; Nullstellen s: ", Solve[gg == 0, s], "; s=oo (xe^k vs x0^k) fest: ", Expand[sw[xe^k]] === xe^k]]], {k, 1, 8}];
Do[Print["K3b k=", k, ": dim(+1) = ", Count[Eigenvalues[Transpose[Table[UnitVector[k + 1, k + 1 - i], {i, 0, k}]]], 1], ", dim(-1) = ", Count[Eigenvalues[Transpose[Table[UnitVector[k + 1, k + 1 - i], {i, 0, k}]]], -1]], {k, 1, 8}];
Print["K3c kappa (xe->-xe): ", Solve[(-s) == s, s], " und oo; J_B: ", Solve[1/s == s, s], "; kappa.J_B (s -> -1/s): ", Solve[-1/s == s, s]];
lf[s_, k_] := If[s === oo, xe^k, (x0 + s xe)^k];
Do[Print["K3d s=", s0, ": ", Table[Module[{f = Expand[lf[s0, k]], r, lam}, r = Expand[xe D[f, x0] - x0 D[f, xe]]; lam = If[r === 0, 0, Simplify[(r /. {x0 -> 1, xe -> 0})/(f /. {x0 -> 1, xe -> 0})]]; {k, "Eig rho(i): ", If[Expand[r - lam f] === 0, lam, None], "harm: ", Expand[D[f, {x0, 2}] + D[f, {xe, 2}]] === 0, "Welle: ", Expand[D[f, {x0, 2}] - D[f, {xe, 2}]] === 0}], {k, 1, 4}]], {s0, {0, oo, 1, -1, I, -I}}];

(* ===== Stueck 2 ===== *)
rep[k_, u_] := Transpose[Table[Module[{m = x0^(k - i) xe^i, ux = u . {x0, xe}}, Coefficient[Expand[-(D[m, x0] ux[[1]] + D[m, xe] ux[[2]])], #] & /@ Table[x0^(k - r) xe^r, {r, 0, k}]], {i, 0, k}]];
mI = {{0, -1}, {1, 0}}; mJ = {{1, 0}, {0, -1}}; mK = {{0, 1}, {1, 0}};
Do[Module[{p = Expand[(x0 + sg xe)^k /. {x0 -> (w + wb)/2, xe -> (w - wb)/(2 I)}], cs, tot},
  cs = Table[Coefficient[p, w^a wb^(k - a)], {a, 0, k}]; tot = Total[Abs[cs]^2];
  Print["K4 (x0 ", If[sg > 0, "+", "-"], " xe)^k, k=", k, ": c_a = ", cs, "; besetzt ", Count[cs, c_ /; c =!= 0], "/", k + 1, "; |c|^2/Summe = ", Abs[cs]^2/tot]], {sg, {1, -1}}, {k, 1, 6}];
Do[Print["K5b k=", k, ": dim ker Schub = ", Length[NullSpace[rep[k, mK]]], "; dim ker Drehung = ", Length[NullSpace[rep[k, mI]]], "; dim ker Dehnung = ", Length[NullSpace[rep[k, mJ]]]], {k, 1, 8}];
kmax = 120; fx[k_] := Sqrt[k (k + 2)]/Sqrt[3];
zb[Nf_] := Module[{x, sol, g}, sol = x /. FindRoot[Sum[Nf[k] x^fx[k], {k, 1, kmax}] == 1, {x, 0.3, 0.1, 0.99}, WorkingPrecision -> 30, MaxIterations -> 200]; g = -Log[2, sol]; {N[sol, 10], N[g, 10], N[Sqrt[(g - 1)/(g + 1)], 10]}];
Print["K5a/K6 N=2 (kmax=120) {x, gamma, beta}: ", zb[2 &]];
Print["K6 N=k+1: ", zb[(# + 1) &]];
Print["K5b N = Schub + Drehung (2 bei geradem k): ", zb[If[EvenQ[#], 2, 0] &]];
Print["K5b N = Schub allein (1 bei geradem k): ", zb[If[EvenQ[#], 1, 0] &]];
Do[Print["K5a Rang ", nm[[1]], ": ", Table[MatrixRank[{CoefficientList[(x0 + nm[[2, 1]] xe)^k, {x0, xe}] // Flatten, CoefficientList[(x0 + nm[[2, 2]] xe)^k, {x0, xe}] // Flatten}], {k, 1, 6}]], {nm, {{"{1,-1}", {1, -1}}, {"{M,T}", {5494056/10^7, 10^7/5494056}}, {"{i,-i}", {I, -I}}}}];
