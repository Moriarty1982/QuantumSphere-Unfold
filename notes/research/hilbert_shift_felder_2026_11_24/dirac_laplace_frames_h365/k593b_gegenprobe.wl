(* H365, independent Wolfram Language check. Round sphere of unit radius.
   Left invariant spin frame: the right SU(2) acts on orbital and spin indices.
   Print is intentional: the accompanying text is the output of this script. *)
Print["WL implementation: ", $Version];

(* On V_(k/2) tensor C^2, 2 sigma.J has a 2x2 block at each interior
   total magnetic weight. The unnormalised ladder basis avoids radicals.
   r = number of steps from the highest orbital weight. *)
block = {{k-2 r, 2 (k-r+1)}, {2 r, -k+2 r-2}};
Print["A: interior characteristic polynomial residual = ",
  Expand[Det[x IdentityMatrix[2]-block] - (x-k) (x+k+2)]];
Print["A: cubic square residual = ",
  Expand[(block+IdentityMatrix[2]).(block+IdentityMatrix[2]) -
    (k+1)^2 IdentityMatrix[2]]];
Print["A: D_a^2 -(-Delta+1) on (+,-), a=0,1,3/2: ",
  Table[Factor /@ {(k+a)^2-(k+1)^2, (a-k-2)^2-(k+1)^2},
    {a,{0,1,3/2}}]];
Print["A: dimensions residual = ",
  Expand[(k+1)(k+2)+(k+1)k-2(k+1)^2]];
(* Unit S2. With monopole charge q=1/2, angular momentum j=n,
   the square is J^2+1/4-q^2. The index supplies one unpaired zero.
   This only verifies the substitution in the angular-momentum formula. *)
Print["A: S2 q=1/2, squared values, degeneracy per allowed sign = ",
  Table[{n,(n+1/2)^2-1/4,2 n+1},{n,0,3}]];

(* On S3, signed charges up to a global reversal or m reindexing.
   Uncoupled spin basis is ordered (m_L,m_R,s), coefficient pair (1,2).
   Include a control independent of the model coefficients (1,1). *)
chargeRows[deg_,right_] := Flatten[
  Table[{l,m,s,l+right (m+s)}, {l,-deg/2,deg/2},
    {m,-deg/2,deg/2},{s,{-1/2,1/2}}],2];
extrema[deg_,right_] := Module[{rows,lim,edges},
  rows=chargeRows[deg,right]; lim=Max[Abs[rows[[All,4]]]];
  edges=Select[rows,Abs[Last[#]]==lim &];
  {lim,Length[edges],And@@(Abs[#[[2]]+#[[3]]]==(deg+1)/2 & /@ edges),
    Length[Union[edges[[All,3]]]]}];
Print["B: {max abs charge, count, upper branch only, spin weights used}, k=0..5"];
Print["G(1,2): ",Table[extrema[n,2],{n,0,5}]];
Print["control (1,1): ",Table[extrema[n,1],{n,0,5}]];

(* Let u=2^(-gamma/(2 dmin)); eigenvalue e contributes u^(2e).
   Full spectrum generating series from first derivative of the geometric
   series, k>=1. Distinct absolute values counted once at weight 2.
   Their union for all three shifts is one ladder starting at its minimum. *)
(* Sum_(k>=1) k(k+1) z^(k-1) = 2/(1-z)^3. *)
fullPlus=Together[2/(1-z)^3+2/(1-z)^2+2/(1-z)];
fullMinus=2/(1-z)^3;
Print["C: series coefficients, first four full (+,-) = ",
  Table[{SeriesCoefficient[fullPlus,{z,0,n}],
    SeriesCoefficient[fullMinus,{z,0,n}]},{n,0,3}]];
rootBeta[f_,minimum_] := Module[{l=0.,h=1.,mid,g},
  Do[mid=(l+h)/2; If[(f /. u->mid)>1,h=mid,l=mid],{54}];
  g=-2 minimum Log[2,(l+h)/2];
  {g,Sqrt[(g-1)/(g+1)]}];
tableC[a_] := Module[{p=1+a,m=3-a,lo,fe,fu,fd},
  lo=Min[p,m];
  fe=2 u^(2p)/(1-u^2);
  fu=(u^(2p) fullPlus + u^(2m) fullMinus) /. z->u^2;
  fd=2 u^(2lo)/(1-u^2);
  {rootBeta[fe,p],rootBeta[fd,lo],rootBeta[fu,lo]}];
Print["C: k>=1 {extremal, weight 2/distinct |D|, full}, each {gamma,beta}"];
Do[Print["a=",a,": ",tableC[a]],{a,{0,1,3/2}}];
Print["D: eigenvalue obstruction in a common scalar degree, cubic versus scalar = ",
  Expand[(k+1)^2-k(k+2)]];
Print["D: two extrema occur on every positive level; a ground-state selector is additional."];
