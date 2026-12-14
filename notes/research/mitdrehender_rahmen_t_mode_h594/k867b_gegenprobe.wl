(* k867b -- unabhaengige Gegenprobe zu H594 in Wolfram Language (Euler-Lagrange direkt, ohne Zustandsraum-Code aus k867) *)
L1 = (x'[t] - w y[t])^2 + (y'[t] + w x[t])^2 - (k^2 + m^2) (x[t]^2 + y[t]^2) - g x[t]^2;
eqs = D[D[L1, #'[t]], t] - D[L1, #[t]] & /@ {x, y};
sub = {x -> Function[t, a Exp[I nu t]], y -> Function[t, b Exp[I nu t]]};
mat = Normal@CoefficientArrays[Simplify[(eqs /. sub) Exp[-I nu t]], {a, b}][[2]];
det = Factor[Det[mat]];
Print["W1 det (g=0) = ", Factor[det /. g -> 0]];
Print["W1 Wurzeln nu (g=0): ", Simplify[nu /. Solve[(det /. g -> 0) == 0, nu], k^2 + m^2 > 0]];
p = Collect[Expand[det/4] /. nu -> Sqrt[X], X];
Print["W2 Polynom in X = nu^2: ", p];
Print["W3 Diskriminante: ", Factor[Discriminant[p, X]]];
Erot = x'[t]^2 + y'[t]^2 + (k^2 + m^2 - w^2) (x[t]^2 + y[t]^2);
sol = {x -> Function[t, Cos[(Om - w) t]], y -> Function[t, Sin[(Om - w) t]]};
Print["W4 E_rot(N+) = ", Simplify[Erot /. sol /. Om -> Sqrt[k^2 + m^2]]];
Print["W5 dnu/dk der negativen Mode: ", D[w - Sqrt[k^2 + m^2], k]];
Print["W6 Zusammenstoss nur g<0: g = ", Solve[Discriminant[p, X] == 0, g]];
(* W7: Zustandsraum aus EL von Hand: x'' = 2 w y' - (A + g) x, y'' = -2 w x' - A y; Bandkante A = 0, w = 2, g = 1/2 *)
Az = {{0,0,1,0},{0,0,0,1},{-1/2,0,0,4},{0,0,-4,0}};
Print["W7 Jordan-Form an der Bandkante: ", JordanDecomposition[Az][[2]]];
(* W8 Kontrolle H562: M positiv, T negativ, k = 2, m = 1 *)
LH = (qM'[t]^2 - 4 qM[t]^2)/2 - (qT'[t]^2 - 4 qT[t]^2)/2 - (qM[t] - qT[t])^2/2;
Print["W8 EL H562: ", Simplify[D[D[LH, #'[t]], t] - D[LH, #[t]] & /@ {qM, qT}]];
AH = {{0,0,1,0},{0,0,0,1},{-5,1,0,0},{-1,-3,0,0}};
Print["W8 Jordan-Form H562 (k=2, m=1): ", JordanDecomposition[AH][[2]]];
(* W9 M2: Steifigkeit am drehenden Hintergrund *)
L2 = (x'[t] - w y[t])^2 + (y'[t] + w (f + x[t]))^2 - k^2 (x[t]^2 + y[t]^2) - m^2 ((f + x[t])^2 + y[t]^2) - lam ((f + x[t])^2 + y[t]^2)^2 /. w -> Sqrt[m^2 + 2 lam f^2];
q2 = Normal[Series[L2 /. {x[t] -> e X1, y[t] -> e Y1, x'[t] -> e V1, y'[t] -> e W1}, {e, 0, 2}]];
Print["W9 lineare Terme: ", Simplify[Coefficient[q2, e, 1]]];
Print["W9 Steifigkeit: ", Simplify[-D[Coefficient[q2, e, 2], {{X1, Y1}, 2}]]];
