from math import exp, sqrt

import mpmath as mp
import numpy as np
from scipy.optimize import brentq, root

from gemischte_suszeptibilitaeten import directions
from maxwell_rueckwirkung import beta, lagrangian_gradient, stationary_state, stiffness
from maxwell_wellen import hessian_at, modes, principal_matrices


REFERENCE, COUPLING = stationary_state(1.0)
CHARGE, _, _, _ = lagrangian_gradient(REFERENCE, COUPLING)
CLOCK, ELECTRIC, KX, MAGNETIC = REFERENCE
TARGET = beta**2
CENTERS = (1.0, ELECTRIC**2 - MAGNETIC**2, TARGET)
COEFFICIENTS = (0.045, 0.25, 3.14)
INITIAL = np.array([KX/CLOCK, MAGNETIC/ELECTRIC, 0.0])


def stationarity(parameters, displacement, charge):
    b, z, log_y = parameters
    y = exp(log_y)
    w = (b+z)/(1+b*z)
    x = w**2
    dx = x - TARGET
    s_coefficient = 0.5 + COEFFICIENTS[1]*dx
    y_coefficient = (1+y)/2 + COEFFICIENTS[0]*dx
    electric = displacement/(2*s_coefficient*(1-z**2))
    invariant = electric**2*(1-z**2)
    t_coefficient = (COUPLING - 4*stiffness*x/(1-x)**3 + COEFFICIENTS[0]*(y-1)
                     + COEFFICIENTS[1]*(invariant-CENTERS[1]) + COEFFICIENTS[2]*dx)
    dx_dz = 2*w*(1-b**2)/(1+b*z)**2
    return np.array([2*y_coefficient*sqrt(y*(1-b**2))-charge,
                     displacement*electric*z-2*y_coefficient*y*b,
                     t_coefficient*dx_dz-2*s_coefficient*electric**2*z])


def solution(displacement, charge, initial):
    solved = root(stationarity, initial, args=(displacement, charge), tol=1e-11)
    assert np.linalg.norm(solved.fun, ord=np.inf) < 1e-11
    b, z, log_y = solved.x
    y = exp(log_y)
    w = (b+z)/(1+b*z)
    electric = displacement/((1+2*COEFFICIENTS[1]*(w**2-TARGET))*(1-z**2))
    clock = sqrt(y/(1-b**2))
    return solved.x, (clock, electric, b*clock, z*electric), w


def gradient_x(state):
    clock, electric, kx, magnetic = state
    b, z = kx/clock, magnetic/electric
    w = (b+z)/(1+b*z)
    dx_db = 2*w*(1-z**2)/(1+b*z)**2
    dx_dz = 2*w*(1-b**2)/(1+b*z)**2
    return np.array([-b*dx_db/clock, -z*dx_dz/electric, dx_db/clock, dx_dz/electric])


def diagnostics(hess):
    time_block = hess[np.ix_([0,4,5,6],[0,4,5,6])]
    time_min = np.linalg.eigvalsh(time_block).min()
    if time_min <= 0:
        return time_min, None, None, None
    cone_min = float('inf')
    speed_max = unstable_max = 0.0
    for normal, transverse in directions(256):
        m0,m1,m2 = principal_matrices(hess, normal, transverse)
        cone_min = min(cone_min, np.linalg.eigvalsh(m0+m1+m2).min(), np.linalg.eigvalsh(m0-m1+m2).min())
        _, speeds = modes(m0,m1,m2)
        speed_max = max(speed_max,max(abs(value.real) for value in speeds))
        unstable_max = max(unstable_max,max(abs(value.imag) for value in speeds))
    return time_min, cone_min, speed_max, unstable_max


def directional_witness(displacement):
    _, state, _ = solution(displacement, CHARGE, INITIAL)
    hess = hessian_at(state, COUPLING, COEFFICIENTS, CENTERS)
    normal = np.array([-1, 0, -2])/sqrt(5)
    first = np.array([0,1,0])
    matrices = principal_matrices(hess, normal, [first, np.cross(normal,first)])
    _, velocities = modes(*matrices)
    return np.linalg.eigvalsh(sum(matrices)).min(), max(velocity.real for velocity in velocities)


if __name__ == '__main__':
    mp.mp.dps = 35
    hess = hessian_at(REFERENCE, COUPLING, COEFFICIENTS, CENTERS)
    reduced = hess[np.ix_([0,6,1,8],[0,6,1,8])]
    response = gradient_x(REFERENCE) @ np.linalg.solve(reduced,np.eye(4)[:,:2])/(2*beta)
    step = 1e-5
    plus_n = solution(1, CHARGE+step, INITIAL)[2]
    minus_n = solution(1, CHARGE-step, INITIAL)[2]
    plus_d = solution(1+step, CHARGE, INITIAL)[2]
    minus_d = solution(1-step, CHARGE, INITIAL)[2]
    finite = np.array([plus_n-minus_n,plus_d-minus_d])/(2*step)
    assert np.max(np.abs(finite-response)) < 1e-8
    print(f'N* = {CHARGE:.12f}, g/K = {COUPLING/stiffness:.12f}')
    print(f'dw/dN bei D fest = {response[0]:+.12f}, dw/dD bei N fest = {response[1]:+.12f}')
    print(f'Finite Differenzen: {finite[0]:+.12f}, {finite[1]:+.12f}')

    for path in ((1.0,1.005,1.02,1.1),(0.995,0.98,0.9,0.75,0.5,0.25,0.1,0.03,0.001,0.0)):
        guess = INITIAL
        for displacement in path:
            guess, state, w = solution(displacement, CHARGE, guess)
            b,z,log_y = guess
            print(f'D = {displacement:.3f}: w = {w:.9f}, b = {b:.9f}, z = {z:.9f}, Y = {exp(log_y):.9f}')
            if 0.03 <= displacement <= 1.1:
                hess = hessian_at(state, COUPLING, COEFFICIENTS, CENTERS)
                time_min, min_cone, max_speed, max_imaginary = diagnostics(hess)
                if time_min <= 0:
                    print(f'  Zeit-/E-Block nicht positiv: min = {time_min:+.7f}')
                else:
                    print(f'  Stichprobe: time min = {time_min:.7f}, min M(±1) = {min_cone:+.7f}, max |Re c| = {max_speed:.7f}, max |Im c| = {max_imaginary:.3e}')

    crossing = brentq(lambda value: directional_witness(value)[0], 0.98, 1, xtol=1e-12)
    cone, velocity = directional_witness(0.98)
    assert cone < 0 and velocity > 1
    print(f'Zeuge q=(-1,0,-2): D am Lichtkegel = {crossing:.12f}, bei D=0.98: min M(1)={cone:+.12f}, c={velocity:.12f}')
    for start in (0.35, 0.67):
        parameters, _, w = solution(0.0, CHARGE, [0.0,start,0.0])
        x = w**2
        t_x = COEFFICIENTS[2]-4*stiffness*(1+2*x)/(1-x)**4
        print(f'Formale Grenzwurzel: w = {w:.12f}, x = {x:.12f}, Y = {exp(parameters[2]):.12f}, L_xx = {t_x:+.12f}')
        c0 = 0.5+COEFFICIENTS[1]*(x-TARGET)
        near_d = 0.003
        initial_near = parameters.copy()
        initial_near[0] = near_d**2*w/(2*c0*CHARGE*sqrt(exp(parameters[2]))*(1-x))
        _, near, _ = solution(near_d, CHARGE, initial_near)
        hess = hessian_at(near, COUPLING, COEFFICIENTS, CENTERS)
        time = hess[np.ix_([0,6],[0,6])]
        print(f'  nahe D=0.003: min homogener Zeitblock = {np.linalg.eigvalsh(time).min():+.9f}')
        if t_x > 0:
            electric_coupling = hess[[0,6], 8]
            h_bb = -hess[8,8] + electric_coupling @ np.linalg.solve(time,electric_coupling)
            print(f'  feste-Ladungs-Kruemmung H_BB = {h_bb:+.9f}, analytischer Grenzwert = {-2*c0*(1-x)/x:+.9f}')
