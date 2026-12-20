"""Erkundung H512: Sondenbesetzung, keine Identifikation mit Spin oder Energie."""
from pathlib import Path
import ast
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

source = Path("notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/k743b_gegenprobe.wl")
lines = source.read_text(encoding="utf-8").splitlines()
def values(name):
    line = next(line for line in lines if line.startswith(name+"="))
    return ast.literal_eval(line.split("=")[1].split(";")[0].replace("{","[").replace("}","]"))

T = sp.Matrix(values("Tm"))
D = sp.diag(*values("tau"))
assert T.T == -T and T*T == -15*sp.eye(16)
# Smallest common invariant space containing both core coordinates
basis = sp.eye(16)[:,[0,8]]
while True:
    cols = basis.row_join(T*basis).row_join(D*basis).columnspace()
    if len(cols) == basis.cols:
        break
    basis = sp.Matrix.hstack(*cols)
print("core reachable dimension",basis.cols,"dark",16-basis.cols)
for sign in [1,-1]:
    indices = [i for i in range(16) if D[i,i]==sign]
    print("dark within tau",sign,len(indices)-basis[indices,:].rank())
M = 1j*np.array(T,float)/np.sqrt(15)
C = np.array(D,float)/4
chi, phi = 0.7264204509355425,2.4123243989146883
u = np.eye(16, dtype=complex)[:,[2,0]]
u[2,0],u[1,0] = np.cos(chi),np.exp(1j*phi)*np.sin(chi)
def rhs(t,v):
    return (-1j*(M+C/t**3)@v.reshape(16,2)).ravel()
def stop(t,v):
    U=v.reshape(16,2)
    return np.trace(U.conj().T@C@U).real
stop.terminal=True
for method in ("DOP853","RK45"):
    sol=solve_ivp(rhs,(.5,8),u.ravel(),method=method,events=stop,dense_output=True,rtol=1e-11,atol=1e-13)
    end=sol.t_events[0][0]
    assert abs(end-2.05362)<1e-5
    times=np.linspace(.5,end,4001)
    U=sol.sol(times).T.reshape(-1,16,2)
    core=np.sum(abs(U[:,[0,8],0])**2,axis=1)
    rest=np.sum(abs(U[:,[i for i in range(16) if i not in (0,1,2,8)],0])**2,axis=1)
    print(method,"end",end,"first column peak core",core.max(),"at",times[core.argmax()],"end core",core[-1],"end remaining 12",rest[-1])
    print("Gram residual",abs(U.conj().transpose(0,2,1)@U-np.eye(2)).max())
P = basis*(basis.T*basis).inv()*basis.T
assert P*T==T*P and P*D==D*P
print("active fractions for start coordinates",P[1,1],P[2,2],P[1,2])
for sign in [1,-1]:
    indices = [i for i in range(16) if D[i,i]==sign]
    contrast = sp.eye(16)[:,indices[0]]-sp.eye(16)[:,indices[1]]
    assert P*contrast==sp.zeros(16,1)
    print("dark difference",indices[:2])
print("direct transfer to e3 from e2,e1 (units 1/sqrt15)",T[3,2],T[3,1])
