q = {0, 1/3, 2/3, 1};
d = {1, 3, 3, 1};
c = {{1, 0, 1, 0}, {0, 1, 0, 1}, {1, 1, 0, 0}, {0, 0, 1, 1}};
u = q + s;
anomalies[v_] := Expand[{2 d.u, 2 d.(u^3) + 3/2 d.(u (1 - v)),
  d.(v u)/2, u[[2]] + u[[3]]}];
polynomials = anomalies /@ c;
atOffset = polynomials /. s -> -1/2;
Print["Trace polynomials: ", InputForm[polynomials[[All, 1]]]];
Print["At s=-1/2: ", InputForm[atOffset]];
Print["Full Y cubic at s=-1/2: ", InputForm[8 atOffset[[All, 2]]]];
