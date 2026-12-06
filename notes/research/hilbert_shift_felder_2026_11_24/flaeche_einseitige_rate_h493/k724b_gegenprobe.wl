(* k724b Gegenprobe zu H493, Wolfram Language (MCP-Werkzeug WolframLanguageEvaluator), als EIN Lauf ausgefuehrt.
   Ausgabe: k724b_out.txt.  Bisektion/Intervalle statt FindRoot-Nebenloesungen (Ausnahme gammaL: FindRoot auf Klammer {1.8,1.9}). *)
Print["K0"];
Print[Solve[2 x/(1 - x) == 1, x]];
eta0 = Log[3]/2; Print[eta0, " ", N[eta0, 40], " tanh=", Tanh[eta0] // FullSimplify];
f[g_?NumericQ] := NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 50, NSumTerms -> 400] - 1;
gL = x /. FindRoot[f[x], {x, 1.8, 1.9}, WorkingPrecision -> 40, AccuracyGoal -> 35, PrecisionGoal -> 35];
Print["gammaL ", N[gL, 30]];
bR = Sqrt[(gL - 1)/(gL + 1)]; Print["beta ", N[bR, 30]];
Print["k+1: ", Solve[2 x^2/(1 - x) == 1 && 0 < x < 1, x], " beta=", FullSimplify[Sqrt[(2 - 1)/(2 + 1)]]];
Print["K1"];
Print[Table[{k, k, k + 2, Simplify[Sqrt[k (k + 2)]/2 == Sqrt[(k/2) (k/2 + 1)]], Sqrt[k (k + 2)]/2}, {k, 1, 8}]];
Print["K2"];
fw[w_, x_] := (x^(1 + w) + x^(3 - w))/(1 - x) - 1;
Do[
 sol = x /. First[Solve[{fw[w, x] == 0, 0 < x < 1}, x, Reals]] // Quiet;
 Print[w, " ", sol // N[#, 30] &];
 , {w, {0}}];
Do[
 xs = Quiet@NSolve[{fw[w, xx] == 0, 0.01 < xx < 0.99}, xx, Reals, WorkingPrecision -> 40];
 xv = xx /. First[xs]; e = -Log[xv]/2;
 Print["w=", w, " x=", N[xv, 30], " eta=", N[e, 30], " tanh=", N[Tanh[e], 30], " eta imFenster ", 0.549074 <= e <= 0.549784, " tanh imFenster ", 0.549074 <= Tanh[e] <= 0.549784], {w, {1/2, 1, 3/2, 2}}];
Print["w=1 exakt ", Solve[2 x^2 == 1 - x, x]];
Print["w=0 x^3+2x-1: ", NSolve[x^3 + 2 x - 1 == 0, x, Reals, WorkingPrecision -> 30]];
etaW[w_] := Module[{lo = 10^-20, hi = 1 - 10^-20, m}, 
  Do[m = (lo + hi)/2; If[fw[w, N[lo, 50]] fw[w, N[m, 50]] <= 0, hi = m, lo = m], {120}]; -Log[(lo + hi)/2]/2];
vals = Table[{w, N[etaW[SetPrecision[w, 50]], 20]}, {w, 0, 2, 1/100}];
Print["eta min/max ", MinMax[vals[[All, 2]]], " tanh min/max ", MinMax[Tanh[vals[[All, 2]]]]];
Print["Rasterpunkte eta in Fenster: ", Count[vals[[All, 2]], e_ /; 0.549074 <= e <= 0.549784], " tanh: ", Count[Tanh[vals[[All, 2]]], e_ /; 0.549074 <= e <= 0.549784]];
Print["K4"];
Print[Sum[2 Exp[-4 k Log[3]/4], {k, 1, Infinity}], " ", Solve[2 Exp[-AT/4] == 1, AT], " ", N[4 Log[3], 30], " ", FullSimplify[Log[3]/Log[2] == Log[2, 3]], " ", N[Log[2, 3], 30]];
gM = gL Log[2]/(Pi Sqrt[3]); Print["gammaM ", N[gM, 20], " Quant ", N[8 Pi gM Sqrt[3]/2, 20]];
Do[Print[k, " ", N[8 Pi gM Sqrt[k (k + 2)]/2, 15], " ", N[4 k Log[3], 15]], {k, 1, 6}];
Print["K5"];
Print[Simplify[(1 + #)/(1 - #)] & /@ {0, 1/2, 2}, " ", N[Exp[2 (Log[3]/2 - I Pi/2)], 20], " ", ArcTanh[2]];
Print[N[(1 + bR)/(1 - bR), 20], " ", N[(1 + 1/bR)/(1 - 1/bR), 20], " ", N[1/bR, 20], " ", N[(1 + Log[3]/2)/(1 - Log[3]/2), 20], " ", N[(1 + 2/Log[3])/(1 - 2/Log[3]), 20]];
Print[Table[{j, -(1 + 2 Cos[Pi j])}, {j, {0, 1/2, 1, 3/2, 2}}]];
