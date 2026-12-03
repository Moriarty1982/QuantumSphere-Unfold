(* H393 k621b: exakte Gegenprobe zu k621_test_h393.py (Wolfram Language). Ausgabe: k621b_out.txt *)
cj[x_]:=Prepend[-Rest[x],First[x]];
mul[x_,y_]:=Module[{n=Length[x],h,a,b,c,d},If[n==1,{x[[1]]y[[1]]},h=n/2;a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];
 Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
unit[i_]:=UnitVector[16,i+1];
L8=Transpose[Table[mul[unit[8],unit[j]],{j,0,15}]];
C16=DiagonalMatrix[Join[ConstantArray[1,8],ConstantArray[-1,8]]];
core[M_]:=M[[{1,9},{1,9}]];
Cc=core[C16];L8c=core[L8];LCc=core[L8.C16];
Print["Kern C, L8, L8.C = ",Cc," ",L8c," ",LCc];
r2=Sqrt[2];
s={1,1,0}/r2;d={1,-1,0}/r2;e3={0,0,1};v={1,1,r2}/2;
Bm=Transpose[{s,e3}];
S3=DiagonalMatrix[{1,1,-1}];Jv=2 Outer[Times,v,v]-IdentityMatrix[3];
Tp={{0,0,1},{0,0,1},{1,1,0}};
ev[M_]:=Simplify[Transpose[Bm].M.Bm];
Print["S|gerade, J_v|gerade, T_perp|gerade = ",ev[S3]," ",ev[Jv]," ",ev[Tp]," ; T_perp d = ",Tp.d];
(* A *)
Print["=== A ==="];
Do[Om=RotationMatrix[t].DiagonalMatrix[{1,eps}];  (* O ist in Wolfram geschuetzt: Om *)
  c1=Reduce[And@@Thread[Flatten[Simplify[Om.Cc.Transpose[Om]-ev[S3]]]==0]&&0<=t<2Pi,t];
  c2=Reduce[And@@Thread[Flatten[Simplify[Om.LCc.Transpose[Om]-ev[Jv]]]==0]&&0<=t<2Pi,t];
  c3=Reduce[And@@Thread[Flatten[Simplify[Om.{1,1}/r2-{1,1}/r2]]==0]&&0<=t<2Pi,t];
  c4=Reduce[And@@Thread[Flatten[Simplify[Om.{1,1}/r2+{1,1}/r2]]==0]&&0<=t<2Pi,t];
  Print["det ",eps,": C->S: ",c1," | L8C->J_v: ",c2," | k45->+v: ",c3," | k45->-v: ",c4," | alle: ",
   Reduce[And@@Thread[Flatten[Simplify[Om.Cc.Transpose[Om]-ev[S3]]]==0]&&And@@Thread[Flatten[Simplify[Om.LCc.Transpose[Om]-ev[Jv]]]==0]&&(And@@Thread[Om.{1,1}/r2=={1,1}/r2]||And@@Thread[Om.{1,1}/r2==-{1,1}/r2])&&0<=t<2Pi,t]],{eps,{1,-1}}];
(* M1 *)
Print["=== M1 ==="];
Print["det T_perp/sqrt2 = ",Det[ev[Tp]/r2],"; Eigenwerte ",Eigenvalues[ev[Tp]/r2],"; det L8c = ",Det[L8c],"; Eigenwerte L8c ",Eigenvalues[L8c]];
Print["T_perp/sqrt2 . S|gerade == L8c : ",(ev[Tp]/r2).ev[S3]==L8c];
HL=ArrayFlatten[{{0 IdentityMatrix[2],Transpose[L8c]},{L8c,0 IdentityMatrix[2]}}];
Print["H_L Eigenwerte ",Eigenvalues[HL],"; H_L^2=1: ",HL.HL==IdentityMatrix[4]];
(* M2 *)
Print["=== M2 ==="];
a=Table[1+r2 Cos[dl+2Pi k/3],{k,0,2}];
Print["Sum a = ",FullSimplify[Total[a]],"; Sum a^2 = ",FullSimplify[TrigExpand[Total[a^2]]],"; K = ",FullSimplify[Total[a^2]/Total[a]^2]];
u={1,1,1}/Sqrt[3];
Print["<u|a>^2 = ",FullSimplify[(u.a)^2]," ; |a|^2 = ",FullSimplify[a.a]," ; cos^2(a,u) = ",FullSimplify[(u.a)^2/(a.a)]];
Do[ac=a[[c+1]];Print["c=",c," (C-Sonde = Generation ",c,"): tan Winkel(s,e3) = ",FullSimplify[r2 ac/(3-ac)],"; d-Anteil = ",FullSimplify[TrigExpand[((a[[Mod[c+1,3]+1]]-a[[Mod[c+2,3]+1]])^2/2)/(a.a)]]],{c,0,2}];
Print["Winkel 45 in (s,e3): a_c = ",Solve[r2 ac0==3-ac0,ac0]," ; cos(delta+2Pi c/3) = ",FullSimplify[(3/(1+r2)-1)/r2]];
(* Amplitude ∝ v *)
t0=3/(2+r2);
Print["a ∝ (1,1,sqrt2) t, Sum a=3 : t=",Simplify[t0]," Sum a^2 = ",Simplify[4 t0^2]," (Koide: 6), K = ",Simplify[4 t0^2/9],"=",N[4t0^2/9]];
t1=3/(2-r2);Print["Vorzeichen a_C=-sqrt2 t: Sum a^2 = ",Simplify[4 t1^2]," K= ",N[4t1^2/9]];
Print["Alle Zuordnungen: Minimale max. Abweichung (numerisch exakt per NMinimize):"];
Do[w=Table[a[[p[[k]]]]^2/6,{k,3}];
 r=NMinimize[{Max[Abs[w-{1/4,1/4,1/2}]],0<=dl<=2Pi},dl];
 Print["  Zuordnung ",p," (Generation k -> Sonde position): ",r],{p,Permutations[{1,2,3}]}];
Do[an=N[a/.dl->dd,8];
 Print["delta=",dd," a=",an," Gewichte=",an^2/6];
 Do[x=an[[p]]; sc=(x[[1]]+x[[2]])/Sqrt[2]; Print["   Perm ",p," x=",x," Winkel(s,e3)=",N[ArcTan[sc,x[[3]]]180/Pi,8]," d-Anteil=",N[((x[[1]]-x[[2]])^2/2)/(x.x),8]],{p,Permutations[{1,2,3}]}],
 {dd,{2/9,0,Pi/12}}];
Print["Winkel v,u: ",N[ArcCos[v.u] 180/Pi]," ; Winkel u in (s,e3): ",N[ArcTan[1/r2]180/Pi]];
(* M3 *)
Print["=== M3 === P_C7 im Bestand keine Matrix: nicht rechenbar."];
