(* k562b: Gegenprobe zu k562/k562c (Test H335), Wolfram Language, exakt; eigenes Produkt, eigene Fassung der Teile *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
g = -ll[8]/2 - rr[8];
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
psi = id; Do[psi[[i + 1, i + 1]] = -1/2; psi[[i + 1, i + 9]] = -Sqrt[3]/2; psi[[i + 9, i + 1]] = Sqrt[3]/2; psi[[i + 9, i + 9]] = -1/2, {i, 1, 7}];
ss[t_] := MatrixExp[t g];
xx[m_, k_] := Simplify[MatrixPower[psi, k] . ss[m Pi/3] . cc0];
hn = {1, 8, 9, 16}; col = Complement[Range[16], hn];
vv = {{2, 7, 10, 15}, {3, 6, 11, 14}, {4, 5, 12, 13}};
wahl = {{1, 1}, {3, 0}, {3, 1}, {3, 2}, {5, 2}};
(* Achse einer 2x2-Spiegelung {{c, s}, {s, -c}}: Winkel/2, in Grad modulo 180 *)
achse[m2_] := If[Simplify[Det[m2]] == -1, Mod[Simplify[ArcTan[m2[[1, 1]], m2[[2, 1]]]/2/Degree], 180], "keine Spiegelung"];
Print["=== Kontrolle Leptonblock (H322) ==="];
Do[Module[{x = xx @@ w}, Print["  X", w, ": X^2 = 1: ", Simplify[x . x] == id, "; Kern-Achse ", achse[x[[{1, 9}, {1, 9}]]], " Grad; Lepton-Richtung (e7, e15): ", achse[x[[{8, 16}, {8, 16}]]]]], {w, wahl}];
Print["=== Teil A ==="];
Do[Module[{x = xx @@ w}, Print["  X", w, ": jedes V_c fest: ", And @@ Table[x[[Complement[Range[16], v], v]] == ConstantArray[0, {12, 4}], {v, vv}],
    "; Involution auf jedem V_c: ", And @@ Table[Simplify[x[[v, v]] . x[[v, v]]] == IdentityMatrix[4], {v, vv}]]], {w, wahl}];
jj = Inverse[ll[8]] . rr[8];
Print["J = L(e8)^-1 R(e8): J^2 = +1 auf ganz S: ", jj . jj == id];
Print["=== Teil B: Achsen des Kernbilds (psi_c(1), psi_c(e8)) und des Richtungsbilds (psi_c(e7), psi_c(e15)), psi_c = R(e_c) ==="];
tab = Table[Module[{x = xx @@ w, bk = rr[c][[All, {1, 9}]], bd = rr[c][[All, {8, 16}]], mk, md},
    mk = Simplify[Transpose[bk] . x . bk]; md = Simplify[Transpose[bd] . x . bd];
    {c, w, achse[mk], achse[md], Simplify[x . bk - bk . mk] == ConstantArray[0, {16, 2}]}], {c, col - 1}, {w, wahl}];
Do[Print["  c = ", row[[1, 1]], ": ", ({#[[2]], #[[3]], #[[4]]} & /@ row), "; Kernbild bleibt in sich: ", And @@ row[[All, 5]]], {row, tab}];
Print["Achsen des Kernbilds je Wahl ueber alle c: ", Table[w -> Union[Flatten[tab, 1][[Flatten[Position[Flatten[tab, 1][[All, 2]], w]], 3]]], {w, wahl}]];
Print["=== Teil C: K = 1/3 + 1/(6 cos^2 kappa) an den Achsen ==="];
kk[kap_] := 1/3 + 1/(6 Cos[kap Degree]^2);
Print["  ", Table[a -> {FullSimplify[kk[a]], N[kk[a], 7]}, {a, {15, 45, 75, 105, 135, 165}}]];
Print["  Daten: K_d = 0.7478(11), K_u = 0.8876(8)"];
Print["=== Teil D: Q_* (Aufbau wie OP3-Modul) ==="];
qs0 = id/2 - I/6 ll[7] - I/3 rr[7];
ev = Select[Eigensystem[qs0[[2 ;; 7, 2 ;; 7]]] // Transpose, #[[1]] == 2/3 &][[All, 2]];
v3 = Table[PadRight[PadLeft[v, 7], 16], {v, ev}];
v3 = Join[v3, (psi . #) & /@ v3, (psi . psi . #) & /@ v3];
onb = Orthogonalize[v3, Conjugate[#1] . #2 &];
p3 = Simplify[Total[Outer[Times, #, Conjugate[#]] & /@ onb]];
p0 = DiagonalMatrix[Table[If[MemberQ[hn, i], 1, 0], {i, 16}]]; pc = id - p0; p3b = pc - p3;
qs = Simplify[p0 . (id/2 - I/2 ll[8]) . p0 + 2/3 p3 + 1/3 p3b];
Print["Rang P3: ", MatrixRank[p3], "; Spektrum Q_*: ", Tally[Eigenvalues[qs]]];
Do[Module[{jc = Simplify[6 (qs[[v, v]] - IdentityMatrix[4]/2)/I]}, Print["  V ", v - 1, ": Q_* laesst fest: ", qs[[Complement[Range[16], v], v]] == ConstantArray[0, {12, 4}],
    "; Jc reell: ", Simplify[Im[jc]] == ConstantArray[0, {4, 4}], "; Jc^2 = -1: ", Simplify[jc . jc] == -IdentityMatrix[4],
    "; [X, Jc] = 0 fuer alle fuenf X: ", And @@ Table[Simplify[(xx @@ w)[[v, v]] . jc - jc . (xx @@ w)[[v, v]]] == ConstantArray[0, {4, 4}], {w, wahl}]]], {v, vv}];
Print["X Q_* X^-1 = Q_* auf dem farbigen Block fuer alle fuenf X: ", And @@ Table[Module[{x = xx @@ w}, Simplify[(x . qs . Inverse[x])[[col, col]] - qs[[col, col]]] == ConstantArray[0, {12, 12}]], {w, wahl}]];
Print["=== Nachtrag (k562c): psi auf dem Kernbild ==="];
Do[Module[{bk = rr[c][[All, {1, 9}]]}, Print["  c = ", c, ": psi auf dem Kernbild = ", Simplify[Transpose[bk] . psi . bk], "; psi auf dem Lepton-Kern = ", psi[[{1, 9}, {1, 9}]]]], {c, {1, 9}}];
Print["  K an Winkel 45 und Kopien: ", N[{kk[45], kk[165], kk[285]}, 6]];
