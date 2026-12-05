(* H440 / k670b: Gegenprobe in Wolfram Language. Ausfuehrung im Wolfram-Evaluator; Ausgabe wortgetreu in k670b_out.txt (Warnung nur: Global symbols undefined, kein Nullrest-Problem) *)
p1 = {p1x, p1y, p1z}; q1 = {q1x, q1y, q1z}; p2 = {p2x, p2y, p2z}; q2 = {q2x, q2y, q2z};
E1 = p1 + s1 q1; B1 = p1 - s1 q1; E2 = p2 + s2 q2; B2 = p2 - s2 q2;
Print["T1 W - (4 p1.p2 + 4 s1 s2 q1.q2) = ", Simplify[2 (E1.E2 + B1.B2) - (4 p1.p2 + 4 s1 s2 q1.q2)]];
Sint = Cross[E1, B2] + Cross[E2, B1];
Print["T1 S_int - (2 s1 q1xp2 - 2 s2 p1xq2) = ", Simplify[Sint - (2 s1 Cross[q1, p2] - 2 s2 Cross[p1, q2])]];
Print["T1 d2S/ds1ds2 = ", Simplify[D[Sint, s1, s2]]];
beta = 0.5494056`; x = beta^2;
pM = {1, beta, 0}/(2 Sqrt[1 + x]); qM = {1, -beta, 0}/(2 Sqrt[1 + x]);
Print["T1 J(omega) um z, omega=0,Pi/6,..,Pi: ", Table[4 qM.(RotationMatrix[w, {0, 0, 1}].qM), {w, 0, Pi, Pi/6}] // N];
Print["T1 J(omega) um x: ", Table[4 qM.(RotationMatrix[w, {1, 0, 0}].qM), {w, 0, Pi, Pi/6}] // N];
Print["T1 K(omega) um x: ", Table[4 pM.(RotationMatrix[w, {1, 0, 0}].pM), {w, 0, Pi, Pi/6}] // N];
X = PauliMatrix[1]; Z = PauliMatrix[3]; id = IdentityMatrix[2];
Hs = -G (KroneckerProduct[X, id] + KroneckerProduct[id, X]) + J KroneckerProduct[Z, Z];
Print["T2 Eigenwerte: ", Eigenvalues[Hs]];
E0[Jv_] := -Sqrt[Jv^2 + 4 G^2];
Print["T2 E0(J)-E0(-J) = ", Simplify[E0[J] - E0[-J]]];
Print["T2 Reihe E0(J)-E0(0) = ", Series[E0[J] - E0[0], {J, 0, 6}, Assumptions -> G > 0]];
Print["T2 Verschiebung <= 0 (Assuming G>0): ", Simplify[E0[J] - E0[0] <= 0, Assumptions -> G > 0 && Element[J, Reals]]];
Print["T2 numerisch G=1: Eigenwerte J=0.5: ", Sort[N[Eigenvalues[Hs /. {G -> 1, J -> 0.5}]]]];
gs = Eigensystem[N[Hs /. {G -> 1, J -> 2}]]; v = First[gs[[2]][[Ordering[gs[[1]], 1]]]];
Print["T2 <Z1Z2>_GS (J=2): ", Chop[Conjugate[v].KroneckerProduct[Z, Z].v/(Conjugate[v].v)], "  <Z1>_GS: ", Chop[Conjugate[v].KroneckerProduct[Z, id].v/(Conjugate[v].v)]];
Print["T4 Exponenten: E ~ -J^2/(4G) mit J ~ r^(-m): Series fuer m=n (Fall A) und 2n (Fall B), Skalierung d lnE/d ln r:"];
Do[Print["  Fall A n=", n, ": ", Simplify[r D[Log[Jv^2 /. Jv -> r^(-n)], r]], "  Fall B n=", n, ": ", Simplify[r D[Log[Jv^2 /. Jv -> r^(-2 n)], r]],
   "  Kraft F=-dE/dr (A, A0>0, E=-A0 r^(-2n)): ", Simplify[-D[-A0 r^(-2 n), r]]], {n, 1, 3}];
