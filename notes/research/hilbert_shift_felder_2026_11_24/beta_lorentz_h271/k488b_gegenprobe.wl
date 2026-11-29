(* k488b: unabhaengige Gegenprobe zu k488 (H271). Exakte Formen, Fixpunkte, m_W, Fenster, Dichte der Tiefe-1-Grammatik aus 1/2. *)
gl[b_] := (1 + b^2)/(1 - b^2);
mW[b_] := 91.1880 gl[b]/Sqrt[1 + gl[b]^2];
zs[g_?NumericQ] := NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 30, NSumTerms -> 400] - 1;
G = g /. FindRoot[zs[g], {g, 1864699/1000000}, WorkingPrecision -> 30];
bs = Sqrt[(G - 1)/(G + 1)];
Print["gammaL = ", N[G, 14], "  beta_sym = ", N[bs, 14]];
lo = b /. FindRoot[mW[b] == 80.3625 - 2*0.0077, {b, 0.549}];
hi = b /. FindRoot[mW[b] == 80.3625 + 2*0.0077, {b, 0.549}];
Print["2sigma-Fenster: ", {lo, hi}, "  Breite ", hi - lo];
L1 = ArcTanh[1/2];
Print["ArcTanh[1/2] exakt = ", FullSimplify[TrigToExp[L1]], " = ", N[L1, 14], "  im Fenster: ", lo <= N[L1] <= hi];
Print["mW(L1) = ", N[mW[N[L1, 20]], 9], "  mW(beta_sym) = ", N[mW[bs], 9], "  Differenz MeV = ", N[1000 (mW[bs] - mW[N[L1, 20]]), 5]];
F1 = b /. FindRoot[b == 2^(1 - gl[b]), {b, 0.5493}, WorkingPrecision -> 30];
Print["F1 Fixpunkt b = 2^(1-gamma(b)) = ", N[F1, 14], "  F1 - ArcTanh[1/2] = ", N[F1 - L1, 6]];
Print["2^(1-gammaL) = ", N[2^(1 - G), 14]];
Print["Zaehlsumme bei gamma(ln3/2) = ", N[zs[N[gl[Log[3]/2], 30]], 6]];
Print["Exp[2 beta_sym] = ", N[Exp[2 bs], 12]];
F3 = b /. FindRoot[b == (1 - b^2)/(1 + b^2), {b, 0.6}];
Print["F3 = ", F3, " exakt: ", Solve[b == (1 - b^2)/(1 + b^2) && 0 < b < 1, b] // N];
(* Dichte der Tiefe-1-Grammatik aus 1/2 (22 Operationen) *)
ops = {ArcTanh, Tanh, ArcTan, Tan, ArcSin, Sin, Cos, Sqrt, #^2 &, 1/# &, Log, Exp, Exp[-#] &, 1/Sqrt[1 - #^2] &, Sqrt[1 - #^2] &,
   2 #/(1 + #^2) &, Sqrt[(1 + #)/(1 - #)] &, Sqrt[(1 - #)/(1 + #)] &, 2^(1 - #) &, 2^(-#) &, 1 - # &, #/2 &};
vals = Union[Select[N[Prepend[Through[ops[1/2]], 1/2]], Im[#] == 0 &]];
inband = Select[vals, 0.5 <= # <= 0.6 &];
Print["Tiefe 1 aus 1/2: ", Length[vals], " Werte, in [0.5,0.6]: ", inband];
lam = Length[inband]/0.1 (hi - lo);
Print["lambda = ", lam, "  p = ", 1 - Exp[-lam]];
