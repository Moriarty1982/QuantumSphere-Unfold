(* Punkt 91, Gegenprobe: X_aa und kappa bei t1 = 242/100, s = 159/100, B = e1 (k = 9), unabhängig von Python integriert *)
S = {{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau = {0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
A = S/Sqrt[15]; Cm = DiagonalMatrix[tau]/4; Id = IdentityMatrix[16];
Print["A.A == -1: ", Simplify[A.A == -Id]];
Cb = (Cm - A.Cm.A)/2;
Print["60 Cb Zeile e0: ", 60 Cb[[1]]];
B = 2; (* e1, 1-basiert *)
W = Id; W[[1,1]] = 0; W[[B,B]] = 0; W[[1,B]] = -1; W[[B,1]] = 1;
Pm = DiagonalMatrix[Table[If[i==1||i==B,1,0],{i,16}]];
K = 2 (Pm.Cb.(Id-Pm) + (Id-Pm).Cb.Pm);
t0 = 1/2; t1 = 242/100; s = 159/100;
evo[v0_] := Module[{x}, x /. First@NDSolve[{x'[t] == (A - I Cm/t^3).x[t], x[t0] == v0}, x, {t, t0, t1}, WorkingPrecision -> 30, PrecisionGoal -> 20, AccuracyGoal -> 20, MaxSteps -> Infinity]][t1];
ua = evo[SetPrecision[Id[[B]], 30]]; ub = evo[SetPrecision[Id[[9]], 30]];
Rs = Cos[s] Id + Sin[s] A; M = W.Rs.W;
a = M.ua; b = M.ub;
Xaa = Re[Conjugate[a].K.a]; kap = Conjugate[a].K.b;
Print["X_aa = ", N[Xaa, 12]];
Print["kappa = ", N[kap, 12], ", arg/Pi = ", N[Arg[kap]/Pi, 8]];
Print["Python: X_aa = -0.0310888587, kappa = 0.122913 - 0.078150 I"];

(* Teil 2: J'(1/2) und J''(1/2) exakt für u = [e_A, cosθ e_B + sinθ e^{iφ} e8] *)
t = 1/2; L = A - I Cm/t^3; Q = Cm.A - A.Cm; Q2 = ConjugateTranspose[L].Q + Q.L;
f[aa_, bb_] := Module[{v1 = Id[[aa+1]], v2 = Cos[th] Id[[bb+1]] + Sin[th] Exp[I ph] Id[[9]]},
  {FullSimplify[ComplexExpand[Conjugate[v1].Q.v1 + Conjugate[v2].Q.v2], Element[{th,ph}, Reals]],
   FullSimplify[ComplexExpand[Conjugate[v1].Q2.v1 + Conjugate[v2].Q2.v2], Element[{th,ph}, Reals]]}];
Do[Print["A = e", p[[1]], ", B = e", p[[2]], ":  J'(1/2) = ", InputForm[First[f@@p]], " ;  J''(1/2) = ", InputForm[Last[f@@p]]], {p, {{2,1},{2,10},{3,1}}}]
