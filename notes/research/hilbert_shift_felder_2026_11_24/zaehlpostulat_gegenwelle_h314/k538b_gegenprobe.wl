(* k538b / H314: unabhaengige Gegenprobe zu k538 (Wolfram Language). Ausgabe: k538b_out.txt *)
wp = 30; p0 = N[Log[3]/2, wp]; km = 250;  (* Summen bis k = 250; Rest unter 10^-60 *)
aF[k_, lam_] := Sqrt[((k + 1)^2 - lam)/(4 - lam)];
gam[fl_] := Module[{a = N[fl /@ Range[km], wp]}, g /. FindRoot[Total[2^(1 - g a)] == 1, {g, 19/10}, WorkingPrecision -> wp]];
bB[g_] := Sqrt[(g - 1)/(g + 1)];
wand[r_, s_] := Which[r == 0, s, r > 0, Tan[Sqrt[r] s]/Sqrt[r], True, Tanh[Sqrt[-r] s]/Sqrt[-r]];
rFuer[b_, s_, st_] := r /. FindRoot[wand[r, s] == b, {r, st}, WorkingPrecision -> wp];
out = Reap[
  gL = gam[aF[#, 1] &]; bS = bB[gL]; rZ = rFuer[bS, p0, 1/100];
  Sow[{"gammaL, betaSym, rZ", N[{gL, bS, rZ}, 12]}];
  Sow[{"Teil A: {lambda, betaB, r}", Table[With[{b = bB[gam[aF[#, l] &]]}, {l, N[b, 10], N[rFuer[b, p0, 1/10], 8]}], {l, {0, 1/2, 9/10, 1, 11/10, 2}}]}];
  bl[l_?NumericQ] := bB[gam[aF[#, l] &]];
  Sow[{"lambda0, Fenster in lambda", N[{l /. FindRoot[bl[l] == p0, {l, 1, 1.01}, WorkingPrecision -> 15],
      l /. FindRoot[bl[l] == 549784/10^6, {l, 0.98, 0.99}, WorkingPrecision -> 15],
      l /. FindRoot[bl[l] == 549074/10^6, {l, 1, 1.02}, WorkingPrecision -> 15]}, 10]}];
  p1 = 2^(1 - gL);
  dA = N[Sum[2^(-k) (aF[k, 1] - aF[k, 0]), {k, 1, km}], wp];
  m2g = Sum[2^(-k)/(k + 1)^2, {k, 1, Infinity}];
  m2c = Sum[2^(1 - gL N[aF[k, 1], wp])/(k + 1)^2, {k, 1, km}];
  Sow[{"<1/(k+1)^2> glatt exakt", m2g, N[m2g, 12]}];
  Q = {1/4, 1/gL - 1/2, 2 - gL, p1 - 1/2, dA, N[m2g, wp], m2c, bS^2, bS, 1/gL, p1, p0};
  Sow[{"Q", N[Q, 12]}];
  kat = Join[Flatten[Table[q^e, {q, Q}, {e, 1, 4}]], Times @@@ Subsets[Q, {2}]];
  Sow[{"Anzahl", Length[kat]}];
  tr[z_] := Select[kat, Abs[wand[#, p0] - wand[z, p0]] <= 10^-6 &];
  Sow[{"Treffer bei rZ (r, r/rZ, Delta beta)", N[{#, #/rZ, wand[#, p0] - bS}, 8] & /@ tr[rZ]}];
  Sow[{"(1/gL-1/2)(p1-1/2)", N[(1/gL - 1/2) (p1 - 1/2), 12]}];
  Sow[{"Treffer je verschobenem Ziel m=-8..-1,1..8", Length[tr[rZ 2^(#/4)]] & /@ Join[Range[-8, -1], Range[1, 8]]}];
  rlo = rFuer[549074/10^6, p0, -4/1000]; rhi = rFuer[549784/10^6, p0, 8/1000];
  Sow[{"Fenster in r, Werte im Fenster", N[{rlo, rhi}, 6], Count[kat, v_ /; rlo <= v <= rhi]}];
  eta = ArcTanh[1/gL];
  Sow[{"Teil C: eta, Zahlen fuer u2 = 1, 3/4, 1/2, 1/4, 0, -1/4, -1/2, -3/4, -1", N[eta, 12], N[wand[-#, eta] & /@ {1, 3/4, 1/2, 1/4, 0, -1/4, -1/2, -3/4, -1}, 10]}];
  Sow[{"u2 exakt fuer betaSym", N[-rFuer[bS, eta, -3/4], 10]}];
  Sow[{"Teil E: K, betaB, r", Table[With[{b = bB[gam[Function[k, If[k <= K, aF[k, 1], aF[k, 0]]]]]}, {K, N[b, 10], N[rFuer[b, p0, 1/10], 8]}], {K, {1, 2, 3, 4, 5, 10, 20}}]}];
][[2, 1]];
Scan[Print, out]; out
