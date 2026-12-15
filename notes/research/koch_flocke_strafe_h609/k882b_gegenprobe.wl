(* H609 (k882) Wolfram-Gegenprobe zu a1-a4. Ausgabe von Hand in k882b_out.txt (MCP-Kernel, 15.12.2026). *)
r = (1 - 2 l)/(1 + 2 l);
w1 = FullSimplify[r /. l -> 1/4];
w2 = FullSimplify[Log[3]/2 - Log[2]/(Log[4]/Log[3])];
w3 = Solve[(n - 2)/(n + 2) == 1/(n - 1) && n > 2, n, Integers];
w4 = Solve[Sin[Pi/3] == 1/(4 l), l];
w5 = N[Log[2]/Log[4/3], 10];
w6 = Solve[(1 + 4 l s)/(1 - 4 l s) == 3, s];
cp[l_, t_] := Factor[(x^2 + 1)^2 - 16 l^2 Sin[t]^2];
w7 = {cp[1/4, Pi/6], cp[1/2, Pi/3], cp[1/4, Pi/3]};
Print["W1 r(1/4) = ", w1]; Print["W2 = ", w2]; Print["W3 ", w3]; Print["W4 ", w4];
Print["W5 n = ", w5]; Print["W6 ", w6]; Print["W7 ", w7];
