(* k540b / H316: unabhaengige Gegenprobe zu k540 (Wolfram Language). Ausgabe: k540b_out.txt *)
wp = 30; km = 300;  (* Summen bis k = 300 *)
gl[k_] := (k + 1)/2; cas[k_] := Sqrt[k (k + 2)/3];
gam[fl_, g_, S_, st_] := Module[{a = N[fl /@ S, wp]}, x /. FindRoot[Total[g^(1 - x a)] == 1, {x, st}, WorkingPrecision -> wp]];
seiten[g_, S_] := Module[{gs, gc, bB, t}, gs = gam[gl, g, S, 16/10]; gc = gam[cas, g, S, gs]; bB = Sqrt[(gc - 1)/(gc + 1)]; t = ArcTanh[1/gs]; {gs, gc, bB, t, bB - t}];
alle = Range[km];
out = Reap[
  Sow[{"Bestand {gs, gC, betaB, Tiefe, D}", N[seiten[2, alle], 12]}];
  Sow[{"Teil A g=3/2,3,4: {gs, gC, betaB, Tiefe, D}", N[seiten[#, alle], 8] & /@ {3/2, 3, 4}}];
  Sow[{"Gitter D(g)", {#, N[seiten[#, alle][[5]], 5]} & /@ {12/10, 18/10, 19/10, 195/100, 205/100, 21/10, 22/10, 25/10, 5, 6}}];
  dd[g_?NumericQ] := seiten[SetPrecision[g, wp], alle][[5]];
  Sow[{"g0", N[g /. FindRoot[dd[g], {g, 1.95, 2.05}, WorkingPrecision -> 15], 10]}];
  Sow[{"Steigung bei 2", N[(dd[2 + 10^-5] - dd[2 - 10^-5])/(2 10^-5), 6]}];
  Sow[{"Band |D|<=3.5e-4", N[{g /. FindRoot[dd[g] == 35/100000, {g, 1.999, 2.0}, WorkingPrecision -> 15], g /. FindRoot[dd[g] == -35/100000, {g, 2.0, 2.002}, WorkingPrecision -> 15]}, 8]}];
  Sow[{"Teil B ungerade, gerade, k>=2", N[seiten[2, #], 8] & /@ {Range[1, km, 2], Range[2, km, 2], Range[2, km]}}];
  formen = {# &, Sqrt, Tanh, ArcTanh, Tan, ArcTan, Log[1 + #] &, -Log[#]/2 &};
  xs = Union[Flatten[Table[p/q, {q, 2, 12}, {p, 1, q - 1}]]];
  werte = Flatten[Table[N[f[x], 30], {x, xs}, {f, formen}]];
  versch = Union[werte, SameTest -> (Abs[#1 - #2] < 10^-25 &)];
  drin = Select[versch, 1/2 <= # <= 6/10 &];
  ziele = Table[N[1/2 + i/19990, 30], {i, 0, 1999}];
  tre = Count[ziele, z_ /; AnyTrue[drin, Abs[# - z] <= 10^-4 &]];
  Sow[{"Katalog: Werte, verschieden, in [0.5,0.6], Treffer von 2000, p", Length[werte], Length[versch], Length[drin], tre, N[tre/2000, 4]}];
  bS = seiten[2, alle][[3]];
  Sow[{"naechste drei zu betaSym", N[SortBy[drin, Abs[# - bS] &][[1 ;; 3]], 12]}];
  p0 = N[Log[3]/2, wp]; gst = (1 + p0^2)/(1 - p0^2);
  Sow[{"gamma*, Summe bei gamma*", N[gst, 12], N[Total[2^(1 - gst N[cas /@ alle, wp])], 12]}];
][[2, 1]];
Scan[Print, out]; out
