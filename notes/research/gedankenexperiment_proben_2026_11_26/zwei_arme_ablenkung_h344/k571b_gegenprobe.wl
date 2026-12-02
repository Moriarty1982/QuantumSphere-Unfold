(* k571b: Gegenprobe zu k571 (Test H344), Wolfram Language, exakt/symbolisch.
   Unabhaengiger Weg: Impulsstoss erster Ordnung entlang der ungestoerten Geraden (Born-Naeherung),
   statt numerischer Geodaeten-Integration wie in k571. *)
ClearAll["Global`*"];
(* Metrik ds^2 = -A dt^2 + B dx^2, A = 1 - 2 m/r, B = 1 + 2 g m/r; H = 1/2 (-En^2/A + p^2/B) *)
H = 1/2 (-En^2/(1 - 2 m/r) + p^2/(1 + 2 g m/r));
dHdr = Normal[Series[D[H, r], {m, 0, 1}]];
(* dp_y/ds = -dH/dr * y/r, dx/ds = p; Ablenkung = -Delta p_y / p *)
integrand = -(dHdr /. r -> Sqrt[x^2 + b^2]) * b/Sqrt[x^2 + b^2] / p;
dpy = Integrate[integrand, {x, -Infinity, Infinity}, Assumptions -> {b > 0, p > 0, En > 0}];
delta = Simplify[-dpy/p];
Print["Ablenkung erster Ordnung: delta = ", delta];
(* zeitartig En^2 = p^2 + 1, Licht En = p, raumartig En^2 = p^2 - 1; v = p/En *)
dv = Simplify[delta /. En -> p/v];
Print["mit v = p/E: b*delta/(2m) = ", Simplify[dv b/(2 m)]];
Print["Differenz zu 1/v^2 + g: ", Simplify[dv b/(2 m) - (1/v^2 + g)]];
Print["Licht (v=1): ART g=1 -> ", dv /. {v -> 1, g -> 1}, ",  Newton g=0 -> ", dv /. {v -> 1, g -> 0}, ",  Nordstroem g=-1 -> ", dv /. {v -> 1, g -> -1}];
bs = 0.5494056;
Print["Tachyon-Sonde v = 1/beta_sym, g = 1: b*delta/(2m) = ", N[(1/v^2 + 1) /. v -> 1/bs, 8], " (k571: 1.301847)"];
(* Skalar-Tensor: Jordan-Metrik = exp(2 alpha phi) * Einstein-Metrik, phi = -alpha mt/r *)
g00 = Normal[Series[-(1 - 2 mt/r) Exp[-2 al^2 mt/r], {mt, 0, 1}]];
gij = Normal[Series[(1 + 2 mt/r) Exp[-2 al^2 mt/r], {mt, 0, 1}]];
mK = Simplify[Coefficient[g00, mt] r/2 mt];
gam = Simplify[Coefficient[gij, mt] r/2 mt/mK];
Print["Kepler-Masse m_K = ", mK, ",  gamma(alpha) = ", gam];
Print["Licht je Kepler-Masse: (1+gamma)/2*4 m_K = ", Simplify[(1 + gam)/2 4 mK], "  (unabhaengig von alpha, = 4 mt)"];
lim = 2.1*^-5 + 2*2.3*^-5;
Print["Cassini 2 sigma: alpha^2 < ", N[al2 /. Solve[2 al2/(1 + al2) == lim, al2][[1]], 4]];
(* Halbachsen-Lesart: b/a = v^2 *)
pre = 2/v^2;
Print["grosse Halbachse - ART: ", Simplify[pre (a + a v^2)/a - 2 (1/v^2 + 1)],
      ",  Kreisradius - Newton: ", Simplify[pre - 2/v^2],
      ",  kleine Halbachse - Nordstroem: ", Simplify[pre (a - a v^2)/a - 2 (1/v^2 - 1)]];
(* J auf den Koeffizienten: (a,b) -> (I Conjugate[b], I Conjugate[a]); Betraege der Halbachsen *)
{aa, bb} = {3 Exp[I 0.4], 1.2 Exp[-I 1.1]};
{ja, jb} = {I Conjugate[bb], I Conjugate[aa]};
Print["J-Paritaet: |a|+|b| vorher/nachher ", {Abs[aa] + Abs[bb], Abs[ja] + Abs[jb]}, ",  |a|-|b| vorher/nachher ", {Abs[aa] - Abs[bb], Abs[ja] - Abs[jb]}];
