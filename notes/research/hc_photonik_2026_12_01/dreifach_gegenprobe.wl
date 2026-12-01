(* Algebraic check of the ideal balanced optical readout. *)
e = Array[ee, 3]; b = Array[bb, 3];
assumptions = Element[Join[e, b, {a}], Reals];
dualE = Cos[a] e - Sin[a] b;
dualB = Sin[a] e + Cos[a] b;
plus = (dualE + dualB)/2;
minus = (dualE - dualB)/2;
electric = (plus + minus)/Sqrt[2];
magnetic = (plus - minus)/Sqrt[2];
t = 2 (plus.plus + minus.minus);
sMeasured = 4 electric.electric - t + 2 I (plus.plus - minus.minus);
sOriginal = e.e - b.b + 2 I e.b;
residual[x_] := FullSimplify[x, Assumptions -> assumptions];
Print["Readout minus rotated invariant: ", residual[sMeasured - Exp[2 I a] sOriginal]];
Print["Total power defect: ", residual[plus.plus + minus.minus + electric.electric + magnetic.magnetic - t]];
Print["Readout norm defect: ", residual[t - (e.e + b.b)]];
Print["Im part after mapping a real reference: ", N[3 Sin[Pi/150], 10]];
Print["Relative suppression of Im part: ", N[1 - Sin[Pi/150]/Sin[Pi/6], 10]];
