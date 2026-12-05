(* k683b (H453): exakte Gegenprobe in Wolfram Language, kanonischer Fall (e1, e2, e4), s_Re = +1, delta0 = Pi/12.
   Der Dienst ist zustandslos: jeder Block (A, B1, B2) beginnt mit demselben Vorspann (Zeilen bis "(* ---- Ende Vorspann *)", aus k660b uebernommen).
   Block A: Teil A (K1): Generations-Felder = fields(order, j); Strom-Phasen exakt; Eindeutigkeit der 6 Klassen; H264-Rest.
   Block B1: Bahn (tau^k K_0 = K_k) fuer Reihenfolge g, nicht fuer g^-1; Spektrum von C_g(x) auf den Strom-Kopien; F'-Eigenwert.
   Block B2: Tabelle (j, x) -> c_F, Zweig, Vorzeichen; Brannen-Versatz. Ausgabe: k683b_out.txt (Print-Ausgaben). Hinweise: Warnung Symbol::undefined2 (lokale Namen) in A und B1; in B2 erscheint 'Pi/(6*Degree)' statt 30 (Degree bleibt symbolisch, Anzeige). Keine LeviCivita. *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
TT = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . TT);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
rot[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
imat = rot[Pi/2] - DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, 0], {i, 0, 15}]];
tN = {ee[1], ee[2], ee[4]};
pos[order_, c_] := If[order == "g", c, Mod[-c, 3]];
fieldsP[d_, order_, j_] := Table[uu[2 Pi (pos[order, c] + j)/3 - d, tN[[c + 1]]], {c, 0, 2}];
npr = Table[p[tN[[Mod[k + 1, 3] + 1]], tN[[Mod[k + 2, 3] + 1]]], {k, 0, 2}];
Kc[W_] := Table[(p[W[[Mod[k + 1, 3] + 1]], W[[Mod[k + 2, 3] + 1]]] - p[W[[Mod[k + 2, 3] + 1]], W[[Mod[k + 1, 3] + 1]]])/2, {k, 0, 2}];
ph[Kk_, n_] := ArcTan[Kk[[;; 8]] . n[[;; 8]], Kk[[9 ;;]] . n[[;; 8]]];
(* ---- Ende Vorspann *)

(* ===== Block A ===== *)
pr["=== k683b Block A: K1 exakt (kanonisch (e1,e2,e4), s_Re = +1) ==="];
pr["n'_k = p(n_(k+1), n_(k+2)): Index mit Vorzeichen (e_i = Position-1): ", Table[{First[Flatten[Position[npr[[k]], _?(# != 0 &)]]] - 1, Total[npr[[k]]]}, {k, 3}], "; Norm: ", Norm /@ npr];
genF[t_, eps_, d_] := Module[{out = ConstantArray[0, 3], c}, Do[c = Mod[eps g + t, 3]; out[[c + 1]] = uu[2 Pi g/3 - d, tN[[c + 1]]], {g, 0, 2}]; out];
tj[t_, eps_] := If[eps == 1, {"g", Mod[-t, 3]}, {"g^-1", Mod[t, 3]}];
pr["Generations-Felder (Generation g, Phase 2Pi g/3 - d, auf Kopie eps g + t) = fields(d, order, j), j = -eps t (g) bzw. +t (g^-1), symbolisch in d:"];
Do[Module[{o = tj[t, eps]}, pr["  (t, eps) = ", {t, eps}, " -> ", o, ": Differenz = 0: ", Simplify[TrigReduce[genF[t, eps, d] - fieldsP[d, o[[1]], o[[2]]]]] == ConstantArray[0, {3, 16}]]], {eps, {1, -1}}, {t, 0, 2}];
pr["Strom K_k = 1/2 [W_(k+1), W_(k+2)] bei d = Pi/12: Phase (Grad) auf n'_k, Betrag, Rest ausserhalb; Formel 2d + 2Pi(pos_k + j)/3:"];
rows = {};
Do[Module[{o = tj[t, eps], W, K, phs, form, ok},
  W = fieldsP[Pi/12, o[[1]], o[[2]]]; K = Kc[W];
  phs = Table[FullSimplify[ph[K[[k + 1]], npr[[k + 1]]]/Degree], {k, 0, 2}];
  ok = Table[Simplify[TrigReduce[K[[k + 1]] - uu[2 (Pi/12) + 2 Pi (pos[o[[1]], k] + o[[2]])/3, npr[[k + 1]]]]] == ConstantArray[0, 16], {k, 0, 2}];
  AppendTo[rows, phs];
  pr["  (t, eps) = ", {t, eps}, " ", o, ": Phasen [Grad] ", Mod[phs, 360], "; K_k = u(2d + 2Pi(pos+j)/3, n'_k) exakt fuer k = 0,1,2: ", ok]], {eps, {1, -1}}, {t, 0, 2}];
pr["Die 6 Phasentripel paarweise verschieden: ", Length[Union[Mod[#, 360] & /@ rows]] == 6];
pr["symbolisch in d, alle 6: K_k = u(2d + 2Pi(pos+j)/3, n'_k): ", And @@ Flatten[Table[Module[{o = tj[t, eps], W, K}, W = fieldsP[d, o[[1]], o[[2]]]; K = Kc[W];
   Table[Simplify[TrigReduce[K[[k + 1]] - uu[2 d + 2 Pi (pos[o[[1]], k] + o[[2]])/3, npr[[k + 1]]]]] == ConstantArray[0, 16], {k, 0, 2}]], {eps, {1, -1}}, {t, 0, 2}]]];
pr["H264 (Kommutatorformel) fuer die Generationen: J_g = 1/2[G_(g+1), G_(g+2)] liegt in Kopie eps g + t (Rest ausserhalb von n'_c, Betrag 1), t, eps alle:"];
pr[Table[Module[{G = Table[uu[2 Pi g/3 - Pi/12, tN[[Mod[eps g + t, 3] + 1]]], {g, 0, 2}], res}, res = Table[Module[{J = (p[G[[Mod[g + 1, 3] + 1]], G[[Mod[g + 2, 3] + 1]]] - p[G[[Mod[g + 2, 3] + 1]], G[[Mod[g + 1, 3] + 1]]])/2, c = Mod[eps g + t, 3], cc, ss},
   cc = J[[;; 8]] . npr[[c + 1]][[;; 8]]; ss = J[[9 ;;]] . npr[[c + 1]][[;; 8]]; {Simplify[Norm[J - Join[cc npr[[c + 1]][[;; 8]], ss npr[[c + 1]][[;; 8]]]]], Simplify[Sqrt[cc^2 + ss^2]]}], {g, 0, 2}]; {t, eps, res}], {eps, {1, -1}}, {t, 0, 2}]];

(* ===== Block B1 ===== *)
pr["=== k683b Block B1: Re-Strom-Kopien, Bahn, Spektrum, F'-Eigenwert (exakt) ==="];
img = Association[]; img[0] = ee[0]; img[1] = ee[2]; img[2] = ee[4]; img[4] = ee[1];
prod8[i_, j_] := Module[{v = p[ee[i], ee[j]], k}, k = First[Flatten[Position[v, _?(# != 0 &)]]]; {k - 1, v[[k]]}];
Do[Module[{r = prod8[pair[[1]], pair[[2]]]}, img[r[[1]]] = r[[2]] p[img[pair[[1]]], img[pair[[2]]]]], {pair, {{1, 2}, {1, 4}, {2, 4}}}];
Module[{r = prod8[1, 2], r2}, r2 = prod8[r[[1]], 4]; img[r2[[1]]] = r2[[2]] p[img[r[[1]]], img[4]]];
g8 = Transpose[Table[img[i][[;; 8]], {i, 0, 7}]];
g = ArrayFlatten[{{g8, 0}, {0, g8}}];
psi = rot[2 Pi/3]; tau = psi . g;
pr["g: e1->e2->e4->e1: ", {g . ee[1] == ee[2], g . ee[2] == ee[4], g . ee[4] == ee[1]}, "; g^3 = 1: ", MatrixPower[g, 3] == IdentityMatrix[16], "; g n'_k = n'_(k+1): ", Table[g . npr[[k]] == npr[[Mod[k, 3] + 1]], {k, 3}]];
pr["Bahn: tau^k K_0 = K_k (k = 1,2) exakt, Reihenfolge g, j = 0,1,2, d = Pi/12: ", Table[Module[{K = Kc[fieldsP[Pi/12, "g", j]]}, Simplify[TrigReduce[{tau . K[[1]] - K[[2]], tau . tau . K[[1]] - K[[3]]}]] == ConstantArray[0, {2, 16}]], {j, 0, 2}]];
pr["Bahn: tau^k K_0 = K_k, Reihenfolge g^-1, j = 0,1,2 (Erwartung False): ", Table[Module[{K = Kc[fieldsP[Pi/12, "g^-1", j]]}, Simplify[TrigReduce[{tau . K[[1]] - K[[2]], tau . tau . K[[1]] - K[[3]]}]] == ConstantArray[0, {2, 16}]], {j, 0, 2}]];
B6 = Transpose[Flatten[Table[{n, Join[ConstantArray[0, 8], n[[;; 8]]]}, {n, npr}], 1]];
cop[X_, dd_] := Module[{A = rot[dd] . X}, IdentityMatrix[16] + (A + Transpose[A])/Sqrt[2]];
Fp = (npr[[1]] + npr[[2]] + npr[[3]])/Sqrt[3];
pr["Spann(n'_k, I n'_k) invariant unter g und tau: ", Simplify[g . B6 - B6 . (Transpose[B6] . g . B6)] == ConstantArray[0, {16, 6}], ", ", Simplify[tau . B6 - B6 . (Transpose[B6] . tau . B6)] == ConstantArray[0, {16, 6}], "; g F' = F': ", g . Fp == Fp];
M6[dd_] := Transpose[B6] . cop[g, dd] . B6;
ampOf[j_] := Table[FullSimplify[1 + Sqrt[2] Cos[Pi/6 + 2 Pi (k + j)/3]], {k, 0, 2}];
pr["Kopien-Massen amp_k (j = 0): ", ampOf[0], " = ", N[ampOf[0], 6]];
xs = {Pi/6, Pi/2, 5 Pi/6, 7 Pi/6, 3 Pi/2, 11 Pi/6};
pr["Spektrum von C_g(x) auf dem Spann = (x - amp_k)^2-Produkt, fuer x in {30,90,150,210,270,330} Grad, j = 0,1,2 (Differenz des charakt. Polynoms = 0): ",
  Table[Table[Simplify[Expand[CharacteristicPolynomial[M6[x], z] - Product[(z - ampOf[j][[k]])^2, {k, 3}]]] === 0, {x, xs}], {j, 0, 2}]];
pr["Kontrolle: nicht-Loesungen x = 0, Pi/12, Pi/4, 2Pi/3 (j = 0) (Erwartung False): ", Table[Simplify[Expand[CharacteristicPolynomial[M6[x], z] - Product[(z - ampOf[0][[k]])^2, {k, 3}]]] === 0, {x, {0, Pi/12, Pi/4, 2 Pi/3}}]];
pr["F'-Eigenwert: C_g(x) F' = (1 + Sqrt2 Cos x) F', symbolisch in x: ", Simplify[cop[g, x] . Fp - (1 + Sqrt[2] Cos[x]) Fp] == ConstantArray[0, 16]];
pr["tau-Form: C_tau(x - 2Pi/3) = C_g(x), symbolisch in x: ", Simplify[TrigReduce[cop[tau, x - 2 Pi/3] - cop[g, x]]] == ConstantArray[0, {16, 16}]];

(* ===== Block B2 ===== *)
pr["=== k683b Block B2: Tabelle (j, x) -> c_F, Zweig, Vorzeichen, Brannen-Versatz (exakt, Reihenfolge g, s_Re = +1) ==="];
th[j_, k_] := Pi/6 + 2 Pi (k + j)/3;
amp[j_, k_] := FullSimplify[1 + Sqrt[2] Cos[th[j, k]]];
xs = {Pi/6, Pi/2, 5 Pi/6, 7 Pi/6, 3 Pi/2, 11 Pi/6};
sgnx[x_] := If[0 < Mod[x, 2 Pi] < Pi, 1, -1];
Do[Module[{rd = sgnx[th[j, 0]], rank = Ordering[Table[N[amp[j, k]^2], {k, 0, 2}]]},
  pr["j = ", j, ": Kopien-Phasen [Grad] ", Table[Mod[th[j, k]/Degree, 360], {k, 0, 2}], ", amp = ", Table[amp[j, k], {k, 0, 2}], ", Rang (Kopien nach amp^2 aufsteigend) ", rank - 1, ", Ablesung Kopie 0: Vorzeichen ", rd];
  Do[Module[{lam = 1 + Sqrt[2] Cos[x], cF, br, b, off},
    cF = First[Flatten[Position[Table[PossibleZeroQ[Simplify[amp[j, k] - lam]], {k, 0, 2}], True]]] - 1;
    br = If[IntegerQ[Simplify[(x - th[j, cF])/(2 Pi)]], "+", If[IntegerQ[Simplify[(x + th[j, cF])/(2 Pi)]], "-", "?"]];
    b = Table[First[Flatten[Position[Table[PossibleZeroQ[Simplify[amp[j, k] - (1 + Sqrt[2] Cos[x + 2 Pi bb/3])]], {bb, 0, 2}], True]]] - 1, {k, 0, 2}];
    off = Mod[b - {0, 1, 2}, 3];
    pr["   x = ", x/Degree, " Grad: F'-Eigenwert ", FullSimplify[lam], ", c_F = ", cF, ", Zweig ", br, ", Vorz. x ", sgnx[x], ", S8-R ", sgnx[x] == rd, ", S8-Im ", sgnx[x] == -1, ", Brannen-Index b_k = ", b, ", Versatz b_k - k = ", off, If[Length[Union[off]] == 1, " (einheitlich)", ""]]], {x, xs}]], {j, 0, 2}];
pr["Im-Vergleich (H430, kanonisch): Kopien-Phasen 345, 105, 225 Grad (= -Pi/12 + 2Pi k/3), x = 225 Grad: c_F = 2, Zweig +, b = {1,2,0}, Versatz {1,1,1}: "];
imAmp = Table[1 + Sqrt[2] Cos[-Pi/12 + 2 Pi k/3], {k, 0, 2}]; xi = 5 Pi/4;
pr["   b_k: ", Table[First[Flatten[Position[Table[PossibleZeroQ[Simplify[imAmp[[k + 1]] - (1 + Sqrt[2] Cos[xi + 2 Pi bb/3])]], {bb, 0, 2}], True]]] - 1, {k, 0, 2}], "; x = theta_2 (mod 2Pi): ", IntegerQ[Simplify[(xi - (-Pi/12 + 4 Pi/3))/(2 Pi)]]];
