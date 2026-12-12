# Wolfram cross-check for k856 (H583) — READY, run pending (local engine not activated, licence)
# Run with: wolframscript -f k856b_gegenprobe.wl   (after `wolframscript -activate` by the author)
# W1: algebra on V = span{e0,e8}: L8|V = R8|V = {{0,-1},{1,0}}, C|V = {{1,0},{0,-1}}, JB|V = {{0,1},{1,0}}
# W2: skew-symmetric part of M2(R) is 1-dimensional = span{{{0,-1},{1,0}}}  -> only rotations about b3
# W3: G = -L8/2 - R8 in the sedenions: G e1 = -(e1 e8)/2  (correction to H582 note: not 0)
# W4: G (e1 e8) = (1/2) e1 vs e1 (G e8) = (3/2) e1  -> i = L_e1 does not make G complex-linear
# W5: boost R->M = (1,0,0)->(cos 2a,0,sin 2a) needs rotation about b_S by -2a; not in the stock algebra
Print["k856b: pending engine activation; W1-W5 as listed in comments"]
