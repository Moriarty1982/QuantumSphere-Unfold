(* Gegenprobe zu k825 (H556) und k826 (H557), Wolfram Language, ein Lauf ueber den Wolfram-Dienst, 11.12.2026.
   Eigene Sedenion-Implementierung (Cayley-Dickson, exakt). *)
cj[x_]:=Join[{x[[1]]},-Rest[x]];
mul[x_,y_]:=If[Length[x]==1,x*y,Module[{h=Length[x]/2,a,b,c,d},a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];
  Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
e[i_]:=UnitVector[16,i+1];
Lm[a_]:=Transpose[Table[mul[a,e[j]],{j,0,15}]]; Rm[a_]:=Transpose[Table[mul[e[j],a],{j,0,15}]];
L8=Lm[e[8]]; R8=Rm[e[8]]; G=-L8/2-R8; id=IdentityMatrix[16]; J=-L8.R8; A=(id-J)/2; CC=(id+J)/2;
z[m_]:=Union[Flatten[Simplify[m]]];
(* H556 Teil a, K_rho = 0, symbolisch in w, k, kp *)
jm=I L8; rm=L8.(k Lm[e[1]]+kp Lm[e[2]]).G; M=w jm+rm; kap2=k^2+kp^2;
a1=z[jm.jm-id]; a2=z[jm.rm+rm.jm];
M2=Simplify[M.M]; a3=z[(M2-(w^2-kap2/4) id).(M2-(w^2+3 kap2/4) id)];
pu=Simplify[(M2-(w^2+3 kap2/4) id)/(-kap2)]; (* Projektor auf U, da M2 nur zwei Eigenwerte hat *)
a4=z[pu.pu-pu]; a5=z[pu.CC]; a6=Simplify[Tr[pu]]; a7=z[(rm.rm+kap2/4 id).pu]; a8=z[pu.jm-jm.pu]; a9=z[pu.rm-rm.pu];
(* Teil b: Gewicht g auf den Richtungen *)
Gg=G+(g-1/2) L8.A; b0=z[G.A-L8.A/2];
Mg=L8.(I w id+(k Lm[e[1]]+kp Lm[e[2]]).Gg); detg=Factor[Det[Mg]];
ii={{0,1},{-1,0}}; jj={{1,0},{0,-1}}; kk=jj.ii; ue=jj+g kr ii; b1=z[ue.ue-(1-g^2 kr^2) IdentityMatrix[2]];
(* Teil c: elliptisch, K_rho = 2a *)
Mell=L8.(a id+2 a L8.G); c1=z[Mell.A]; c2={MatrixRank[Mell/.a->1],16-MatrixRank[(Mell.Mell)/.a->1]};
(* H557 *)
d[t_]:=Cos[t/2] IdentityMatrix[2]-Sin[t/2] ii; u[s_]:=jj+s ii; adj[x_]:=Det[x] Inverse[x];
h1={z[jj.d[t].jj-d[-t]],z[kk.d[t].kk-d[-t]],z[Transpose[d[t]]-d[-t]],z[ii.d[t].Inverse[ii]-d[t]],z[adj[d[t]]-d[-t]]};
h2={z[jj.u[s].jj-u[-s]],z[Transpose[u[s]]-u[-s]],z[kk.u[s].kk+u[s]],z[adj[u[s]]+u[s]],z[ii.u[s].Inverse[ii]+u[-s]]};
bp={1,0,0,1}/Sqrt[2]; bm={0,1,1,0}/Sqrt[2]; bq={1,0,0,-1}/Sqrt[2]; kp2[x_]:=KroneckerProduct[x,x];
h3=Table[{bp.kp2[x].bp,bm.kp2[x].bm,bq.kp2[x].bq},{x,{ii,jj,kk}}];
h4=Simplify[{bm.kp2[d[t]].bm,bq.kp2[d[t]].bm,bp.kp2[d[t]].bp}];
Print[{"a1..a9",a1,a2,a3,a4,a5,a6,a7,a8,a9,"b0",b0,"det M_g",detg,"b1",b1,"c1",c1,"Rang Mell, dim ker Mell^2",c2,"h1",h1,"h2",h2,"h3",h3,"h4",h4}]
