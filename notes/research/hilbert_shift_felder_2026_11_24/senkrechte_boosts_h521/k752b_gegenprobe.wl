(* k752b: Gegenprobe zu H521 (Vorab_H521.md, Commit 8fbfbbff). Teil A symbolisch, Katalogwerte numerisch. *)
boost[v_] := Module[{g = 1/Sqrt[1 - v . v]}, ArrayFlatten[{{{{g}}, {-g v}}, {Transpose[{-g v}], IdentityMatrix[3] + (g - 1) Outer[Times, v, v]/(v . v)}}]];
ft[e_, b_] := {{0, -e[[1]], -e[[2]], -e[[3]]}, {e[[1]], 0, -b[[3]], b[[2]]}, {e[[2]], b[[3]], 0, -b[[1]]}, {e[[3]], -b[[2]], b[[1]], 0}};
st[L_] := Module[{F = L . ft[{0, 0, 1}, {0, 0, 1}] . Transpose[L], e, b, u}, e = F[[2 ;; 4, 1]]; b = {-F[[3, 4]], F[[2, 4]], -F[[2, 3]]};
   u = (e . e + b . b)/2; {(e . e - b . b)/(2 u), e . b/u, (Cross[e, b] . Cross[e, b])/u^2, u}];
as = {a > 0, b > 0, c > 0};
s1 = FullSimplify[st[boost[{Tanh[a], 0, 0}]], as];
Print["Schub a entlang x: {b_S, b_C, b_3^2, u} = ", s1, "; u - cosh 2a = ", FullSimplify[s1[[4]] - Cosh[2 a], as]];
s2 = FullSimplify[st[boost[{0, Tanh[b], 0}] . boost[{Tanh[a], 0, 0}]], as];
Print["Schub a (x), dann b (y): b_S = ", s2[[1]], "; u - (2 cosh^2 a cosh^2 b - 1) = ", FullSimplify[s2[[4]] - (2 Cosh[a]^2 Cosh[b]^2 - 1), as],
  "; b_C u - 1 = ", FullSimplify[s2[[2]] s2[[4]] - 1, as]];
s3 = FullSimplify[st[boost[{0, 0, Tanh[c]}]], as];
Print["Schub c entlang z: ", s3];
(* allgemeiner Boost v = (p, q, r): u = 2 Gamma_quer^2 - 1 mit Gamma_quer^2 = 1 + g^2 (p^2 + q^2) *)
s4 = st[boost[{p, q, r}]];
Print["allgemeiner Boost: b_S = ", FullSimplify[s4[[1]], p^2 + q^2 + r^2 < 1], "; u - (1 + 2 (p^2+q^2)/(1-p^2-q^2-r^2)) = ",
  FullSimplify[s4[[4]] - (1 + 2 (p^2 + q^2)/(1 - p^2 - q^2 - r^2)), p^2 + q^2 + r^2 < 1]];
cas[j_] := Sqrt[j (j + 1)]; lin[j_] := j + 1/2;
gam[ar_, js_] := g /. FindRoot[Sum[2 Exp[-2 Pi g ar[j]], {j, js}] == 1, {g, 1/5}, WorkingPrecision -> 25];
half = Range[1/2, 80, 1]; int = Range[1, 80];
Print["KrS, KrE, GzS, GzE = ", N[{gam[cas, half], gam[lin, half], gam[cas, int], gam[lin, int]}, 9], "; ln3/(2 Pi) = ", N[Log[3]/(2 Pi), 9]];
all = Range[1/2, 80, 1/2];
s1c = g /. FindRoot[Sum[Exp[-2 Pi g cas[j]], {j, all}] == 1, {g, 1/5}, WorkingPrecision -> 25];
e2c = g /. FindRoot[Sum[2 Exp[-2 Pi g lin[j]], {j, all}] == 1, {g, 1/5}, WorkingPrecision -> 25];
dl = g /. FindRoot[Sum[2 Exp[-2 Pi g cas[j]], {j, all}] == 1, {g, 1/5}, WorkingPrecision -> 25];
Print["E2/S1 = ", N[e2c/s1c, 9], "; sqrt(gamma_L) = ", N[Sqrt[dl/(Log[2]/(Pi Sqrt[3]))], 9]];
