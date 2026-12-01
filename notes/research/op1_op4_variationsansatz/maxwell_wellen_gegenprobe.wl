ClearAll[z, c, u, a1, a2, d, x, y, lag, f];
beta = 5494056/10000000;
s[z_] := (beta-z)/(1-beta z);
zValue = z /. FindRoot[z/(1-z^2) == 2 s[z], {z, 38/100}, WorkingPrecision -> 55];
speed = s[zValue];
electric = 1/(1-zValue^2);
magnetic = zValue electric;
clock = 1/Sqrt[1-speed^2];
boost = speed clock;
g = (2/5) beta^2/(1-beta^2)^3 + clock^2 speed (1+speed zValue)^2/(beta(1-zValue^2));
axes = IdentityMatrix[3];
amplitudes = {u,a1,a2,d};
zero = Thread[amplitudes -> 0];

reducedHessian[axis_, phase_, curvatureFactor_:0, susceptibilities_:{0,0,0}] :=
 Module[{n, pol, vec, eVec, bVec, kVec, k0, y, inv, projected, x, lag, full},
  n = axes[[axis]];
  pol = Delete[axes, axis];
  vec = a1 pol[[1]] + a2 pol[[2]];
  eVec = {0,0,electric} + phase vec + d n;
  bVec = {0,magnetic,0} + Cross[n,vec];
  kVec = {boost,0,0} + u n;
  k0 = clock + phase u;
  y = k0^2-kVec.kVec;
  inv = eVec.eVec-bVec.bVec;
  projected = k0 eVec+Cross[kVec,bVec];
  x = 1-inv y/(projected.projected-(kVec.eVec)^2);
  lag = inv/2+y/2+y^2/4-x^2/(5(1-x)^2)+g x +
    curvatureFactor (1+2 beta^2) (x-beta^2)^2/(5 (1-beta^2)^4) +
    susceptibilities[[1]] (y-1) (x-beta^2) +
    susceptibilities[[2]] (inv-(electric^2-magnetic^2)) (x-beta^2) +
    susceptibilities[[3]] (x-beta^2)^2/2;
  full = Table[D[lag, a, b], {a,amplitudes},{b,amplitudes}] /. zero;
  full[[1;;3,1;;3]]-Outer[Times,full[[1;;3,4]],full[[4,1;;3]]]/full[[4,4]]
];

Do[
  m0 = reducedHessian[axis,0];
  plus = reducedHessian[axis,1]; minus = reducedHessian[axis,-1];
  m1 = (plus-minus)/2; m2 = (plus+minus)/2-m0;
  poly = Expand[Det[m0+c m1+c^2 m2]];
  If[axis == 2,
    Print["y-Rotationsrest: ", Chop[m0.{boost,0,-magnetic},10^-40]];
    Print["y, Koeffizienten von c^0 bis c^2: ", N[Chop[Table[Coefficient[poly,c,j],{j,0,2}],10^-40],14]];
    Print["y, statischer Rang: ", MatrixRank[Chop[m0,10^-40],Tolerance->10^-35]];
  ];
  roots = c /. NSolve[Chop[poly,10^-40]==0,c,WorkingPrecision->35];
  Print["Achse ",axis, ", Wurzeln: ", N[Sort[Chop[roots,10^-16]],13]],
  {axis,1,3}];
