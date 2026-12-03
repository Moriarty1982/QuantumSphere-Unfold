(* H377 / k605, Hauptrechnung in Wolfram Language: Art des x8-Flusses der Wandgleichung mit Querimpuls; Null-Fluss gegen eta = 1/2 ln 3. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
say["WL", $Version];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
Lm[i_] := Lm[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, 15}]];
R8 = Transpose[Table[cd[e[j], e[8]], {j, 0, 15}]];
id = IdentityMatrix[16]; L8 = Lm[8]; J = -L8.R8; G = -1/2 L8 - R8; Lam = L8.G;
say["A0: Lam = 1/2 + J, J^2 = 1, Eigenwerte Lam", {Lam == id/2 + J, J.J == id, Tally[Eigenvalues[Lam]]}];
(* A: Clifford-Struktur der Gamma_mu = L(e_mu), mu = 1..8 *)
anti[x_, y_] := x.y + y.x;
say["A1: {Gamma_mu, Gamma_nu} = -2 delta fuer mu,nu = 1..8", And @@ Flatten[Table[anti[Lm[i], Lm[j]] == -2 KroneckerDelta[i, j] id, {i, 8}, {j, 8}]]];
say["A1': {Gamma_mu, Gamma_nu} = -2 delta fuer mu,nu = 1..15 (Anzahl verletzter Paare von 120)", Count[Flatten[Table[anti[Lm[i], Lm[j]] == -2 KroneckerDelta[i, j] id, {i, 15}, {j, i, 15}]], False]];
B[a_] := L8.Lm[a];
say["A2: (Gamma8 Gamma_a)^2 = -1 fuer a = 1..7", Table[B[a].B[a] == -id, {a, 7}]];
say["A3: {J, Gamma8 Gamma_a} = 0 fuer a = 1..7", Table[anti[J, B[a]] == 0 id, {a, 7}]];
say["A3': [J, Gamma8 Gamma_a] = 0 fuer a = 1..7", Table[J.B[a] - B[a].J == 0 id, {a, 7}]];
PK = (id + J)/2; PD = (id - J)/2;
say["A4: Rang PK, PD", {MatrixRank[PK], MatrixRank[PD]}];
say["A4: PK Gamma_a PK = 0, PD Gamma_a PD = 0 (a = 1..7)", {Table[PK.Lm[a].PK == 0 id, {a, 7}], Table[PD.Lm[a].PD == 0 id, {a, 7}]}];
say["A4: Rang PD Gamma_a PK, PK Gamma_a PD (a = 1..7)", Table[{MatrixRank[PD.Lm[a].PK], MatrixRank[PK.Lm[a].PD]}, {a, 7}]];
say["A4: dasselbe fuer Gamma8 Gamma_a: PK B PK = 0, PD B PD = 0", {Table[PK.B[a].PK == 0 id, {a, 7}], Table[PD.B[a].PD == 0 id, {a, 7}]}];
(* B: Fluss N(p) = m Lam + I p Gamma8 Gamma_a; spurfreier Teil T = N - m/2 *)
Np[m_, p_, a_] := m Lam + I p B[a];
T[m_, p_, a_] := Np[m, p, a] - m/2 id;
(* Lauf 1 zeigte: T^2 ist nicht skalar; Gamma8 Gamma_a mischt den Kern nur mit span{e_a, e_(8+a)}. Daher Zerlegung in Block Q_a (4-dim) und Rest Cr_a (12-dim). Lauf 2 scheiterte am geschuetzten Symbol C; Lauf 3 mit Cr. *)
Q[a_] := PK + Outer[Times, e[a], e[a]] + Outer[Times, e[8 + a], e[8 + a]]; Cr[a_] := id - Q[a];
say["B1: Q_a invariant unter N(p): [Q_a, B_a] = 0, [Q_a, J] = 0 (a = 1..7)", Table[{Q[a].B[a] == B[a].Q[a], Q[a].J == J.Q[a]}, {a, 7}]];
say["B1: im Block Q_a: Q T^2 Q = (m^2 + p^2) Q (a = 1..7)", Table[Simplify[Q[a].T[m, p, a].T[m, p, a].Q[a] - (m^2 + p^2) Q[a]] == 0 id, {a, 7}]];
say["B1: im Rest Cr_a: J = -1 und (N + m/2)^2 = p^2 auf Cr_a (a = 1..7)", Table[{Cr[a].J == -Cr[a], Simplify[Cr[a].(Np[m, p, a] + m/2 id).(Np[m, p, a] + m/2 id).Cr[a] - p^2 Cr[a]] == 0 id}, {a, 7}]];
say["B1: Eigenwerte von N(p), a = 1, mit Vielfachheit", Tally[Simplify[Eigenvalues[Np[m, p, 1]], m > 0 && p > 0]]];
say["B2: Querimpuls in mehreren Richtungen, p = (1, 2, 2, 0, 0, 0, 0), m = 1: Eigenwerte von N mit Vielfachheit (erwartet Kernpaar 1/2 +- Sqrt[10])", Module[{pv = {1, 2, 2, 0, 0, 0, 0}}, Tally[Eigenvalues[Lam + I Sum[pv[[a]] B[a], {a, 7}]]]]];
say["B3: Null-Fluss T^2 = 0 genau bei p^2 = -m^2; Loesung", Solve[m^2 + p^2 == 0, p]];
say["B3: Lorentz-Lesart (eine Querrichtung Zeit): p^2 -> k^2 - En^2, Null-Fluss bei En^2 = k^2 + m^2 (Massenschale, Schwelle)", Simplify[(m^2 + k^2 - En^2 /. En -> Sqrt[k^2 + m^2])]];
Nnull = Np[1, I, 1];
say["B4: am Null-Punkt (m = 1, p = I): Eigenwerte von N mit Vielfachheit", Tally[Eigenvalues[Nnull]]];
say["B4: im Block Q_1: T nilpotent (Q T^2 Q = 0), Q T Q != 0, Rang Q T Q", {Q[1].T[1, I, 1].T[1, I, 1].Q[1] == 0 id, Q[1].T[1, I, 1].Q[1] != 0 id, MatrixRank[Q[1].T[1, I, 1].Q[1]]}];
say["B4: im Rest Cr_1 bei p = I: (N + 1/2)^2 = -1 (Drehung)", Cr[1].(Nnull + id/2).(Nnull + id/2).Cr[1] == -Cr[1]];
jb = JordanDecomposition[Nnull][[2]];
say["B4: Diagonale der Jordan-Form, Anzahl Einsen auf der Nebendiagonale", {Union[Diagonal[jb]], Count[Diagonal[jb, 1], 1]}];
(* Verhaeltnis der Raten entlang s = sqrt(1 + p^2/m^2): Raten 1/2 +- s *)
eta[s_] := 1/2 Log[Abs[(1/2 + s)/(1/2 - s)]];
say["B5: eta(s) = 1/2 ln|(1/2+s)/(1/2-s)|, s = |T|/m; Werte s = 1 (p = 0), s = 0 (Null-Fluss)", {eta[1], Limit[eta[s], s -> 0]}];
say["B5: alle s >= 0 mit eta(s) = 1/2 ln 3", Solve[(1/2 + s)/(1/2 - s) == 3 || (1/2 + s)/(s - 1/2) == 3, s]];
say["B5: T^2/m^2 dort (> 0 = Schub)", {1^2, (1/4)^2}];
say["B5: p^2/m^2 dort", {1 - 1, 1/16 - 1}];
(* C: Wandmoden quer. Nullmoden: Richtungen am Kink (lam = -1/2), Kern am Antikink (lam = 3/2). Restgleichung Gamma_a d_a chi = 0 auf dem Nullmodenraum *)
say["C1: wirksamer Queroperator auf dem Kern-Nullmodenraum PK Gamma_a PK (Kern flach, keine Querbewegung)", Table[Norm[PK.Lm[a].PK], {a, 7}]];
Deff[a_] := PD.Lm[a].PD;
say["C2: Richtungen: Gamma_a laesst D invariant? (nein, e_a und e_(8+a) gehen in den Kern)", Table[PD.Lm[a].PD == Lm[a].PD, {a, 7}]];
say["C2: Rest Cr_a: Gamma_a Cr_a = Cr_a Gamma_a Cr_a und (Cr_a Gamma_a)^2 = -Cr_a (Wandmoden der 12 Rest-Richtungen laufen quer mit Geschwindigkeit 1)", Table[{Lm[a].Cr[a] == Cr[a].Lm[a].Cr[a], Cr[a].Lm[a].Cr[a].Lm[a].Cr[a] == -Cr[a]}, {a, 7}]];
say["C2: {Deff_a, Deff_b} = -2 delta PD auf D (a,b = 1..7)", And @@ Flatten[Table[anti[Deff[a], Deff[b]] == -2 KroneckerDelta[a, b] PD, {a, 7}, {b, 7}]]];
say["C2: Singulaerwerte von Deff_1 (Geschwindigkeit 1 auf welchem Unterraum)", Tally[SingularValueList[N[Deff[1]], Tolerance -> 10^-12]]];
say["C3: Verlust aus D in den Kern: Rang PK Gamma_a PD", Table[MatrixRank[PK.Lm[a].PD], {a, 7}]];
(* D: Lesungen am Null-Punkt *)
say["D1: eta_0 = 1/2 ln(k1/k2) am Null-Punkt (beide Raten 1/2)", 1/2 Log[(1/2)/(1/2)]];
say["D2: tanh eta_0", Tanh[0]];
fro = Sqrt[Total[Flatten[Abs[Q[1].T[1, I, 1].Q[1]]^2]]];
say["D3: Spuranteil/m am Null-Punkt; parabolischer Parameter nicht invariant (T nilpotent, Skala basisabhaengig); Frobenius |Q T Q|/m im Block und je Wurzel der Blockdimension", {1/2, fro, fro/2}];
say["D4: |p|/m am Null-Punkt", Abs[I]];
korr = {0.549074, 0.549784};
say["D: Lesungen {D1, D2, D3 Spur, D3 Frobenius/2, D4} im Korridor?", Map[{N[#], korr[[1]] <= N[#] <= korr[[2]]} &, {0, 0, 1/2, fro/2, 1}]];
say["E: Kontrolle eta(1) = 1/2 ln 3 = artanh 1/2, tanh = 1/2, e^-eta = 1/Sqrt[3]", {eta[1] == ArcTanh[1/2], Tanh[eta[1]] // Simplify, Simplify[Exp[-eta[1]]]}];
