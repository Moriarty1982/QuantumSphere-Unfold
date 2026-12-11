(* Gegenprobe der Kernpunkte von k817 (H548) und k818 (H549), Wolfram Language, ein Lauf über den Wolfram-Dienst, 11.12.2026 *)
i={{0,1},{-1,0}}; j={{1,0},{0,-1}}; kk=j.i; d[t_]:=MatrixExp[-t i/2];
ue[K_]:=j+(K/2) i; tau0=-2 ArcTan[3/Sqrt[2]]; c=tau0/(2 Pi);
r1={"ueff^2"->Simplify[ue[K].ue[K]], "det"->Det[ue[K]], "rank1 K"->Solve[Det[ue[K]]==0,K], "ker K=2"->NullSpace[ue[2]], "ker K=-2"->NullSpace[ue[-2]]};
psi[s_]:=MatrixExp[-K s i/2].MatrixExp[s ue[K]]; u[s_]:=d[K s].j.Inverse[d[K s]];
r2="ode"->FullSimplify[D[psi[s],s]-u[s].psi[s]];
r3={"var1"->Simplify[(K r w/(k+c)) - (2 K r w/(2k+2c))], "k795"->Solve[K r/(k+c)==4 w/(2k+2c),w]};
beta[k_,s_]:=2/(k+s c);
r4={"beta4+"->N[beta[4,1],18],"beta4-"->N[beta[4,-1],18],"beta3"->N[beta[3,1],18],"betaprime3"->N[Sqrt[1-beta[3,1]^2],18],"cos2a"->FullSimplify[2 Cos[tau0]]};
(* je (s, M, k): {T.p==p, T.p==-p, T.T.p==p, T.T.p==-p}, T = M.d(2 Pi k), p im Kern von j + s i; M: 0 ohne, 1 k-Matrix, 2 d(Pi) *)
tab=Table[{s,k,m, With[{T=Switch[m,0,IdentityMatrix[2],1,kk,2,d[Pi]].d[2 Pi k], p=First[NullSpace[j+s i]]}, {T.p===p, T.p===-p, (T.T).p===p, (T.T).p===-p}]},{s,{1,-1}},{m,0,2},{k,3,4}];
r5={"kk"->kk,"dPi"->d[Pi],"d2Pi"->d[2Pi]};
Print[{r1,r2,r3,r4,r5,tab}]
