(* k573b: Gegenprobe zu k573 (Test H346), Wolfram Language, exakt. Ausgefuehrt ueber den Wolfram-MCP-Kernel am 02.12.2026. *)
r = z /. Solve[z^3 == Exp[I Pi/4], z];
Print["Kubikwurzeln, Winkel in Grad: ", Sort[Mod[Arg[r]/Degree, 360]]];
m = Sort[Table[(1 + Sqrt[2] Cos[Pi/12 + 2 Pi k/3])^2, {k, 0, 2}]];
Print["Brannen bei 15 Grad (exakt): ", FullSimplify[m]];
Print["K = ", FullSimplify[Total[m]/Total[Sqrt[m]]^2], ",  m_mu/m_tau = ", FullSimplify[m[[2]]/m[[3]]], " = ", N[m[[2]]/m[[3]], 12]];
Print["Reell R1: Endtangente = ", N[ArcTan[3]/Degree, 8], " Grad;  R2: Sehne = ", N[ArcTan[1/3]/Degree, 8], " Grad"];
Print["Skalierung: Sehne(lambda) bei R1 = ArcTan[lambda] -> lambda=2: ", N[ArcTan[2]/Degree, 8]];
kern[k_] := {(Cos[3 k] - 3 Cos[k])/(2 Sqrt[2]), (Sin[3 k] - Sin[k])/(2 Sqrt[2]), Cos[2 k]/Sqrt[2]};
Print["Kern-Kubus bei 45 Grad: ", FullSimplify[kern[Pi/4]]];
d = FindRoot[(1 + Sqrt[2] Cos[x + 2 Pi/3])/(1 + Sqrt[2] Cos[x]) - Sqrt[0.51099895/1776.86], {x, 0.22}];
Print["gemessene Phase: ", N[(x /. d)/Degree, 8], " Grad; Pi/12 - delta = ", N[Pi/12 - (x /. d), 8], " rad"];
