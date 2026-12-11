(* k833b Gegenprobe H564, Teile a-c exakt *)
J = DiagonalMatrix[{1, 1, -1, -1}]; X = Array[x, {4, 4}];
c = (IdentityMatrix[4] + J)/2; a = (IdentityMatrix[4] - J)/2; n = a.X.c;
f = IdentityMatrix[4] + w J; q = (1 + w)/(1 - w);
Print["a N^2=0: ", Simplify[n.n] === ConstantArray[0, {4, 4}]];
Print["a JNJ=-N: ", Simplify[J.n.J + n] === ConstantArray[0, {4, 4}]];
Print["a FNF^-1=N/q: ", Simplify[f.n.Inverse[f] - n/q] === ConstantArray[0, {4, 4}]];
Print["a exp(2 ArcTanh w)=q: ", FullSimplify[Exp[2 ArcTanh[w]] == q, 0 < w < 1]];
Print["a 1/2+J = J(1+J/2): ", IdentityMatrix[4]/2 + J == J.(IdentityMatrix[4] + J/2)];
Print["b w=1/2 -> q=", q /. w -> 1/2, "; K=2/3 -> q=", q /. w -> 2/3];
b = 0.5494056`30; Print["b (1+b)/(1-b)=", N[(1 + b)/(1 - b), 15], "  e^(2b)=", N[Exp[2 b], 15]];
i = {{0, 1}, {-1, 0}}; j = {{1, 0}, {0, -1}}; k = j.i; u = j + i;
Print["c u^2=0: ", u.u == {{0, 0}, {0, 0}}, "  [k,u]=-2u: ", k.u - u.k == -2 u, "  Ad(k)u=-u: ", k.u.k == -u];
fk = MatrixExp[s k]; Print["c exp(sk)u exp(-sk) = e^-2s u: ", Simplify[fk.u.Inverse[fk] - Exp[-2 s] u] === {{0, 0}, {0, 0}}];
gL = (1 + b^2)/(1 - b^2);
Print["c q(eta_t)=", N[gL + Sqrt[gL^2 - 1], 15], "  q(c1)=", N[Sqrt[3] + Sqrt[2], 15], "  q(c2)=", N[Sqrt[5 + 4 Sqrt[2]] + Sqrt[4 + 4 Sqrt[2]], 15]];
