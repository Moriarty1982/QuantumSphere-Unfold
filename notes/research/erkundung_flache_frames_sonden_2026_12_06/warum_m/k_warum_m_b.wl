(* Erkundung Punkt 82, Gegenprobe Wolfram: m = a - Sqrt[b^2+c^2] ist das Minimum von J(t) = a + b cos 2t + c sin 2t (Punkt 75). *)
Print["Identität b cos2t + c sin2t = R cos(2t - ArcTan[b,c]): ", FullSimplify[TrigExpand[Sqrt[b^2+c^2] Cos[2 t - ArcTan[b, c]]] == b Cos[2 t] + c Sin[2 t], Element[{b, c, t}, Reals] && b^2 + c^2 > 0]];
Print["Stichproben MinValue gegen a - Sqrt[b^2+c^2]: ", Max@Table[With[{a = RandomReal[{-1, 1}], b = RandomReal[{-1, 1}], c = RandomReal[{-1, 1}]}, Abs[NMinValue[{a + b Cos[2 t] + c Sin[2 t], 0 <= t <= Pi}, t] - (a - Sqrt[b^2 + c^2])]], {50}]];
