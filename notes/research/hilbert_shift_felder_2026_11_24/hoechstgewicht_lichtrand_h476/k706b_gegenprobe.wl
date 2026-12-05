(* k706b Gegenprobe zu H476 (Wolfram, exakt), Dimension 4 (L(e), R(e) wie k704b/k705b), dazu Dimensionsformeln fuer n = 8. *)
lm = {{0, 0, -1, 0}, {0, 0, 0, 1}, {1, 0, 0, 0}, {0, -1, 0, 0}}; rm = {{0, 0, -1, 0}, {0, 0, 0, -1}, {1, 0, 0, 0}, {0, 1, 0, 0}};
gm = -lm/2 - rm; jl = Inverse[lm].rm; xs = {x0, x1, x2, x3};
Print["G + L(1/2 + J) = ", gm + lm.(IdentityMatrix[4]/2 + jl), "  J = ", jl];
lie[f_] := Expand[Grad[f, xs].(gm.xs)];
z = x0 + I x2; zb = x0 - I x2; u = x1 + I x3; ub = x1 - I x3;
Print["Ladungen: z ", Simplify[lie[z]/z], ", u ", Simplify[lie[u]/u], ", ub ", Simplify[lie[ub]/ub]];
Do[Print["k=", k, " a,b, harmonisch, |q| fuer z^a u^b und z^a ub^b: ",
   Table[{a, k - a, Simplify[Laplacian[z^a u^(k - a), xs]] == 0, Abs[Simplify[lie[z^a u^(k - a)]/(z^a u^(k - a))]], Abs[Simplify[lie[z^a ub^(k - a)]/(z^a ub^(k - a))]], "k+lambda/2=", k + (2 a - k)/2}, {a, k, 0, -1}]], {k, 1, 3}];
Print["n=8: dim Richtungsrand (harmonisch Grad k in 6 Var.) k=1..4: ", Table[Binomial[k + 5, 5] - Binomial[k + 3, 5], {k, 1, 4}], ";  Kernrand (2 Var.): ", Table[Binomial[k + 1, 1] - Binomial[k - 1, 1], {k, 1, 4}]];
Print["K(k,lambda) symmetrisch: ", Simplify[(2/3 - (k^2 - l^2)/(3 k^2)) - (2/3 - (k^2 - (-l)^2)/(3 k^2))]];
