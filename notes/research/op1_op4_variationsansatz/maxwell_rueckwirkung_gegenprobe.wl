ClearAll[t, e, k, b, pp, vv, vX, z, s, w, gg, rho, beta];
y = t^2-k^2;
x = ((b t+e k)/(e t+b k))^2;
lag = (e^2-b^2)/2 + pp[y] - vv[x];
var = {t,e,k,b};
grad = Table[D[lag,u],{u,var}] /. vv'[x] -> vX;
magneticRule = First[Solve[grad[[4]] == 0,vX]];
scalarRule = First[Solve[grad[[3]] == 0,vX]];
Print["Rest D=E-B^2/E: ", Factor[(grad[[2]] /. magneticRule) - (e-b^2/e)]];
Print["Rest N=2 P_Y Y/k0: ", Factor[(grad[[1]] /. scalarRule) - 2 pp'[y] y/t]];
Print["Rest der gemeinsamen Bedingung:", Factor[(grad[[4]] /. scalarRule) e (1-b^2/e^2) +
  b e (1-b^2/e^2) - 2 pp'[y] y k/t]];
Print["Magnetische Ableitung bei gehaltenem B=0 und Skalarstationaritaet: ",
  Factor[(grad[[4]] /. scalarRule) /. b -> 0]];
beta = 5494056/10000000;
s[z_] := (beta-z)/(1-beta z);
zValue = z /. FindRoot[z/(1-z^2) == 2 s[z], {z, 38/100}, WorkingPrecision -> 35];
speed = s[zValue];
electric = 1/(1-zValue^2);
magnetic = zValue electric;
clock = 1/Sqrt[1-speed^2];
gValue = (2/5) beta^2/(1-beta^2)^3 + clock^2 speed (1+speed zValue)^2/(beta(1-zValue^2));
lagNumeric = (e^2-b^2)/2 + y/2+y^2/4 - (1/20) ((1+x)/(1-x)-1)^2 + gg x;
atPoint = Thread[Join[var,{gg}] -> {clock,electric,speed clock,magnetic,gValue}];
hess = Table[D[lagNumeric,u,v],{u,var},{v,var}] /. atPoint;
block = hess[[1;;2,1;;2]];
coupled = hess[[1;;2,3;;4]];
curvature = -hess[[3;;4,3;;4]]+Transpose[coupled].Inverse[block].coupled;
Print["D=1: g/K, Magnetfeld, radiale Eigenwerte: ", N[{10 gValue, magnetic, Sort[Eigenvalues[curvature]]},13]];
