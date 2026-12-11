(* k853b · Gegenprobe zu H580 (exakte Aussagen), Wolfram Language *)
i = {{0, 1}, {-1, 0}}; j = {{1, 0}, {0, -1}}; k = {{0, 1}, {1, 0}}; one = IdentityMatrix[2];
u[s_, t_] := s i + Cos[t] j + Sin[t] k;
jc = Cos[ch] j + Sin[ch] k; kc = -Sin[ch] j + Cos[ch] k;
m[a_] := Cos[a] one + Sin[a] jc;
z[M_] := FullSimplify[M] === {{0, 0}, {0, 0}};
Print["W1 Ruhestellen s=+1: ", z[u[1, ch + Pi/2].m[Pi/4]] && z[u[1, ch - Pi/2].m[3 Pi/4]]];
Print["W2 Ruhestellen s=-1: ", z[u[-1, ch - Pi/2].m[Pi/4]] && z[u[-1, ch + Pi/2].m[3 Pi/4]]];
Print["W3 Ad(i): u(s,t) -> u(s,t+Pi), jc -> -jc: ", z[i.u[s, t].Inverse[i] - u[s, t + Pi]] && z[i.jc.Inverse[i] + jc]];
Print["W4 Ad(kc): u(s,t) -> u(-s, 2ch+Pi-t), jc -> -jc: ", z[kc.u[s, t].Inverse[kc] - u[-s, 2 ch + Pi - t]] && z[kc.jc.Inverse[kc] + jc]];
Print["W5 Ad(jc): jc fest, u(s,t) -> u(-s, 2ch-t): ", z[jc.jc.Inverse[jc] - jc] && z[jc.u[s, t].Inverse[jc] - u[-s, 2 ch - t]]];
Print["W6 det m(a) = Cos[2a]: ", FullSimplify[Det[m[a]] - Cos[2 a]] === 0];
Print["W7 keine weiteren Ruhestellen: Loesungen von u.m = 0 mit s^2 = 1 (ch = 0): ",
  Reduce[(And @@ Thread[Flatten[(s i + c j + d k).(Cos[a] one + Sin[a] j)] == 0]) && s^2 == 1 && c^2 + d^2 == 1 && 0 <= a < Pi, {s, c, d, a}, Reals]];
(* allgemeine Konjugationen, die jc umkehren: x = p i + q kc *)
x = p i + q kc;
Print["W8 Ad(p i + q kc) kehrt jc um fuer q^2 != p^2: ", FullSimplify[x.jc.Inverse[x] + jc, q^2 != p^2] === {{0, 0}, {0, 0}}];
Print["W9 Bild von i unter Ad(p i + q kc) (Koeffizient von i): ", FullSimplify[Tr[x.i.Inverse[x].Transpose[i]]/2, q^2 != p^2]];
