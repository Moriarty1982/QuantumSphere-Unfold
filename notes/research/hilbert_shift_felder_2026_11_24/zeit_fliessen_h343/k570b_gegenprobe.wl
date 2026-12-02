(* k570b: Gegenprobe zu k570 (Test H343), exakt. Unabhaengig aufgebaut (Cayley-Dickson rekursiv, symbolische Zeit). *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
Lm[i_] := Transpose[Table[mul[e[i], e[j]], {j, 0, 15}]];
Rm[i_] := Transpose[Table[mul[e[j], e[i]], {j, 0, 15}]];
L8 = Lm[8]; R8 = Rm[8]; G = -L8/2 - R8; id = IdentityMatrix[16];
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; Km = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
out = {};
Block[{Print = (AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {##}]] &)},
 Print["== Grundkontrollen =="];
 Print["G + G^T = 0: ", G + Transpose[G] === 0 G, " | C G C = -G: ", Cm . G . Cm === -G, " | K G K = L8 + R8/2: ", Km . G . Km === L8 + R8/2];
 Print["Eigenwerte von -G^2 (Tally): ", Tally[Eigenvalues[-G . G]]];
 (* Teil A *)
 Print["== Teil A =="];
 S[t_] := MatrixExp[t G];
 f0 = Join[{2, 1, -3, 2, 5, -1, 4, 3}, ConstantArray[0, 8]];
 F = a S[c t] . f0 + b S[-c t] . f0; Fd = D[F, t]; GF = G . F;
 j = FullSimplify[Fd . GF]; n0 = (G . f0) . (G . f0);
 Print["Strom j = <F', G F> (gemischtes F0): ", j, " ; c (a^2 - b^2) n0 = ", Expand[c (a^2 - b^2) n0], " ; Rest: ", FullSimplify[j - c (a^2 - b^2) n0]];
 Print["Norm n(t) = <G F, G F>: ", FullSimplify[GF . GF]];
 fd = Join[{0, 1, -3, 2, 5, -1, 4, 3}, ConstantArray[0, 8]];
 Fr = a S[c t] . fd + b S[-c t] . fd; vr = FullSimplify[(D[Fr, t] . (G . Fr))/((G . Fr) . (G . Fr))];
 Print["Reine Richtung: v(t) = ", vr];
 Print["Mittel ueber eine Periode, a = 1, b = 1/2 (z = 3/5): ", Simplify[(1/(2 Pi)) Integrate[vr /. {a -> 1, b -> 1/2, c -> 1}, {t, 0, 2 Pi}]],
  " ; a = 1/2, b = 1 (z = -3/5): ", Simplify[(1/(2 Pi)) Integrate[vr /. {a -> 1/2, b -> 1, c -> 1}, {t, 0, 2 Pi}]],
  " ; a = b: ", Simplify[vr /. {b -> a}]];
 Print["C F(a,b) = F(b,a): ", FullSimplify[Cm . F - (F /. {a -> b, b -> a})] === ConstantArray[0, 16]];
 (* Teil B *)
 Print["== Teil B =="];
 zp = (z + m)/(1 + m z); wp = (1 + m z)/2; zm = (z - m)/(1 - m z); wm = (1 - m z)/2;
 Print["E[z'] - z = ", Simplify[wp zp + wm zm - z]];
 Print["E[z'^2] - z^2 = ", Factor[Simplify[wp zp^2 + wm zm^2 - z^2]]];
 Print["E|z'| - |z| fuer 0 < z < m < 1: ", FullSimplify[wp Abs[zp] + wm Abs[zm] - z, 0 < z < m < 1],
  " ; fuer 0 < m <= z < 1: ", FullSimplify[wp Abs[zp] + wm Abs[zm] - z, 0 < m <= z < 1]];
 h[x_] := -(1 + x)/2 Log[(1 + x)/2] - (1 - x)/2 Log[(1 - x)/2];
 Print["h''(z) = ", Simplify[D[h[z], {z, 2}]], " (< 0 auf (-1,1), also E[h(z')] < h(z) nach Jensen, da z' != z)"];
 Print["Stichprobe E[h(z')] - h(z) bei z = 1/3, m = 1/2: ", N[(wp h[zp] + wm h[zm] - h[z]) /. {z -> 1/3, m -> 1/2}, 12]];
 (* Teil C *)
 Print["== Teil C =="];
 nd = Join[{0, 1, 2, -2, 0, 4, 0, 2}, ConstantArray[0, 8]]/5; kn = e[0];
 gens = {{"+G", G}, {"-G", -G}, {"+KGK", Km . G . Km}, {"-KGK", -Km . G . Km}, {"+L8", L8}, {"-L8", -L8}, {"+R8", R8}, {"-R8", -R8}};
 Do[Module[{A = g[[2]], H, Iu, rd, rk},
   H = MatrixPower[Transpose[A] . A, 1/2]; Iu = -A . Inverse[H];
   rd = Table[Simplify[ArcTan[nd . MatrixExp[s th A] . nd, (s Iu . nd) . (MatrixExp[s th A] . nd)], 0 < th < 1/2], {s, {1, -1}}];
   rk = Table[Simplify[ArcTan[kn . MatrixExp[s th A] . kn, (s Iu . kn) . (MatrixExp[s th A] . kn)], 0 < th < 1/2], {s, {1, -1}}];
   Print[g[[1]], ": I^2 = -1: ", Iu . Iu === -id, " | I auf Kern = ", Which[Iu . kn === R8 . kn, "+R8", Iu . kn === -R8 . kn, "-R8", True, "?"],
    " | I auf Richtung = ", Which[Iu . nd === R8 . nd, "+R8", Iu . nd === -R8 . nd, "-R8", True, "?"],
    " | H Kern, Richtung = ", {kn . H . kn, nd . H . nd}, " | Phase Richtung (th>0, th<0): ", rd, " | Phase Kern: ", rk]], {g, gens}];
 (* Teil D *)
 Print["== Teil D =="];
 L7 = Lm[7]; R7 = Rm[7];
 Print["[R8, L7] = 0: ", R8 . L7 === L7 . R8, " | [R8, R7] = 0: ", R8 . R7 === R7 . R8, " | {R8, R7} = 0: ", R8 . R7 === -R7 . R8, " | {L8, L7} = 0: ", L8 . L7 === -L7 . L8];
 Do[Module[{Q = id/2 - q[[2]] . L7/6 - q[[2]] . R7/3}, Print[q[[1]], ": Q symmetrisch: ", Q === Transpose[Q], " | Eigenwerte (Tally): ", Tally[Eigenvalues[Q]]]],
  {q, {{"I = +R8", R8}, {"I = -R8", -R8}, {"I = +L8", L8}}}];
 Print["Abstraktes i (H140): ", Tally[Eigenvalues[id/2 - I L7/6 - I R7/3]]];
 (* Teil E *)
 Print["== Teil E =="];
 Fe = S[2 th] . nd + ((1 - ep)/(1 + ep)) S[-2 th] . nd;
 Print["tan delta_eff = ", FullSimplify[-((R8 . nd) . Fe)/(nd . Fe)], " (Betrag; Vorzeichen bezueglich R8 negativ)"];
 beta = 5494056/10^7; phi = 395773407/10^10; mM = 2 beta/(1 + beta^2);
 Print["delta_eff (Grad) fuer eps = beta_sym: ", N[ArcTan[beta Tan[Pi/12]]/Degree, 8], " ; fuer eps = m: ", N[ArcTan[mM Tan[Pi/12]]/Degree, 8], " ; Register pi/12 - phi: ", N[(Pi/12 - phi)/Degree, 8]];
 Print["phi_eff fuer eps = m: ", N[Pi/12 - ArcTan[mM Tan[Pi/12]], 8], " ; noetiges eps: ", N[Tan[Pi/12 - phi]/Tan[Pi/12], 8]];
];
StringRiffle[out, "\n"]
