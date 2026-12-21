"""Numerical integration of local current overlap and independent Qiskit pointers.
The conversion of a current overlap into a conditional rotation is an assumption.
"""
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace
from scipy.integrate import quad
from scipy.optimize import brentq


def pulse(a, cosine=0., speed=.6, sign=1):
    """Uniform translating balls in one M slice, both time components integrate to 1."""
    relative = np.sqrt(1+speed**2-2*sign*speed*cosine)
    factor = 1-sign*speed*cosine
    tau = 2*a/relative
    def density(t):
        half = relative*abs(t)/2
        if half >= a:
            return 0.
        # Cylindrical shells at radius r. Common axial length of the two balls.
        radius = np.sqrt(a*a-half*half)
        volume = quad(lambda r: 4*np.pi*r*(np.sqrt(a*a-r*r)-half),
                      0.,radius,epsabs=1e-12,epsrel=2e-11)[0]
        return factor*volume/(4*np.pi*a**3/3)**2
    def integral(u):
        return quad(lambda x: tau*density(tau*x),-1.,np.clip(u,-1,1),
                    points=[0.],epsabs=2e-10,epsrel=2e-10)[0]
    return tau, integral


def curved(a,speed,sign):
    """Illustrative equal-speed cubic paths in M, central pulse moving along -y."""
    def dt(x):
        return np.hypot(1.,3*x*x)/speed
    def time(x):
        return quad(dt,0.,x)[0]
    def distance(x):
        return np.hypot(x,time(x)+sign*x**3)
    exit_x=brentq(lambda x:distance(x)-2*a,0.,1.)
    def density_dx(x):
        d=distance(x)
        if d>=2*a:
            return 0.
        overlap=np.pi*(4*a+d)*(2*a-d)**2/12
        # dt/dx * (1 - k_beam dot v_probe)
        return (dt(x)+sign*3*x*x)*overlap/(4*np.pi*a**3/3)**2
    incoming=quad(density_dx,-exit_x,0.)[0]
    outgoing=quad(density_dx,0.,exit_x)[0]
    assert abs(incoming-outgoing)<1e-10
    return time(exit_x),incoming+outgoing


def read(angles, common=False):
    """Two probes, opposite signed exponents conditional on the same control."""
    qc=QuantumCircuit(3)
    qc.h(0)
    for j,angle in enumerate(angles,1):
        qc.ry(2*angle,j)
        qc.cry(-4*angle,0,j)
    if common:
        qc.cx(1,2)
        qc.ry(.83,1)
        qc.rz(-.27,2)
    rho=partial_trace(Statevector.from_instruction(qc),[1,2])
    return 2*abs(rho.data[0,1])


if __name__=="__main__":
    tau,profile=pulse(1.)
    full=profile(1.)
    print("M example a=1, probe speed .6, transverse light, exit time", tau)
    print("integral of current product",full)
    assert abs(full-9/(8*np.pi*np.sqrt(1+.6**2)))<1e-9
    print("u=t/exit_time, fraction, alpha in degrees, r, r after common flight")
    for u in (-1.,-.5,0.,.5,1.,2.):
        fraction=profile(u)/full
        alpha=np.pi/4*fraction
        r=read([alpha]*2)
        after=read([alpha]*2,common=True)
        assert abs(r-np.cos(2*alpha)**2)<1e-12 and abs(after-r)<1e-12
        print(u,*[round(float(z),10) for z in (fraction,np.degrees(alpha),r,after)])
    assert abs(profile(0.)/full-.5)<1e-9
    assert abs(profile(.5)/full-89/96)<1e-9
    print("wall-to-pointer strength chosen to give 45 deg per probe over the full reference pulse")
    for label,frac,target in (("incoming only",profile(0.)/full,.5),
                              ("incoming renormalized",2*profile(0.)/full,0.),
                              ("full exit moved to zero",profile(1.)/full,0.)):
        r=read([frac*np.pi/4]*2,common=True)
        print(label,"r",round(float(r),10))
        assert abs(r-target)<1e-9
    print("fixed conversion and fixed integrated densities, a, r at exit")
    for a in (np.sqrt(2.),1.,1/np.sqrt(2.),.5):
        tau_a,area=pulse(a)
        angle=np.pi/4*area(1.)/full
        assert abs(angle-np.pi/(4*a*a))<1e-9
        print(round(a,6),round(float(read([angle]*2)),10))
    print("inclined crossing, cosine=.5, separate full integrals")
    areas=[pulse(1.,.5,sign=j)[1](1.) for j in (1,-1)]
    print(areas)
    assert not np.isclose(*areas)
    print("cubic paths, a=.35, v=.6, descending beam, exit time and area by arm")
    values=[curved(.35,.6,sgn) for sgn in (1,-1)]
    print(values)
    assert 0<values[0][0]<values[1][0]
    assert not np.isclose(values[0][1],values[1][1])
    ref=pulse(.35)[1](1.)
    angles=[np.pi/4*area/ref for _,area in values]
    print("same coupling as 45 deg straight crossing at same radius")
    print("full angles in degrees",np.degrees(angles))
    print("r at midpoint and exit",read(np.array(angles)/2),read(angles))
    print("PASS")
