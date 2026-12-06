(* k721b Gegenprobe H490, Wolfram Language, exakt, unabhaengig von k721 gebaut (eigene Cayley-Dickson-Rekursion, kein sympy).
   Lauf ueber den Wolfram-Evaluator (kein wolframscript im Container), zustandslos: die Datei wurde in vier Stuecken ausgefuehrt:
   Stueck 0 = Vorspann (Hilfsfunktionen + Tests), jedes weitere Stueck wieder mit dem Vorspann.
   Stueck A: n = 8 K1, K2 (symbolisch), K4.  Stueck B: n = 16 K1, K2 (festes x), K4.  Stueck C: n = 8 K3-Tabelle.  Stueck D: K5, K6 (n = 8).
   Ausgabe: k721b_out.txt (Print-Zeilen, aus dem Rueckgabetext des Evaluators uebernommen). *)

(* ============ Vorspann ============ *)
cj[x_List]:=If[Length[x]==1,x,Join[cj[Take[x,Length[x]/2]],-Drop[x,Length[x]/2]]];
mul[x_List,y_List]:=If[Length[x]==1,x y,Module[{h=Length[x]/2,a,b,c,d},a=Take[x,h];b=Drop[x,h];c=Take[y,h];d=Drop[y,h];Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
fz[v_List]:=FirstPosition[v,_?(#=!=0&),Missing[],{1},Heads->False][[1]];
zq[v_List]:=AllTrue[v,#===0&];
prop[w_List,ref_List]:=If[zq[Expand[w]],"Null",Module[{i=fz[ref],c},c=Simplify[w[[i]]/ref[[i]]];If[zq[Expand[w-c ref]],c,None]]];
Lm[x_List]:=Transpose[Table[mul[x,UnitVector[Length[x],q]],{q,Length[x]}]];
Rm[x_List]:=Transpose[Table[mul[UnitVector[Length[x],q],x],{q,Length[x]}]];
setup[nn_]:=(n=nn;h=n/2;Id=IdentityMatrix[n];Le=Lm[UnitVector[n,h+1]];Rr=Rm[UnitVector[n,h+1]];
  JRm=Inverse[Le].Rr;Gm=-Le.(Id/2+JRm);Cm=DiagonalMatrix[Join[ConstantArray[1,h],ConstantArray[-1,h]]];
  kap=DiagonalMatrix[Join[{1},ConstantArray[-1,n-1]]];JB=Le.Cm;dirs=Complement[Range[n],{1,h+1}];kern={1,h+1};
  ev0=UnitVector[n,1];ee=UnitVector[n,h+1];rp=ev0+I ee;rm=ev0-I ee;
  Nbf[s_]:=Map[Function[v,Module[{z=ConstantArray[0,n]},z[[dirs]]=v;z]],NullSpace[(Id+s I Rr)[[All,dirs]]]];
  Bp=Nbf[1];Bm=Nbf[-1]);
(* Tests der Hilfsfunktionen an bekannten Faellen *)
Print["Test fz: ",fz[{0,0,3,4}]," (3); prop: ",prop[{2,4,0},{1,2,0}]," (2), ",prop[{1,2,3},{1,2,0}]," (None), ",prop[{0,0,0},{1,2,0}]," (Null)"];
setup[4];Print["Test n=4: Rr.Rr == -Id: ",Rr.Rr==-Id,"; Le.Le == -Id: ",Le.Le==-Id,"; JB.JB == Id: ",JB.JB==Id];

(* Die Datei enthaelt Vorspann + Stueck A/B; Stueck C (K3-Tabelle n = 8, exakte Gauss-Rationale Proben, SeedRandom[721]) und Stueck D (K5, K6) wurden im Evaluator ausgefuehrt
   und stehen als Code in k721b_stueck_CD.wl. *)
(* ============ Stueck A/B: K1, K2, K4 fuer n = nn (nn = 8 symbolisch, nn = 16 festes x) ============ *)
runAB[nn_,symb_]:=Module[{cs,x,vs,Jx,xs,res,aa,bb,xJ,v,Jv,xv,vx,lh,rh,i,c,combos,gn,Bad,Bnon,core,Gc,lam},
 setup[nn];
 Print["\n######## n = ",n,"  e = e_",h," ########"];
 Print["Kontrollen: G == -Le/2 - Rr: ",Gm==-Le/2-Rr,"; Rr.Rr == -Id: ",Rr.Rr==-Id,"; JB.JB == Id: ",JB.JB==Id,"; JB.G.Inverse[JB] == -G: ",JB.Gm.Inverse[JB]==-Gm,"; dim N+ = ",Length[Bp],", dim N- = ",Length[Bm]];
 Print["--- K1 ---"];
 Print["Rang[J_B N+ | N-] = ",MatrixRank[Join[JB.#&/@Bp,Bm]]," (Rang J_B N+ = ",MatrixRank[JB.#&/@Bp],", dim N- = ",Length[Bm],")  => J_B(N+) = N-: ",MatrixRank[Join[JB.#&/@Bp,Bm]]==Length[Bm]==MatrixRank[JB.#&/@Bp]];
 Print["Rang[J_B N- | N+] = ",MatrixRank[Join[JB.#&/@Bm,Bp]]," => J_B(N-) = N+: ",MatrixRank[Join[JB.#&/@Bm,Bp]]==Length[Bp]==MatrixRank[JB.#&/@Bm]];
 Print["J_B(1 - i e) = ",(JB.rm)[[kern]]," ~ 1 + i e mit Faktor ",prop[JB.rm,rp],";  J_B(1 + i e) = ",(JB.rp)[[kern]]," ~ 1 - i e mit Faktor ",prop[JB.rp,rm]];
 Print["G(1 - i e) = ",prop[Gm.rm,rm]," (1 - i e); G(1 + i e) = ",prop[Gm.rp,rp]," (1 + i e); G N+ = ",prop[Gm.Bp[[1]],Bp[[1]]],"; G N- = ",prop[Gm.Bm[[1]],Bm[[1]]]];
 Print["--- K2 (J_B C-linear, x in N+) ---"];
 cs=Table[Unique["c"],{Length[Bp]}];
 x=If[symb,cs.Bp,Bp[[1]]+2 Bp[[2]]-Bp[[3]]];
 Jx=JB.x;
 vs={"v = 1 - i e (getragen)"->rm,"v = 1 + i e (ruhend)"->rp,"v = a + b e (allgemein)"->(aa ev0+bb ee)};
 Do[v=vv[[2]];Jv=JB.v;xv=Expand[Lm[x].v];vx=Expand[Lm[v].x];
  combos={{"a",Expand[Lm[Jx].Jv],Expand[JB.xv]},{"b",Expand[Lm[Jx].Jv],Expand[JB.vx]},{"c",Expand[Lm[Jv].Jx],Expand[JB.vx]},{"d",Expand[Lm[Jv].Jx],Expand[JB.xv]}};
  res=Table[Module[{lab=cb[[1]],lh=cb[[2]],rh=cb[[3]],i,c},
    If[zq[lh]&&zq[rh],"("<>lab<>") 0 = 0",If[zq[rh],"("<>lab<>") rechts 0, links != 0",
      i=fz[rh];c=Simplify[lh[[i]]/rh[[i]]];"("<>lab<>") c = "<>ToString[c,InputForm]<>", Rest 0: "<>ToString[zq[Expand[Together/@(lh-c rh)]]]]]],{cb,combos}];
  Print[If[symb,"x symbolisch (allgemein in N+)","x = b1 + 2 b2 - b3 fest"],", ",vv[[1]],": ",StringRiffle[res,"; "]],{vv,vs}];
 xJ=JB.(Bp[[1]]+2 Bp[[2]]-Bp[[3]]);
 Print["Direkt (x fest in N+): J_B x in N-: ",zq[Expand[Lm[xJ].rm]]," (x(1-ie)=0 heisst N-); in N+: ",zq[Expand[Lm[xJ].rp]]];
 Print["   J_B(ruhend unter x = 1 + i e) = Faktor ",prop[JB.rp,rm]," * (1 - i e) = ruhend unter J_B x; gegen getragenen Zustand unter J_B x (1 + i e): ",prop[JB.rp,rp]];
 Print["   J_B(getragen unter x = 1 - i e) = Faktor ",prop[JB.rm,rp]," * (1 + i e) = getragener Zustand unter J_B x; gegen ruhend unter J_B x (1 - i e): ",prop[JB.rm,rm]];
 Print["   t = x*(1 - i e), t' = (J_B x)*(1 + i e): J_B t = Faktor ",prop[JB.(Lm[Bp[[1]]+2 Bp[[2]]-Bp[[3]]].rm),Lm[xJ].rp]," * t'"];
 Print["--- K4 ---"];
 Do[Gc=s Gm;
  core=If[prop[Gc.rm,rm]=!=None&&Im[prop[Gc.rm,rm]]<0,rm,rp];
  Bad=If[Im[prop[Gc.Bp[[1]],Bp[[1]]]]<0,Bp,Bm];
  Print["s = ",s,": zugelassener Kern-Zustand ",If[core===rm,"1 - i e","1 + i e"]," (s G-Eigenwert ",prop[Gc.core,core],"); zugelassene Moden ",If[Bad===Bp,"N+","N-"]," (s G-Eigenwert ",prop[Gc.Bad[[1]],Bad[[1]]],"); I = s R(e) Eigenwert Kern-Zustand ",prop[s Rr.core,core],", Mode ",prop[s Rr.Bad[[1]],Bad[[1]]]];
  gn=Table[Unique["d"],{Length[Bad]}];
  Print["   allgemeines x der zugelassenen Moden: x*(zugelassener Zustand) = 0: ",zq[Expand[Lm[gn.Bad].core]],"; x*(nicht zugelassener Zustand) = 0: ",zq[Expand[Lm[gn.Bad].(If[core===rm,rp,rm])]]],{s,{1,-1}}]
 ];
runAB[8,True];
