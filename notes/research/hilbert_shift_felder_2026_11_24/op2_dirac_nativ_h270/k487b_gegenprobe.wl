(* k487b (Gegenprobe H270): exakt in Wolfram Language. Sedenionen per Cayley-Dickson (unabhaengig von k487).
   Vorab: Vorab_H270_OP2_Dirac_nativ.md (Commit f1763ae).
   Ausgefuehrt ueber den Wolfram-Dienst in vier Bloecken (Zeitlimit 60 s je Aufruf); jeder Block ist eigenstaendig lauffaehig
   (wolframscript -file k487b_gegenprobe.wl laeuft alle vier nacheinander). *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
ml[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[ml[a, c] - ml[cj[d], b], ml[d, a] + ml[b, cj[c]]]]];
e = IdentityMatrix[16];
Lm[a_] := Transpose[Table[ml[a, e[[j]]], {j, 16}]];
Rm[a_] := Transpose[Table[ml[e[[j]], a], {j, 16}]];
oe = Table[IdentityMatrix[8][[i]], {i, 2, 8}];
L8 = Lm[e[[9]]]; R8 = Rm[e[[9]]];
J = -L8.R8; Cp = (IdentityMatrix[16] + J)/2; Ap = (IdentityMatrix[16] - J)/2;
G = -L8/2 - R8; idx = Complement[Range[16], {1, 9}]; ks = Array[k, 8];

(* Block 1: P0-P3 *)
gs = Join[Table[Lm[Join[Cos[t] q, Sin[t] q]], {q, oe}], {L8}];
Print["P0 Clifford (symbolisch in t): ", Union[Flatten[Simplify[Table[gs[[m]].gs[[n]] + gs[[n]].gs[[m]] + 2 KroneckerDelta[m, n] IdentityMatrix[16], {m, 8}, {n, 8}]]]]];
Print["P0 Antisymmetrie: ", Union[Flatten[(# + Transpose[#]) & /@ gs]]];
Print["P1 J^2-1: ", Union[Flatten[J.J - IdentityMatrix[16]]], ";  diag(J) = ", Diagonal[J], ";  offdiag = ", Union[Flatten[J - DiagonalMatrix[Diagonal[J]]]]];
Print["P1 [J,G] = ", Union[Flatten[J.G - G.J]], ";  Rang C = ", MatrixRank[Cp], ", Rang A = ", MatrixRank[Ap]];
odd = Total[Flatten[(Cp.#.Ap + Ap.#.Cp)^2]] & /@ gs;
Print["P3 ungerader Anteil je Gamma: ", Simplify[odd/16], ";  gesamt: ", Simplify[Total[odd]/(8*16)]];

(* Block 2: P4 hermitesch, Rang K, char. Polynom bei theta = 0 (cc, ss als Symbole fuer cos, sin) *)
gc = Join[Table[Lm[Join[cc q, ss q]], {q, oe}], {L8}];
H = I Sum[ks[[m]] gc[[m]], {m, 8}]; Dm = (Ap.H.Ap)[[idx, idx]]; K = (Ap.H.Cp.H.Ap)[[idx, idx]];
Print["P4 hermitesch (k, cos, sin reell): ", Union[Flatten[Dm - Transpose[Dm /. Complex[0, a_] :> Complex[0, -a]]]]];
Print["P4 Rang K: generisch ", MatrixRank[K /. {cc -> 3/5, ss -> 4/5}], ", bei k8=0: ", MatrixRank[K /. {cc -> 3/5, ss -> 4/5, k[8] -> 0}], ", nur k8: ", MatrixRank[K /. Thread[ks[[;; 7]] -> 0]]];
Print["P4 char. Polynom D_- (cos=1, sin=0), faktorisiert: ", Factor[CharacteristicPolynomial[Dm /. {cc -> 1, ss -> 0}, x]]];

(* Block 3: P4 Quadrat-Identitaet *)
res[c_, s_] := Module[{g, HH, DD, KK}, g = Join[Table[Lm[Join[c q, s q]], {q, oe}], {L8}];
  HH = I Sum[ks[[m]] g[[m]], {m, 8}]; DD = (Ap.HH.Ap)[[idx, idx]]; KK = (Ap.HH.Cp.HH.Ap)[[idx, idx]];
  Union[Flatten[Expand[DD.DD - (ks.ks) IdentityMatrix[14] + KK]]]];
Print["P4 D^2 - |k|^2 A + K bei (cos,sin) = (3/5,4/5): ", res[3/5, 4/5]];
Print["... bei (cos,sin) = (1,0): ", res[1, 0], ";  bei (-5/13, 12/13): ", res[-5/13, 12/13]];
Print["... symbolisch in t: ", Union[Flatten[Simplify[res[Cos[t], Sin[t]]]]]];

(* Block 4: char. Polynom bei rationalem k, t symbolisch; P5 *)
kr = {1, -2, 3, 1/2, -1, 2, 5/3, 7/4};
Dr = (Ap.(I Sum[kr[[m]] gs[[m]], {m, 8}]).Ap)[[idx, idx]];
Print["P4 char. Polynom bei k = ", kr, ", t symbolisch: ", Factor[Simplify[CharacteristicPolynomial[Dr, x]]], ";  |k|^2 = ", kr.kr, ", k8^2 = ", kr[[8]]^2];
Print["P5 S(2pi) + 1 = 0: ", Union[Flatten[Simplify[MatrixExp[2 Pi G] + IdentityMatrix[16]]]],
  ";  |Ladungen| auf H_-: ", Union[Abs[Im[Eigenvalues[(Ap.G.Ap)[[idx, idx]]]]]], ", Kern: ", Union[Abs[Im[Eigenvalues[(Cp.G.Cp)[[{1, 9}, {1, 9}]]]]]]];
b = N[Sqrt[(g - 1)/(g + 1)] /. g -> 1.8646997646, 10];
c = {1/2, 3/2, 1/3, 1/7, 6/7, 1/8, 7/8, 3/4, 7/32, 25/32}; all = N[Join[c, Sqrt[c]]];
Print["P5 beta_sym = ", b, ";  Kandidaten innerhalb 1 %: ", Select[all, Abs[# - b]/b < 0.01 &], ";  kleinster Abstand: ", N[Min[Abs[all - b]/b]]];
