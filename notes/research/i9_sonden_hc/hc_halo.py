"""Erkundung: H512, HC und Halo. Dimensionen über C, Matrizen rational.
Halo am Kern und schalensymmetrische Kopplung sind Modellvarianten.
"""
import ast
from pathlib import Path
import sympy as s

root = Path("notes/research/erkundung_flache_frames_sonden_2026_12_06")
lines = (root/"kern_dritte_mode_h512/k743b_gegenprobe.wl").read_text(encoding="utf-8").splitlines()
def values(name):
    line = next(line for line in lines if line.startswith(name+"="))
    return ast.literal_eval(line.split("=")[1].split(";")[0].replace("{","[").replace("}","]"))

T = s.Matrix(values("Tm"))
D = s.diag(*values("tau"))
I = s.eye(16)
K = I[:,[0,8]]
# J_B=L(e8) C16: conjugation on the octonion in each exchanged half.
# Pairing in probe order: opposite orbit points (i,i+8), core pair (0,8).
B = s.zeros(16)
for i in range(16):
    B[i^8,i] = 1 if i in (0,8) else -1
assert B*B == I and B.T == B and T.T == -T and T*T == -15*I
assert D*B == -B*D
P = (I+B)/2

def closure(start, generators):
    basis = s.Matrix.hstack(*start.columnspace())
    while True:
        candidates = s.Matrix.hstack(basis,*(g*basis for g in generators))
        cols = candidates.columnspace()
        if len(cols)==basis.cols:
            return basis
        basis = s.Matrix.hstack(*cols)

active = closure(K,[T,D])
dark = s.Matrix.hstack(*active.T.nullspace())
print("dark dimension",dark.cols)
for name, op in [('HC+',P),('HC-',I-P)]:
    print(name,"image", (op*dark).rank(),"fixed",dark.cols-((I-op)*dark).rank())
    print("permanently in port under T,D",16-closure(K.row_join(I-op),[T,D]).cols)
for name, ports in [('core',K),('shell sum',K.row_join(D**2*s.ones(16,1))),
                    ('shell point 1',K.row_join(I[:,1])),('shell point 2',K.row_join(I[:,2]))]:
    reach = closure(ports,[T,D,B])
    print(name,"dark after HC",16-reach.cols)
    if name=='core':
        assert reach.cols == 4
        Q = dark*(dark.T*dark).inv()*dark.T
        assert all(Q*g==g*Q for g in (T,D,B))
        assert D*D*dark==dark
        print("projector commutators vanish, D squared is identity on dark space")
print("core to HC-even dark leakage via D", (K.T*D*P*dark).rank())
print("HC-even to HC-odd via D", ((I-P)*D*P*dark).rank())
# Cross-check L8 signs from H512 edge T[i xor 8,i], paired signs opposite.
print("L8 edge signs", [T[i^8,i] for i in range(16)])
from collections import Counter
from itertools import combinations
shell = [i for i in range(16) if i not in (0,8)]
blocks = {i:closure(Q*I[:,i],[T,D,B]) for i in shell}
for n in (1,2,3):
    counts = Counter(12-s.Matrix.hstack(*(blocks[i] for i in selection)).rank()
                     for selection in combinations(shell,n))
    print("extra independent local halo contacts",n,"dark dimensions:counts",dict(counts))
print("anticommutator ranks on dark space")
for x,y in [(T,D),(T,B),(D,B)]:
    print(((x*y+y*x)*dark).rank())
# Real invariant spaces: D and B exchange equal-dimensional sectors;
# compression of T to the positive sector is skew and injective.
plus = (D**2+D)/2
A = plus*T*plus
print("T++ rank on dark", (A*Q).rank(), "skew",A.T==-A)
assert (A*Q).rank()==6 and A.T==-A
ports = Counter()
for i,j in combinations(shell,2):
    space = active.row_join(blocks[i]).row_join(blocks[j])
    U = s.Matrix.hstack(*space.T.nullspace())
    ports[(U.cols,(P*U).rank(),((I-P)*D*P*U).rank())]+=1
print("two contacts: (dark,HC+,transfer to HC- via D)",dict(ports))
print("opposite pairs same block",all(blocks[i].row_join(blocks[i^8]).rank()==4 for i in shell))
