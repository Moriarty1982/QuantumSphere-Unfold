import mpmath as mp
import numpy as np


mp.mp.dps = 45
X = (mp.mpf(5494056)/10**7)**2
XI = 1/mp.sqrt(1-X)
BOOST = mp.sqrt(XI**2-1)


def hessian(y, parameters, scales):
    vector_weight, charged_weight, neutral_weight, gram_weight = parameters
    u_scale, v_scale, charged_scale, neutral_scale = scales
    sine, cosine = mp.sqrt(1-y), mp.sqrt(y)

    def dot(left, right):
        return sum(a*b for a,b in zip(left,right))

    def potential(u1,u2,u3,v1,v2,v3,e1,e2,n1,n2):
        u1,u2,u3 = (value/u_scale for value in (u1,u2,u3))
        v1,v2,v3 = (value/v_scale for value in (v1,v2,v3))
        u_time = mp.sqrt(1+u1**2+u2**2+u3**2)
        v_time_local = mp.sqrt(1+v1**2+v2**2+v3**2)
        v_time = XI*v_time_local+BOOST*v1
        v_space = (BOOST*v_time_local+XI*v1,v2,v3)
        xi = u_time*v_time-dot((u1,u2,u3),v_space)
        charged = (charged_scale+e1,e2)
        neutral = (cosine*(neutral_scale+n1)-sine*n2,sine*(neutral_scale+n1)+cosine*n2)
        charged_norm = dot(charged,charged)
        neutral_norm = dot(neutral,neutral)
        gram = xi**2 * dot(charged,neutral)**2 - (xi**2-1)*charged_norm*neutral_norm
        return (vector_weight*(xi-XI)**2/2 + charged_weight*(charged_norm-charged_scale**2)**2/4
                +neutral_weight*(neutral_norm-neutral_scale**2)**2/4 + gram_weight*gram**2/2)

    origin = (mp.mpf(0),)*10
    result = mp.matrix(10)
    for i in range(10):
        for j in range(i,10):
            derivatives = tuple((index==i)+(index==j) for index in range(10))
            result[i,j] = result[j,i] = mp.diff(potential,origin,derivatives)
    return result


def trace_square_derivative(hess, step):
    def trace_square(y):
        matrix = hess(y)
        return sum(value**2 for value in matrix)

    return (trace_square(X+step)-trace_square(X-step))/(2*step)


def closed_formula(params, scales):
    vector_weight, _, _, gram_weight = params
    u_scale, v_scale, fe, fn = scales
    f = 1/u_scale**2 + 1/v_scale**2
    j = 1/fe**2 + 1/fn**2
    radius = fe**2 * fn**2
    polynomial = (-(1+5*X)*(1-X)**2*f**2 + 2*(1-X)*(1-6*X)*f*j + 3*(1-2*X)*j**2)
    return -4*vector_weight*X*(1+5*X)*f**2 + 16*gram_weight*radius**2*X/(1-X)*polynomial


if __name__ == '__main__':
    equal = (mp.mpf(1),)*4
    weak = tuple(map(mp.mpf, ('0.04','0.03','0.02','0.01')))
    unequal = (mp.sqrt(2),mp.sqrt(2),mp.mpf(1),mp.mpf(1))
    zero_vector = (mp.mpf(0),*weak[1:])
    tuned_vector = closed_formula(zero_vector,unequal)/(4*X*(1+5*X))
    for label,params,scales in (('gleiche Skalen, Einheitskoeffizienten',equal,equal),
                                ('gleiche Skalen, schwache Kopplungen',weak,equal),
                                ('ungleiche Skalen, logarithmisch angepasst',(tuned_vector,*weak[1:]),unequal)):
        at_y = lambda y: hessian(y,params,scales)
        step = mp.mpf('1e-9')
        matrix = at_y(X)
        derivative = (at_y(X+step)-at_y(X-step))/(2*step)
        trace_derivative = 2*sum(value*slope for value,slope in zip(matrix,derivative))
        check = trace_square_derivative(at_y,step/10)
        assert abs(trace_derivative-check) < mp.mpf('1e-12')
        print(label)
        print(f'M^4 = {float(params[0]):.12f}')
        matrix_float = np.array(matrix.tolist(),dtype=float)
        derivative_float = np.array(derivative.tolist(),dtype=float)
        mass_squares,vectors = np.linalg.eigh(matrix_float)
        masses = mass_squares > 1e-10
        assert masses.sum() == 4
        print('Vier positive Massquadrate: ' + ', '.join(f'{v:.12f}' for v in mass_squares[masses]))
        print(f'd Tr(H^2)/dy = {float(trace_derivative):+.12e}')
        stiffness = params[-1]*(scales[2]*scales[3])**4*XI**4
        closed = closed_formula(params,scales)
        assert abs(trace_derivative/stiffness - closed) < mp.mpf('1e-12')
        scale_slope = trace_derivative/(32*mp.pi**2*stiffness)
        print(f'Logarithmischer Beitrag d[(y-X)_1]/d ln(mu) = {float(scale_slope):+.12e}')
        if params[0] != 1:
            slopes = np.diag(vectors.T @ derivative_float @ vectors)[masses]
            positive = mass_squares[masses]
            mu_squared = 0.04
            force = np.sum(positive*slopes*(np.log(positive/mu_squared)-1))/(32*np.pi**2)
            print(f'Bei mu^2=0.04, nur endlicher CW-Anteil: (y-X)_1 = {-force/float(stiffness):+.12e}')
