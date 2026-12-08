(* Wolfram-Gegenprobe Punkt 85: für w = P + Q (P in der Ebene (e0, e_B)) und w' = Q − P gilt exakt
   J(w) = J(w'), Kreuzterm X0 = 0 (C diagonal), m(P+Q) = a0 + X/2 − Sqrt[(b0 − X/2)^2 + (c0 + Y)^2], m(Q−P) = a0 − X/2 − Sqrt[(b0 + X/2)^2 + (c0 − Y)^2].
   Geprüft exakt an ganzzahligen Zufallszuständen (SeedRandom[85]) für alle 7 unteren B (Index-Basis 1, 10–15). *)
(* S, tau wie in k_familie_b.wl *)
Cm=DiagonalMatrix[tau/4]; A=S/Sqrt[15];
J[v_]:=Re[Tr[ConjugateTranspose[v].Cm.v]];
m[v_]:=Module[{a=(J[v]+J[A.v])/2,b=(J[v]-J[A.v])/2,c=Re[Tr[ConjugateTranspose[v].Cm.A.v]]},a-Sqrt[b^2+c^2]];
SeedRandom[85];
test[B_]:=Module[{w=RandomInteger[{-5,5},{16,2}]+I RandomInteger[{-5,5},{16,2}],P,Q,X,X0,Y,a0,b0,c0},
 P=ConstantArray[0,{16,2}]; P[[{1,B+1}]]=w[[{1,B+1}]]; Q=w-P;
 X0=2Re[Tr[ConjugateTranspose[P].Cm.Q]]; X=2Re[Tr[ConjugateTranspose[A.P].Cm.(A.Q)]]; Y=Re[Tr[ConjugateTranspose[P].Cm.A.Q]+Tr[ConjugateTranspose[Q].Cm.A.P]];
 a0=(J[P]+J[Q]+J[A.P]+J[A.Q])/2; b0=(J[P]+J[Q]-J[A.P]-J[A.Q])/2; c0=Re[Tr[ConjugateTranspose[P].Cm.A.P]+Tr[ConjugateTranspose[Q].Cm.A.Q]];
 {X0, Simplify[m[P+Q]-(a0+X/2-Sqrt[(b0-X/2)^2+(c0+Y)^2])], Simplify[m[Q-P]-(a0-X/2-Sqrt[(b0+X/2)^2+(c0-Y)^2])], J[P+Q]-J[Q-P]}];
Print[Table[test[B],{B,{1,10,11,12,13,14,15}}]];
