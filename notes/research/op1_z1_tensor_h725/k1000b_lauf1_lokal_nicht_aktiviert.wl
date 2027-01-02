(* H725/k1000b: unabhaengige Wolfram-Gegenprobe.
   Vorab 36bf68340519ebd8340548d3c009edc66b8b7091.
   Andere Summengrenze (192 statt 256), Bisektion statt findroot,
   eigene symbolische Tensoralgebra. Keine Parameteranpassung. *)

SetDirectory[DirectoryName[$InputFileName]];
precision = 80;
Kcross = 192;

a[k_] := N[Sqrt[k (k + 2)/3], precision];
Zsum[x_, kmax_] := Sum[2 Exp[-x a[k]], {k, 1, kmax}];
logZ[x_] := Log[Zsum[x, Kcross]];

bisect[f_, lo_, hi_, steps_] := Module[
  {l = N[lo, precision], h = N[hi, precision], m, fl, fm},
  fl = f[l];
  If[fl f[h] > 0, Return[$Failed]];
  Do[
    m = (l + h)/2;
    fm = f[m];
    If[fl fm <= 0,
      h = m,
      l = m; fl = fm
    ],
    {steps}
  ];
  (l + h)/2
];

xM = bisect[logZ, 1.2, 1.4, 240];
If[xM === $Failed, Print["FAIL: kein Vorzeichenwechsel"]; Exit[1]];

ws = Table[2 Exp[-xM a[k]], {k, 1, Kcross}];
av = Table[a[k], {k, 1, Kcross}];
Zv = Total[ws];
N1 = Total[MapThread[Times, {ws, av}]];
N2 = Total[MapThread[Times, {ws, av^2}]];
AV = N1/Zv;
M2 = N2/Zv;
VV = M2 - AV^2;
logZv = Log[Zv];

(* Dieselben rigorosen, konservativen Intervallgrenzen wie in k1000,
   unabhaengig in Wolfram Language ausgewertet. *)
n = Kcross + 1;
q = N[1.01, precision];
r = Exp[-xM/Sqrt[3]];
If[(n + 2)/(n + 1) > q || ((n + 2)/(n + 1))^2 > q || q r >= 1,
  Print["FAIL: Voraussetzungen der Restschranke"]; Exit[1]
];
zTail = 2 r^n/(1 - r);
c1 = (n + 1)/q^n;
c2 = (n + 1)^2/q^n;
polyTail = (q r)^n/(1 - q r);
n1Tail = 2/Sqrt[3] c1 polyTail;
n2Tail = 2/3 c2 polyTail;
aLow = N1/(Zv + zTail);
aHigh = (N1 + n1Tail)/Zv;
m2Low = N2/(Zv + zTail);
m2High = (N2 + n2Tail)/Zv;
vLow = m2Low - aHigh^2;
vHigh = m2High - aLow^2;
aWidth = aHigh - aLow;
vWidth = vHigh - vLow;

ln2 = Log[2];
gammaL = xM/ln2;
beta = Sqrt[(gammaL - 1)/(gammaL + 1)];
eta = ArcTanh[beta];
sigmaPrime = VV logZv/AV^2;
sigmaPP = -VV/AV;
cEdge = Sqrt[4 ln2 Sinh[2 eta]/(-sigmaPP)];
rightDerivative = 2 ln2 Sinh[2 eta];
maxwellFactor = Cosh[2 eta];
isoFactor = (2 maxwellFactor + 1)/3;
vectorFactor = Cosh[eta];
isoGap = Abs[isoFactor - gammaL];
vectorGap = Abs[vectorFactor - gammaL];

(* Symbolische Tensoralgebra, unabhaengig von sympy. *)
Clear[aSym, rho, qSym, p];
f[a_, k00_, k01_, k11_] :=
  k00 Cosh[a]^2 + 2 k01 Sinh[a] Cosh[a] + k11 Sinh[a]^2;
maxwellRes = Simplify[f[aSym, rho, 0, rho] - rho Cosh[2 aSym]];
evenRes = Simplify[
  (f[aSym, rho, qSym, p] + f[-aSym, rho, qSym, p])/2 -
  rho Cosh[2 aSym] - (p - rho) Sinh[aSym]^2
];
oddRes = Simplify[
  (f[aSym, rho, qSym, p] - f[-aSym, rho, qSym, p])/2 -
  qSym Sinh[2 aSym]
];
isoRes = Simplify[
  f[aSym, rho, 0, rho/3]/rho - (2 Cosh[2 aSym] + 1)/3
];
fluidSolutions = Solve[
  {p - rho == 0, rho - 3 p == 0, p + rho == 0},
  {rho, p}
];
fluidOnlyZero = (fluidSolutions =!= {}) &&
  AllTrue[fluidSolutions, (ReplaceAll[{rho, p}, #] === {0, 0}) &];

checks = <|
  "C1_root_residual" -> (Abs[logZv] < 10^-60),
  "C1_Z_tail" -> (zTail < 10^-40),
  "C1_A_tail" -> (aWidth < 10^-30),
  "C1_V_tail" -> (vWidth < 10^-30),
  "C1_sigma_prime_zero" -> (Abs[sigmaPrime] < 10^-60),
  "C1_gamma_transport" -> (Abs[maxwellFactor - gammaL] < 10^-60),
  "C2_symbolic_maxwell" -> (maxwellRes === 0),
  "C2_symbolic_even" -> (evenRes === 0),
  "C2_symbolic_odd" -> (oddRes === 0),
  "C2_symbolic_isotropic" -> (isoRes === 0),
  "C2_isotropic_gap" -> (isoGap > 10^-3),
  "C2_isotropic_gap_formula" -> (Abs[isoGap - Abs[1 - gammaL]/3] < 10^-60),
  "C3_right_derivative" -> (rightDerivative > 10^-3),
  "C4_vector_gap" -> (vectorGap > 10^-3),
  "H725b_obstruction" -> fluidOnlyZero
|>;

Print["H725/k1000b — Vorab 36bf68340519ebd8340548d3c009edc66b8b7091"];
Print["precision = ", precision];
Print["K_CROSS = ", Kcross];
Print["bisect_steps = 240"];
Print[""];
Print["[Symbolische Tensoralgebra]"];
Print["maxwell_residual_symbolic = ", maxwellRes];
Print["even_residual_symbolic = ", evenRes];
Print["odd_residual_symbolic = ", oddRes];
Print["isotropic_residual_symbolic = ", isoRes];
Print["fluid_solutions = ", fluidSolutions];
Print[""];
Print["[Zählpunkt und Kontrollwerte]"];
Print["x_M = ", N[xM, 35]];
Print["A_M = ", N[AV, 35]];
Print["V_M = ", N[VV, 35]];
Print["sigma_pp = ", N[sigmaPP, 35]];
Print["gamma_L = ", N[gammaL, 35]];
Print["beta_sym = ", N[beta, 35]];
Print["eta = ", N[eta, 35]];
Print["C_edge = ", N[cEdge, 35]];
Print["maxwell_factor = ", N[maxwellFactor, 35]];
Print["isotropic_factor = ", N[isoFactor, 35]];
Print["vector_factor = ", N[vectorFactor, 35]];
Print["right_derivative = ", N[rightDerivative, 35]];
Print["sigma_prime_residual = ", N[sigmaPrime, 12]];
Print["root_logZ_residual = ", N[logZv, 12]];
Print["isotropic_gap = ", N[isoGap, 35]];
Print["vector_gap = ", N[vectorGap, 35]];
Print[""];
Print["[AbschneideSchranken]"];
Print["Z_tail = ", N[zTail, 12]];
Print["N1_tail = ", N[n1Tail, 12]];
Print["N2_tail = ", N[n2Tail, 12]];
Print["A_width = ", N[aWidth, 12]];
Print["V_width = ", N[vWidth, 12]];
Print[""];
Print["[Checks]"];
KeyValueMap[Function[{key, value}, Print[key, " = ", If[value, "PASS", "FAIL"]]], checks];

values = <|
  "x_M" -> N[xM, 60], "A_M" -> N[AV, 60], "V_M" -> N[VV, 60],
  "sigma_pp" -> N[sigmaPP, 60], "gamma_L" -> N[gammaL, 60],
  "beta_sym" -> N[beta, 60], "eta" -> N[eta, 60],
  "C_edge" -> N[cEdge, 60], "maxwell_factor" -> N[maxwellFactor, 60],
  "isotropic_factor" -> N[isoFactor, 60],
  "vector_factor" -> N[vectorFactor, 60],
  "right_derivative" -> N[rightDerivative, 60]
|>;
data = <|
  "test" -> "H725", "script" -> "k1000b",
  "vorab_commit" -> "36bf68340519ebd8340548d3c009edc66b8b7091",
  "precision" -> precision, "K_CROSS" -> Kcross, "bisect_steps" -> 240,
  "values" -> values,
  "additional" -> <|
    "sigma_prime_residual" -> N[sigmaPrime, 20],
    "root_logZ_residual" -> N[logZv, 20],
    "isotropic_gap" -> N[isoGap, 60], "vector_gap" -> N[vectorGap, 60]
  |>,
  "tails" -> <|
    "Z_tail" -> N[zTail, 20], "N1_tail" -> N[n1Tail, 20],
    "N2_tail" -> N[n2Tail, 20], "A_width" -> N[aWidth, 20],
    "V_width" -> N[vWidth, 20]
  |>,
  "tensor" -> <|
    "maxwell_residual_symbolic" -> ToString[maxwellRes],
    "even_residual_symbolic" -> ToString[evenRes],
    "odd_residual_symbolic" -> ToString[oddRes],
    "isotropic_residual_symbolic" -> ToString[isoRes],
    "fluid_solutions" -> ToString[fluidSolutions],
    "fluid_only_zero" -> fluidOnlyZero
  |>,
  "checks" -> checks
|>;
Export["k1000b_daten.json", data, "JSON"];

If[AllTrue[Values[checks], TrueQ],
  Print["k1000b = PASS"],
  Print["k1000b = FAIL"]; Exit[1]
]
