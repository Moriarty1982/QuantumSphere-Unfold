coeff[k_,m_,a_]:=Switch[a,1,(Boole[m==k-2] Sqrt[k])/2,2,I (Boole[m==k-2] Sqrt[k])/2,3,(Boole[m==k] k)/2];
w[k_]:=4 Sum[Abs[coeff[k,m,a]]^2,{m,{-1,1}},{a,1,3}];
Print[Table[{k,w[k]},{k,{1,3,5,7,9}}]];
a1={1,0,0}; a2={0,1,0}; a3={0,0,1};
Print[FullSimplify[Norm[a1+I a2]^2]];
Print[FullSimplify[2 x(2 j-x+1)/.x->1]];
