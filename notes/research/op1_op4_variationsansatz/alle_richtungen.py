from fractions import Fraction
from math import comb, isqrt

import numpy as np


SCALE = 10**26
CENTER_SCALE = 10**12
ERROR_SCALE = CENTER_SCALE // 10**8
CONE_MARGIN = CENTER_SCALE // 1000
DIMENSION = 10
MAX_DEPTH = 10


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    @classmethod
    def value(cls, number):
        scaled = Fraction(number) * SCALE
        return cls(scaled.numerator // scaled.denominator, -(-scaled.numerator // scaled.denominator))

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        values = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(values)//SCALE, -(-max(values)//SCALE))

    def reciprocal(self):
        assert self.lo > 0
        return Interval(SCALE**2//self.hi, -(-SCALE**2//self.lo))

    def __truediv__(self, other):
        return self * other.reciprocal()

    def sqrt(self):
        assert self.lo > 0
        return Interval(isqrt(self.lo*SCALE), isqrt(self.hi*SCALE)+1)


zero, one, two = (Interval.value(i) for i in range(3))


class Jet:
    """Value and first two derivatives at an enclosed background."""

    def __init__(self, value, gradient=None, hessian=None):
        self.value = value
        self.gradient = gradient if gradient is not None else [zero]*DIMENSION
        self.hessian = hessian if hessian is not None else [[zero]*DIMENSION for _ in range(DIMENSION)]

    @classmethod
    def variable(cls, value, index):
        return cls(value, [one if j == index else zero for j in range(DIMENSION)])

    def __add__(self, other):
        return Jet(self.value+other.value, [a+b for a,b in zip(self.gradient,other.gradient)],
                   [[a+b for a,b in zip(left,right)] for left,right in zip(self.hessian,other.hessian)])

    def __neg__(self):
        return self.scaled(-one)

    def __sub__(self, other):
        return self + (-other)

    def scaled(self, coefficient):
        return Jet(self.value*coefficient, [entry*coefficient for entry in self.gradient],
                   [[entry*coefficient for entry in row] for row in self.hessian])

    def __mul__(self, other):
        value = self.value*other.value
        gradient = [a*other.value+self.value*b for a,b in zip(self.gradient,other.gradient)]
        hessian = [[self.hessian[i][j]*other.value+self.value*other.hessian[i][j]
                    +self.gradient[i]*other.gradient[j]+other.gradient[i]*self.gradient[j]
                    for j in range(DIMENSION)] for i in range(DIMENSION)]
        return Jet(value, gradient, hessian)

    def reciprocal(self):
        inverse = self.value.reciprocal()
        first = -(inverse*inverse)
        second = two*inverse*inverse*inverse
        gradient = [first*entry for entry in self.gradient]
        hessian = [[first*self.hessian[i][j]+second*self.gradient[i]*self.gradient[j]
                    for j in range(DIMENSION)] for i in range(DIMENSION)]
        return Jet(inverse, gradient, hessian)

    def __truediv__(self, other):
        return self * other.reciprocal()


def dot(left, right):
    return sum((a*b for a,b in zip(left,right)), Jet(zero))


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def background_hessian():
    beta = Fraction(5494056, 10**7)
    lo, hi = Fraction(0), beta
    for _ in range(78):
        mid = (lo+hi)/2
        residual = mid*(1-beta*mid)-2*(beta-mid)*(1-mid**2)
        if residual <= 0:
            lo = mid
        else:
            hi = mid
    z = Interval(Interval.value(lo).lo, Interval.value(hi).hi)
    w, target = Interval.value(beta), Interval.value(beta**2)
    speed = (w-z)/(one-w*z)
    assert 0 < speed.lo <= speed.hi < Interval.value(Fraction(11,50)).lo
    clock = one/(one-speed*speed).sqrt()
    electric = one/(one-z*z)
    magnetic = z*electric
    kx = clock*speed
    stiffness = Interval.value(Fraction(1,10))
    denominator = one-target
    product = one+speed*z
    coupling = (Interval.value(4)*stiffness*target/(denominator*denominator*denominator)
                +clock*clock*speed*product*product/(w*(one-z*z)))
    invariant_at_background = electric*electric-magnetic*magnetic

    k0,k1,k2,k3,e1,e2,e3,b1,b2,b3 = [Jet.variable(value,i) for i,value in enumerate(
        [clock,kx,zero,zero,zero,zero,electric,zero,magnetic,zero])]
    k, e, b = [k1,k2,k3], [e1,e2,e3], [b1,b2,b3]
    y = k0*k0-dot(k,k)
    invariant = dot(e,e)-dot(b,b)
    projected = [k0*a+c for a,c in zip(e,cross(k,b))]
    longitudinal = dot(k,e)
    q = dot(projected,projected)-longitudinal*longitudinal
    x = Jet(one)-invariant*y/q
    ratio = x/(Jet(one)-x)
    dx = x-Jet(target)
    lagrangian = (invariant.scaled(Interval.value(Fraction(1,2)))
        +y.scaled(Interval.value(Fraction(1,2)))+(y*y).scaled(Interval.value(Fraction(1,4)))
        -(ratio*ratio).scaled(two*stiffness)+x.scaled(coupling)
        +((y-Jet(one))*dx).scaled(Interval.value(Fraction(9,200)))
        +((invariant-Jet(invariant_at_background))*dx).scaled(Interval.value(Fraction(1,4)))
        +(dx*dx).scaled(Interval.value(Fraction(157,100))))
    hessian = np.empty((DIMENSION,DIMENSION), dtype=object)
    for i in range(DIMENSION):
        for j in range(i,DIMENSION):
            entry = lagrangian.hessian[i][j]
            center = round(Fraction((entry.lo+entry.hi)*CENTER_SCALE, 2*SCALE))
            assert max(abs(entry.lo*CENTER_SCALE-center*SCALE),
                       abs(entry.hi*CENTER_SCALE-center*SCALE)) < 2*SCALE
            hessian[i,j] = hessian[j,i] = center
    return hessian


def positive_definite(matrix):
    """Signs of leading principal minors by fraction-free Bareiss elimination."""
    entries = [list(row) for row in matrix]
    previous_pivot = 1
    for i in range(len(entries)):
        pivot = entries[i][i]
        if pivot <= 0:
            return False
        for j in range(i+1, len(entries)):
            for k in range(i+1, len(entries)):
                value = entries[j][k]*pivot-entries[j][i]*entries[i][k]
                quotient, remainder = divmod(value,previous_pivot)
                assert remainder == 0
                entries[j][k] = quotient
        previous_pivot = pivot
    return True


def cone_bernstein(hessian, z_sign):
    # Variables are s,t∈[0,1], with u=2s−1, v=2t−1. Leave ω unnormalised.
    wave = np.zeros((3,3,4),dtype=object)
    wave[0,0] = [3,-2,-2,-z_sign]
    wave[1,0] = [-4,4,0,4*z_sign]
    wave[0,1] = [-4,0,4,4*z_sign]
    wave[2,0] = [4,0,0,-4*z_sign]
    wave[0,2] = [4,0,0,-4*z_sign]
    maps = np.zeros((3,3,10,4),dtype=object)
    for i in range(3):
        for j in range(3):
            frequency, a, b, c = wave[i,j]
            maps[i,j,0:4,0] = wave[i,j]
            maps[i,j,4:7,1:4] = frequency*np.eye(3,dtype=object)
            maps[i,j,7:10,1:4] = [[0,-c,b],[c,0,-a],[-b,a,0]]
    polynomial = np.zeros((5,5,4,4),dtype=object)
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for l in range(3):
                    polynomial[i+k,j+l] += maps[i,j].T @ hessian @ maps[k,l]
    polynomial[0,0] -= (ERROR_SCALE+CONE_MARGIN)*np.eye(4,dtype=object)
    conversion = [[12*comb(i,j)//comb(4,j) if j<=i else 0 for j in range(5)] for i in range(5)]
    return np.array([[sum((conversion[i][k]*conversion[j][l]*polynomial[k,l]
                           for k in range(i+1) for l in range(j+1)), np.zeros((4,4),dtype=object))
                      for j in range(5)] for i in range(5)],dtype=object)


def split(coefficients, axis):
    triangle = np.swapaxes(coefficients,0,axis)
    left, right = [16*triangle[0]], [16*triangle[-1]]
    for level in range(1,5):
        triangle = triangle[:-1]+triangle[1:]
        left.append(2**(4-level)*triangle[0])
        right.append(2**(4-level)*triangle[-1])
    return np.swapaxes(np.array(left),0,axis), np.swapaxes(np.array(right[::-1]),0,axis)


def certify(coefficients, depth=0):
    if all(positive_definite(coefficients[i,j]) for i in range(5) for j in range(5)):
        return 1, depth
    assert depth < MAX_DEPTH, 'Bernstein subdivision cap reached'
    leaves = [certify(child,depth+1) for half in split(coefficients,0) for child in split(half,1)]
    return sum(count for count,_ in leaves), max(level for _,level in leaves)


if __name__ == '__main__':
    hessian = background_hessian()
    # The static rotation null vector removes B_x; its nonzero B_x component spans the omitted direction.
    statics = [1,2,3,8,9]
    times = [0,4,5,6]
    assert positive_definite(-hessian[np.ix_(statics,statics)]-ERROR_SCALE*np.eye(5,dtype=object))
    assert positive_definite(hessian[np.ix_(times,times)]-ERROR_SCALE*np.eye(4,dtype=object))
    print('Hessian enclosed: all 100 representative entries have error < 2e-12')
    print('Static restriction (5x5, minus sign) and time/electric block (4x4): positive with 1e-8 allowance')
    for hemisphere in (1,-1):
        leaves, depth = certify(cone_bernstein(hessian,hemisphere))
        print(f'Stereographic chart {hemisphere:+d}: {leaves} certified patches, maximum depth {depth}')
    print('Both chart squares: positive coefficient matrices after subtracting (0.001 + 1e-8) I')
    # For |b|<11/50, the squared light-cone correction is bounded by (1+b)^2/(1-b)^2 < 5/2.
    assert (Fraction(61,39))**2 < Fraction(5,2)
    assert Fraction(5,2)*Fraction(1,200)**2 < Fraction(1,9000)
    print('Uniform raised-derivative range: 0 < ell*|q| <= 1/200 preserves both light-cone signs')
