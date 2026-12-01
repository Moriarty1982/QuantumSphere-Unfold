ClearAll[g, b, fm, fn, curv, ax, ay, az, cx, cy, cz, eta, theta];
metric = DiagonalMatrix[{1,-1,-1,-1}];
product[a_,d_] := a.metric.d;
u0 = {1,0,0,0};
v0 = {g,g b,0,0};
uVars = {ax,ay,az}; vVars = {cx,cy,cz};
vars = Join[uVars,vVars];
zero = Thread[vars->0];
u = Sqrt[1+uVars.uVars] u0 + {0,ax,ay,az};
v = Sqrt[1+vVars.vVars] v0 + {g b cx,g cx,cy,cz};
assume = g > 0 && 0<b<1 && g^2(1-b^2)==1 && fm>0 && fn>0 && curv>0 && Element[vars,Reals];
Print["Normreste: ", FullSimplify[{product[u,u]-1,product[v,v]-1},assume]];
xi = product[u,v];
grad = Table[D[xi,q],{q,vars}]/.zero;
Print["Gradient von xi: ", grad];
mass = curv (g b)^2 Outer[Times,{-1/fm,0,0,1/fn,0,0},{-1/fm,0,0,1/fn,0,0}];
Print["Potenzial-Hesse-Rest: ", FullSimplify[(Table[D[curv (xi-g)^2/2,q,r],{q,vars},{r,vars}]/.zero) -
  DiagonalMatrix[{fm,fm,fm,fn,fn,fn}].mass.DiagonalMatrix[{fm,fm,fm,fn,fn,fn}],assume]];
Print["Masspolynom: ", Factor[Det[eta IdentityMatrix[6]-mass]]];
Print["Probeverhaeltnis, normierter Differenzrest: ",
  FullSimplify[(g^2 b^2 Sin[theta]^2)/(Cos[theta]^2+g^2 Sin[theta]^2)-
    b^2 Sin[theta]^2/(1-b^2 Cos[theta]^2),assume && Element[theta,Reals]]];
Print["gamma und positives Massquadrat in Referenzeinheiten: ",
  N[{1/Sqrt[1-b^2],2 b^2/(1-b^2)} /. b -> 5494056/10000000,14]];

ClearAll[t1,t2,x1,x2,y1,y2,pp];
invariants = {t1^2-x1^2-y1^2,t2^2-x2^2-y2^2,t1 t2-x1 x2-y1 y2};
lag = pp@@invariants;
atPlane = {y1->0,y2->0};
deriv = ({Derivative[1,0,0][pp]@@invariants, Derivative[0,1,0][pp]@@invariants,
          Derivative[0,0,1][pp]@@invariants}/.atPlane);
stiffness = {{2 deriv[[1]],deriv[[3]]},{deriv[[3]],2 deriv[[2]]}};
Print["Zweiuhrmodell, Gradientrest: ", Simplify[(Table[D[lag,q],{q,{x1,x2}}]/.atPlane)+stiffness.{x1,x2}]];
Print["Zweiuhrmodell, transversaler Hesse-Rest: ", Simplify[(Table[D[lag,q,r],{q,{y1,y2}},{r,{y1,y2}}]/.atPlane)+stiffness]];
Print["Zweiuhrmodell, Zeit-Quer-Mischung: ", Simplify[Table[D[lag,q,r],{q,{t1,t2}},{r,{y1,y2}}]/.atPlane]];
