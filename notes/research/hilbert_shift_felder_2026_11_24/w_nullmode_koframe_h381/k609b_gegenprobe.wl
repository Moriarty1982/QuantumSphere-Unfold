(* k609b (H381): Gegenprobe in Wolfram Language. Kontrollen, Bedingung aus B symbolisch, Stichproben aus A (NDSolve, maschinengenau). *)
ClearAll["Global`*"];
(* 1. Kontrollen *)
Hg = {{0, g, g}, {g, 0, g}, {g, g, e}};
Print["Eigenwerte eps=0: ", Eigenvalues[Hg /. e -> 0] // Simplify];
Print["Eigenwerte eps=2g: ", Eigenvalues[Hg /. e -> 2 g] // Simplify];
Print["det(3g I - H): ", Factor[Det[3 g IdentityMatrix[3] - Hg]]];
Pm = {{1/Sqrt[2], 1/Sqrt[2], 0}, {1/Sqrt[2], -1/Sqrt[2], 0}, {0, 0, 1}};
Csonde = {{0, 1/4, 0}, {1/4, 0, 0}, {0, 0, 0}};
Print["Nullrest P^T H P - Hsdp: ", Simplify[Transpose[Pm].Hg.Pm - {{g, 0, Sqrt[2] g}, {0, -g, 0}, {Sqrt[2] g, 0, e}}]];
Print["Nullrest P^T C P - diag: ", Simplify[Transpose[Pm].Csonde.Pm - DiagonalMatrix[{1/4, -1/4, 0}]]];
dv = {1, -1, 0}/Sqrt[2]; Pd = Outer[Times, dv, dv];
Print["Nullrest [P_d, H+F C]: ", Simplify[Pd.(Hg + F Csonde) - (Hg + F Csonde).Pd]];
(* Beispiel #628 *)
sy = {{0, -I}, {I, 0}}; sz = {{1, 0}, {0, -1}}; pr = {2, -1 + I}/Sqrt[6]; Cc = sz/4; t = 1/2; F0 = 1/t^3;
Ht = sy + F0 Cc; A1 = I (sy.Cc - Cc.sy); A2 = I (Ht.A1 - A1.Ht);
{J0, J1, J2} = Simplify[Conjugate[pr].# .pr] & /@ {Cc, A1, A2};
Hub = (J1/J0 - 1/t)/3; acc = (J2/J0 - (J1/J0)^2 + 1/t^2)/3 + Hub^2;
Print["(J,J',J'')=", {J0, J1, J2}, " H=", Hub, " a''/a=", acc, "; Nullreste: ", {J0 - 1/12, J1 - 1/3, J2 - 1, Hub - 2/3, acc - 4/9}];
(* 2. Bedingung B *)
Be = {{g + F/4, Sqrt[2] g}, {Sqrt[2] g, e}};
Print["det B = ", Expand[Det[Be]], "; Differenz zu e(g+F/4)-2g^2: ", Simplify[Det[Be] - (e (g + F/4) - 2 g^2)]];
Print["Loesung F bei g=1, e: ", Solve[e (1 + F/4) == 2, F]];
Print["e=2, g=1: Wert e(g+F/4)-2g^2 = ", Simplify[(e (g + F/4) - 2 g^2) /. {e -> 2, g -> 1}]];
Ff[t_, rho_] := rho/t + 1/t^3;
Print["rho=-1: F(t)=0 bei t = ", Solve[Ff[t, -1] == 0 && t > 0, t]];
Print["rho=0: ", Solve[Ff[t, 0] == 0 && t > 0, t], "  rho=1: ", Solve[Ff[t, 1] == 0 && t > 0, t]];
(* 3. Stichproben aus A (g=1, eps=2) *)
Z = {{1 + 0.5 I, 0.3}, {0.1 - 0.2 I, 0.3}, {0.7, 0.4 - 0.6 I}};
cols = Orthogonalize[Transpose[Z]];  (* orthonormale Spalten, Basis (s,d,p) *)
u0 = Transpose[cols];
Pdd = Total[Abs[u0[[2]]]^2]; Ps0 = Total[Abs[u0[[1]]]^2];
Print["P_s(t0)=", Ps0, " P_d=", Pdd, " J(t0)=", (Ps0 - Pdd)/4];
Cm = DiagonalMatrix[{1/4, -1/4, 0}];
Mm[eps_] := {{1, 0, Sqrt[2]}, {0, -1, 0}, {Sqrt[2], 0, eps}};
Do[
 With[{rho = c[[1]], t0 = c[[2]], eps = c[[3]]},
  Module[{sol, u1, u2, Jf, ts, vals, jmin, tmin},
   sol = NDSolve[{I u1'[t] == (Mm[eps] + Ff[t, rho] Cm).u1[t], I u2'[t] == (Mm[eps] + Ff[t, rho] Cm).u2[t],
      u1[t0] == u0[[All, 1]], u2[t0] == u0[[All, 2]]}, {u1, u2}, {t, t0, 200},
     Method -> "StiffnessSwitching", AccuracyGoal -> 12, PrecisionGoal -> 10, MaxSteps -> Infinity];
   Jf[x_?NumericQ] := Re[Conjugate[u1[x] /. sol[[1]]].Cm.(u1[x] /. sol[[1]]) + Conjugate[u2[x] /. sol[[1]]].Cm.(u2[x] /. sol[[1]])];
   ts = Range[t0, 200, 0.01];
   vals = Jf /@ ts;
   jmin = Min[vals]; tmin = ts[[First[Ordering[vals, 1]]]];
   Print["rho=", rho, ", t0=", t0, ", eps=", eps, ": J(t0)=", Jf[t0], " J(5)=", Jf[5.], " J(50)=", Jf[50.], " J(200)=", Jf[200.],
    " min J=", jmin, " bei t=", tmin, "; J>0 stets: ", jmin > 0];
   Print["   max|u^dag u - I| bei t=200: ", Max[Abs[ConjugateTranspose[{u1[200.], u2[200.]} /. sol[[1]]].({u1[200.], u2[200.]} /. sol[[1]]) - IdentityMatrix[2]]],
    "; |P_d(200)-P_d|: ", Abs[Total[Abs[{(u1[200.] /. sol[[1]])[[2]], (u2[200.] /. sol[[1]])[[2]]}]^2] - Pdd]];
  ]],
 {c, {{-1, 1, 2}, {0, 0.5, 2}, {1, 2, 2}, {-1, 1, 0}}}];
