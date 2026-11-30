(* k530b (H306): unabhängige Gegenprobe in Wolfram Language.
   1. SWAP-Test symbolisch fuer ein Qubit je Register: P0 = 1/2 + 1/2 |<a|b>|^2 (exakt, allgemeine komplexe Amplituden).
   2. Parität (zwei CNOT) symbolisch: P(c=1) = pa(1-pb) + pb(1-pa), phasenfrei.
   3. F der PMNS-Zeilen Register v5.7.0 gegen Datenmittel (Abgleich mit k530_out.txt, Schranke 1e-10). *)

hh = {{1, 1}, {1, -1}}/Sqrt[2]; id2 = IdentityMatrix[2];
(* Qubit-Reihenfolge: c (Pruef-Qubit), A, B; Basisindex c*4 + A*2 + B *)
cswap = Table[0, {8}, {8}];
Do[With[{c = Quotient[k, 4], a = Quotient[Mod[k, 4], 2], b = Mod[k, 2]},
   cswap[[If[c == 1, 4 + 2 b + a, k] + 1, k + 1]] = 1], {k, 0, 7}];
cnot[ctrl_, tgt_] := Module[{m = Table[0, {8}, {8}]},
   Do[With[{bits = IntegerDigits[k, 2, 3]},
      m[[FromDigits[If[bits[[ctrl]] == 1, ReplacePart[bits, tgt -> 1 - bits[[tgt]]], bits], 2] + 1, k + 1]] = 1], {k, 0, 7}]; m];
a = {a0, a1}; b = {b0, b1};
psi = KroneckerProduct[{1, 0}, a, b] // Flatten;
uu = KroneckerProduct[hh, id2, id2] . cswap . KroneckerProduct[hh, id2, id2];
out = uu . psi;
p0 = Total[Abs[out[[1 ;; 4]]]^2];
target = 1/2 (Abs[a0]^2 + Abs[a1]^2) (Abs[b0]^2 + Abs[b1]^2) + 1/2 Abs[Conjugate[a0] b0 + Conjugate[a1] b1]^2;
Print["1. SWAP-Test, Rest P0 - (1/2 + 1/2 |<a|b>|^2) (normunabhaengig): ",
  FullSimplify[ComplexExpand[p0 - target]]];

(* Paritaet mit allgemeinen normierten Qubits (Winkel x, y, vier freie Phasen) *)
aa = {Cos[x] Exp[I u1], Sin[x] Exp[I u2]}; bb = {Cos[y] Exp[I v1], Sin[y] Exp[I v2]};
out2 = cnot[3, 1] . cnot[2, 1] . Flatten[KroneckerProduct[{1, 0}, aa, bb]];   (* Bits: 1 = c, 2 = A, 3 = B *)
p1 = Total[ComplexExpand[Abs[out2[[5 ;; 8]]]^2]];
Print["2. Paritaet, Rest P(c=1) - (pa(1-pb) + pb(1-pa)), pa = Sin[x]^2, pb = Sin[y]^2: ",
  FullSimplify[p1 - (Sin[x]^2 Cos[y]^2 + Sin[y]^2 Cos[x]^2), Element[{x, y, u1, u2, v1, v2}, Reals]]];

pmns[s12_, s13_, s23_, d_] := Module[{c12 = Sqrt[1 - s12], c13 = Sqrt[1 - s13], c23 = Sqrt[1 - s23],
    r12 = Sqrt[s12], r13 = Sqrt[s13], r23 = Sqrt[s23], e = Exp[I d Degree]},
   Abs[{{c12 c13, r12 c13, r13/e},
      {-r12 c23 - c12 r23 r13 e, c12 c23 - r12 r23 r13 e, r23 c13},
      {r12 r23 - c12 c23 r13 e, -c12 r23 - r12 c23 r13 e, c23 c13}}]^2];
preg = N[pmns[30405/100000, 2180/100000, 49449/100000, 1015/10], 30];
pdat = N[pmns[3036/10000, 2248/100000, 470/1000, 212], 30];
fr = Table[Total[Sqrt[preg[[k]] pdat[[k]]]]^2, {k, 3}];
fm = (Total[Sqrt[preg pdat], 2]/3)^2;
ref = {0.9999944261, 0.9945019151, 0.9947383133, 0.9964099402};
Print["3. F (Zeilen e, mu, tau, Matrix): ", NumberForm[N[Append[fr, fm], 12], 12]];
Print["   groesste Abweichung zu k530_out.txt (dort 10 Stellen gedruckt): ", ScientificForm[Max[Abs[Append[fr, fm] - ref]], 3]];
Print["   Vorzeichen von delta unsichtbar: ",
  Max[Abs[N[pmns[30405/100000, 2180/100000, 49449/100000, 1015/10] - pmns[30405/100000, 2180/100000, 49449/100000, 2585/10], 30]]]];
