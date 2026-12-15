(* H601 (k874b): Wolfram-Gegenprobe, exakt, ausgefuehrt ueber den Wolfram-MCP-Kernel (15.12.2026) in zwei Bloecken.
   Erster Entwurf mit symbolischem D[...] ueber 32 Variablen und exaktem 64x64-CharacteristicPolynomial lief in die 60-s-Grenze;
   ersetzt durch die geschlossene Hesse-Form der Quartik und Kern-Raenge (exakt) plus Eigenwerte mit 40 Stellen. *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e = IdentityMatrix[n]; Z = 0 e;
LB = Table[Transpose[Table[mul[e[[i]], e[[k]]], {k, n}]], {i, n}];
L8 = LB[[9]]; C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16;
M1 = IdentityMatrix[32]; MJ = ArrayFlatten[{{JB, Z}, {Z, -JB}}];
(* Block 1: exaktes Kondensat J_B conj F0 = F0, Stationaritaet, Zerlegung der Hesse-Form *)
a0v = (e[[2]] + JB . e[[2]])/2 + (e[[4]] + JB . e[[4]])/2; y = Join[a0v, ConstantArray[0, 16]]; r2 = y . y;
al = 1; g = 3/10; mu2 = -2 (al - 2 g) r2;
q1 = y.y; qJ = y.MJ.y; yv = MJ.y;
grad = 2 mu2 y + 4 (al - g) q1 y - 4 g qJ yv;
W2 = (1/2) (2 mu2 M1 + (al - g) (8 Outer[Times, y, y] + 4 q1 M1) - g (8 Outer[Times, yv, yv] + 4 qJ MJ));
m = mu2 + 2 (al - g) r2;
Print[{JB . a0v == a0v, grad == 0 y, r2, mu2, W2 == m (M1 - MJ) + 4 (al - 2 g) Outer[Times, y, y], m == 2 g r2, 2 (al - 2 g) r2 == -mu2}];
(* Block 2: Dynamik theta = 0, k = (1,2,2,0,0,0,0,4)/5, Paarabbildung wie k874 *)
units = Append[Table[LB[[i + 1]], {i, 7}], L8];
Om1 = ArrayFlatten[{{Z, e}, {-e, Z}}]; Om = ArrayFlatten[{{Om1, 0 Om1}, {0 Om1, Om1}}];
kq = {1, 2, 2, 0, 0, 0, 0, 4}/5; K = Sum[kq[[j]] units[[j]], {j, 8}];
S0 = ArrayFlatten[{{ArrayFlatten[{{Z, -K}, {K, Z}}], 0 Om1}, {0 Om1, ArrayFlatten[{{Z, K}, {-K, Z}}]}}];
Jc = ArrayFlatten[{{Z, -e}, {e, Z}}];
pairM[W_] := Module[{Wl = (W - Jc . W . Jc)/2, Wa = (W + Jc . W . Jc)/2, Br, Bi, X = ConstantArray[0, {64, 64}]},
   Br = Wa[[1 ;; 16, 1 ;; 16]]; Bi = -Wa[[1 ;; 16, 17 ;; 32]];
   X[[1 ;; 32, 1 ;; 32]] = Wl; X[[33 ;; 64, 33 ;; 64]] = Wl;
   X[[1 ;; 16, 33 ;; 48]] = Br; X[[33 ;; 48, 1 ;; 16]] = Br; X[[17 ;; 32, 49 ;; 64]] = -Br; X[[49 ;; 64, 17 ;; 32]] = -Br;
   X[[1 ;; 16, 49 ;; 64]] = -Bi; X[[49 ;; 64, 1 ;; 16]] = -Bi; X[[17 ;; 32, 33 ;; 48]] = -Bi; X[[33 ;; 48, 17 ;; 32]] = -Bi; X];
Id64 = IdentityMatrix[64];
Ap = Om . (S0 + pairM[m (M1 - MJ)]); Af = Om . (S0 + pairM[W2]);
Print[{Length[NullSpace[Ap - I Id64]], Length[NullSpace[(Ap - I Id64) . (Ap - I Id64)]], N[Max[Re[Eigenvalues[N[Ap, 40]]]], 5],
 N[Max[Re[Eigenvalues[N[Af, 40]]]], 12], Length[NullSpace[Af - I Id64]], Length[NullSpace[(Af - I Id64) . (Af - I Id64)]]}];
