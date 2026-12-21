(* k896b (H622): Gegenprobe in Wolfram Language. omega0 = 1, Kanal mit m^2 = -M^2 (Tachyon-Abbildung). *)
imG[d_, q_] := Pi*{2, 2 Pi, 4 Pi}[[d]]*q^(d - 2)/(2 (2 Pi)^d);
Print["W1 Im G_d symbolisch: ", Simplify[{imG[1, q], imG[2, q], imG[3, q]}, q > 0]];
Print["W1b Im G_1 aus Integral: ", Simplify[Pi*Integrate[DiracDelta[k^2 - q^2]/(2 Pi), {k, -Infinity, Infinity}, Assumptions -> q > 0]]];
root[d_, g_, M_] := Module[{Qf, f},
  Qf[w_] := Sqrt[w^2 + M^2];
  f[w_] := w^2 - 1 + g^2 If[d == 1, I/(2 Qf[w]), I Qf[w]/(4 Pi)];
  w /. FindRoot[f[w] == 0, {w, 1 - 0.01 I}, WorkingPrecision -> 30]];
mus = {1, 1/1.344369`30, 0.5494056`30, 1/1.8646998`30};
tab = Flatten[Table[{d, g, N[mu, 10], If[d == 2, N[g^2/8, 12], With[{w = root[d, g, mu]}, N[-Im[w]/Re[w], 12]]]}, {d, {1, 2, 3}}, {g, {1/2, 1}}, {mu, mus}], 2];
Print["W2 Gamma/omega0 (d, g, mu, Wert):"]; Scan[Print, tab];
Print["W3 Kontrolle reelle Masse d=1 g=1/2 M=2: ", w /. FindRoot[w^2 - 1 + (1/4) I/(2 Sqrt[w^2 - 4]), {w, 0.9}, WorkingPrecision -> 30]];
Print["W4 Kontinuums-Summe am Schnitt divergiert: ", Integrate[1/(q^2 - 1), {q, 1 + e, 12}, Assumptions -> 0 < e < 1] // Series[#, {e, 0, 0}] & // Normal // Simplify];
