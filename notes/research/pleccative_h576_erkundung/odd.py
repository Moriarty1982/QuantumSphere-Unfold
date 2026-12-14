from angles import ray, X, np, degrees, radians
# Post hoc: odd part of the projector under C, all three marks
Xmat=X.data
for d in [15,15-degrees(.0395773),10,20]:
    coeff=np.sin(radians(12*d))
    for r in range(3):
        a=60*r
        U=np.stack([ray(a).data,ray(a+90).data],axis=1)
        def P(t):
            v=ray(t).data
            return np.outer(v,v.conj())
        diff=P(a+6*d)-P(a-6*d)
        assert np.allclose(diff,coeff*U@Xmat@U.T.conj())
    print('delta, odd coefficient',d,round(coeff,12))


