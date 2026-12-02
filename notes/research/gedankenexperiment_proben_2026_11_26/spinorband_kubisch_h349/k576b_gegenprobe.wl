(* k576b (Gegenprobe H349, unabhaengig): Naht, Holonomie, Doppelwinkel, K-3. *)
y[t_] := t^3; kap[t_] := y''[t]/(1 + y'[t]^2)^(3/2);
Print["Tangentenwinkel (Grad): ", N[ArcTan[y'[{-1, 1}]]/Degree, 10], "; Kruemmung: ", Simplify[kap /@ {-1, 1}], "; Gesamtdrehung: ", ArcTan[y'[1]] - ArcTan[y'[-1]]];
Print["Bogenlaenge: ", NIntegrate[Sqrt[1 + 9 s^4], {s, -1, 1}, WorkingPrecision -> 20]];
gS = {{0, 1}, {1, 0}}; gD = {{0, -1}, {1, 0}};
Print["det gS = ", Det[gS], ", gS^2 = ", MatrixPower[gS, 2], "; det gD = ", Det[gD], ", gD^2 = ", MatrixPower[gD, 2], ", gD^4 = ", MatrixPower[gD, 4]];
bil[{e_, b_}] := {e^2 - b^2, 2 e b};
Print["GS: ", Expand[bil[gS . {e, b}]], "  GD: ", Expand[bil[gD . {e, b}]]];
Print["Doppelwinkel-Rest: ", Simplify[bil[RotationMatrix[a] . {e, b}] - RotationMatrix[2 a] . bil[{e, b}]]];
Print["Licht 45 -> ", ArcTan @@ (gD . {1, 1})/Degree, " Grad"];
B = 0.5494056;
Sl = {Log[3]/2, 1, B, ArcTanh[B], Log[3], Pi, NIntegrate[Sqrt[1 + 9 s^4], {s, -1, 1}], 2 Sqrt[2]};
Print["K-3 naechstes K an 2 je S: ", N[First[MinimalBy[Table[(Pi/2 + n Pi)/#, {n, 0, 2}], Abs[# - 2] &]] & /@ Sl]];
Print["K = 2 braucht S = ", Table[(Pi/2 + n Pi)/2, {n, 0, 2}]];
