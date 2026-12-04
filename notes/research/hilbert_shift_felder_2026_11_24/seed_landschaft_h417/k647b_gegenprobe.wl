(* k647b (Gegenprobe H417): geladene und Neutrinomassen aller 16 (D1,D2,D3,D4)-Kombinationen aus der Brannen-Form.
   Unabhaengig von Python; hohe Genauigkeit (40 Stellen), N vor Sort. *)
phi = 0.0395773407`40; mtau = 1776.93`40; dm31 = 2.511*^-3;
brannen[d_, K_] := Table[1 + Sqrt[6 K - 2] Cos[d + 2 Pi k/3], {k, 0, 2}];
Print["GEGENPROBE-TABELLE (Wolfram): D1 D2 D3 D4 | geladene Massen [MeV] | Neutrinomassen [meV]"];
Do[
  K = If[d1 == 1, 1/3, 2/3];
  dIm = N[If[d2 == 0, Pi/12, Pi/6] + sIm phi, 40];
  dRe = N[If[d2 == 0, Pi/6, Pi/12] + sRe phi, 40];
  qc = Sort[N[brannen[dIm, K]^2, 40]];
  mch = qc/qc[[3]] mtau;
  qn = Sort[N[brannen[dRe, K]^2, 40]];
  den = qn[[3]]^2 - qn[[1]]^2;
  mnu = If[den > 10^-12, Sqrt[dm31/den] qn 1000, {"entartet", "entartet", "entartet"}];
  fmt[x_] := If[StringQ[x], x, ToString[InputForm[N[x, 16]]]];
  Print["GP ", d1, " ", d2, " ", sIm, " ", sRe, " | ", StringRiffle[fmt /@ mch, " "], " | ", StringRiffle[fmt /@ mnu, " "]],
  {d1, {1, 2}}, {d2, {0, 1}}, {sIm, {-1, 1}}, {sRe, {-1, 1}}];
