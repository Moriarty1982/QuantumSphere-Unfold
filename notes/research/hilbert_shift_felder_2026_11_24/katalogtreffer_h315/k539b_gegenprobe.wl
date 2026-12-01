(* k539b / H315: unabhaengige Gegenprobe zu k539 (Wolfram Language). Ausgabe: k539b_out.txt *)
wp = 30; p0 = N[Log[3]/2, wp]; km = 250;  (* Summen bis k = 250 *)
gl[k_] := (k + 1)/2; cas[k_] := Sqrt[k (k + 2)/3];
aL[k_, l_] := Sqrt[((k + 1)^2 - l)/(4 - l)]; aN[k_, n_] := (1 - n) gl[k] + n cas[k];
gam[fl_] := Module[{a = N[fl /@ Range[km], wp]}, g /. FindRoot[Total[2^(1 - g a)] == 1, {g, 19/10}, WorkingPrecision -> wp]];
bB[g_] := Sqrt[(g - 1)/(g + 1)];
wand[r_] := Which[r == 0, p0, r > 0, Tan[Sqrt[r] p0]/Sqrt[r], True, Tanh[Sqrt[-r] p0]/Sqrt[-r]];
rFuer[b_] := r /. FindRoot[wand[r] == b, {r, 1/100}, WorkingPrecision -> wp];
rc[fl_] := Module[{g = gam[fl]}, {rFuer[bB[g]], (1/g - 1/2) (2^(1 - g) - 1/2), g}];
out = Reap[
  {rZ, cZ, gL} = rc[cas]; bS = bB[gL]; p1 = 2^(1 - gL);
  Sow[{"rZ, c, c/rZ", N[{rZ, cZ, cZ/rZ}, 12]}];
  pts = {{"lam 0.99", aL[#, 99/100] &}, {"lam 1.01", aL[#, 101/100] &}, {"nu 0.99", aN[#, 99/100] &}, {"nu 1.01", aN[#, 101/100] &},
     {"K 10", If[# <= 10, cas[#], gl[#]] &}, {"K 20", If[# <= 20, cas[#], gl[#]] &}};
  res = Table[With[{x = rc[pt[[2]]]}, {pt[[1]], N[x[[1]], 8], N[x[[2]], 8], N[x[[2]]/x[[1]] - 1, 4]}], {pt, pts}];
  Sow[{"Teil A {Punkt, r, c, c/r-1}", res}];
  Sow[{"K1 Punkte erfuellt", Count[res, x_ /; Abs[x[[4]]] <= 2/100]}];
  dif[fam_][x_?NumericQ] := With[{y = rc[fam[#, x] &]}, y[[1]] - y[[2]]];
  Sow[{"Schnittpunkt c = r: lambda, nu", N[{x /. FindRoot[dif[aL][x], {x, 0.9999, 1.0001}, WorkingPrecision -> 15],
      x /. FindRoot[dif[aN][x], {x, 0.9999, 1.0001}, WorkingPrecision -> 15]}, 10]}];
  h = 10^-6;
  Sow[{"Steigungen {dr, dc} Weg 1, Weg 2", N[Table[(rc[fam[#, 1 + h] &][[1 ;; 2]] - rc[fam[#, 1 - h] &][[1 ;; 2]])/(2 h), {fam, {aL, aN}}], 6]}];
  aC = N[cas /@ Range[km], wp];
  dA = N[Sum[2^(-k) (cas[k] - gl[k]), {k, 1, km}], wp];
  m2g = N[Sum[2^(-k)/(k + 1)^2, {k, 1, Infinity}], wp];
  m2c = Sum[2^(1 - gL aC[[k]])/(k + 1)^2, {k, 1, km}];
  Q = {1/4, 1/gL - 1/2, 2 - gL, p1 - 1/2, dA, m2g, m2c, bS^2, bS, 1/gL, p1, p0};
  kat = Join[Flatten[Table[q^e, {q, Q}, {e, 1, 4}]], Times @@@ Subsets[Q, {2}]];
  kb = N[wand /@ Select[kat, # < 1/20 &], 20];
  ziele = Table[N[wand[rZ 4^(-1 + 2 i/1999)], 20], {i, 0, 1999}];
  anz = Table[Count[kb, b_ /; Abs[b - z] <= 10^-6], {z, ziele}];
  Sow[{"Katalog, Ziele mit >= 1 Treffer, mit >= 2, Quote", Length[kat], Count[anz, n_ /; n >= 1], Count[anz, n_ /; n >= 2], N[Count[anz, n_ /; n >= 1]/2000, 4]}];
  Sow[{"Katalogwerte im Zielbereich", Count[kat, v_ /; rZ/4 <= v <= 4 rZ]}];
  Sow[{"Teil C: rZ/(1/gL-1/2), rZ/(p1-1/2), beta(c) - betaSym", N[{rZ/(1/gL - 1/2), rZ/(p1 - 1/2)}, 12], N[wand[cZ] - bS, 4]}];
][[2, 1]];
Scan[Print, out]; out
