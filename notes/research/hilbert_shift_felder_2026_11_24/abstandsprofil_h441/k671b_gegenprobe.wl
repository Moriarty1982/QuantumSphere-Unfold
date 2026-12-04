(* H441 / k671b: Gegenprobe in Wolfram Language (3 Auswertungen: T1; T2; T3+T4). Ausgabe wörtlich in k671b_out.txt *)
(* --- Block 1: T1 (Symbol E ist geschuetzt, daher Ef, Bf) --- *)
v = 5494056/10000000;
Print["== T1 =="];
Rh = {Cos[al], Sin[al], 0}; Ef = (1 - v^2) Rh/(4 Pi RR^2 (1 - v^2 Sin[al]^2)^(3/2)); Bf = Cross[{v, 0, 0}, Ef];
Print["E.B = ", Simplify[Ef . Bf]];
Print["|B|^2/|E|^2 - v^2 sin^2 = ", Simplify[(Bf . Bf)/(Ef . Ef) - v^2 Sin[al]^2]];
pp = (Ef + Bf)/2; qq = (Ef - Bf)/2;
Print["|p|^2-|q|^2 = ", Simplify[pp . pp - qq . qq]];
Print["p.q - E^2(1-v^2 sin^2)/4 = ", Simplify[pp . qq - (Ef . Ef) (1 - v^2 Sin[al]^2)/4]];
Print["Exponent |p| in R: ", Simplify[RR D[Log[pp . pp]/2, RR], RR > 0]];
Print["Exponent p.q in R: ", Simplify[RR D[Log[pp . qq], RR], RR > 0]];
Print["al=Pi/2: |B|/|E| = ", Simplify[Sqrt[(Bf . Bf)/(Ef . Ef)] /. al -> Pi/2]];
(* --- Block 2: T2 --- *)
Print["== T2 =="];
W = Expand[(2 (e1 e2 + g1 g2)/(4 Pi r)) /. {e1 -> a1 + s1 b1, g1 -> a1 - s1 b1, e2 -> a2 + s2 b2, g2 -> a2 - s2 b2}];
Print["W = ", Simplify[W]];
Print["Reduktion s^2=1: ", Simplify[Expand[W - (4 a1 a2 + 4 s1 s2 b1 b2)/(4 Pi r)] /. {s1^2 -> 1, s2^2 -> 1}]];
Print["Kreuzterme (s1 allein, s2=0): ", Simplify[Coefficient[W, s1, 1] /. s2 -> 0]];
Print["Radialintegral (Halbraum, r=1): ", 2*(2 Pi/(4 Pi)^2) (Integrate[Integrate[(rho - c)/(rho^2 - 2 rho c + 1)^(3/2), {rho, 0, 1/(2 c)}], {c, 0, 1}] + Integrate[Integrate[(rho - c)/(rho^2 - 2 rho c + 1)^(3/2), {rho, 0, Infinity}], {c, -1, 0}])];
Print["Bewegt N-Zerlegung (Null): ", Simplify[kx^2 (1 - vv^2)^2 + (1 + vv^2) kp^2 - ((1 + vv^2) (kp^2 + kx^2 (1 - vv^2)) - 2 vv^2 (1 - vv^2) kx^2)]];
Print["Bewegt parallel (1+b^2)=", N[1 + v^2], " perp gamma=", N[1/Sqrt[1 - v^2]]];
(* --- Block 3: T3, T4 --- *)
Print["== T3 =="];
E0 = -Sqrt[kap^2/r^2 + 4 Gam^2];
Print["Reihe: ", Normal[Series[E0 /. r -> 1/u, {u, 0, 4}]] /. u -> 1/r];
Frc = -D[E0, r]; Print["F = ", Simplify[Frc, kap > 0 && Gam > 0 && r > 0]];
Print["F<0 ?: ", Simplify[Frc < 0, kap > 0 && Gam > 0 && r > 0]];
Print["F Reihe r->oo: ", Normal[Series[Frc /. r -> 1/u, {u, 0, 5}]] /. u -> 1/r, " ; r->0: ", Normal[Series[Frc, {r, 0, 1}]]];
Print["Hellmann-Feynman <ZZ> = dE0/dJ: ", Simplify[D[-Sqrt[J^2 + 4 Gam^2], J]]];
Print["{r/ell,E0,<ZZ>} kappa=2,Gam=1: ", Table[{x, N[-Sqrt[(2/x)^2 + 4]], N[-(2/x)/Sqrt[(2/x)^2 + 4]]}, {x, {1/10, 1/2, 1, 2, 10}}]];
Print["== T4 =="];
fn = r^a; lap = Simplify[D[fn, {r, 2}] + 3/r D[fn, r] - m (m + 2)/r^2 fn];
Print["radial: ", Factor[Simplify[lap r^2/fn]]];
Print["Loesungen: ", Solve[a (a + 2) == m (m + 2), a]];
Print["m=0..4: ", Table[Simplify[(lap /. m -> mm) /. {{a -> mm}, {a -> -mm - 2}}], {mm, 0, 4}]];
Print["E0 4D Reihe: ", Normal[Series[-Sqrt[k4^2/r^4 + 4 Gam^2] /. r -> 1/u, {u, 0, 8}]] /. u -> 1/r];
Print["4D: Delta4 (1/r^2) = 0 bei r>0: ", Simplify[D[r^-2, {r, 2}] + 3/r D[r^-2, r]]];
