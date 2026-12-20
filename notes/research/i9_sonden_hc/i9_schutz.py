from hc_halo import s,I,T,D,P,Q
A=(I-P)*T*P*Q
B=(I-P)*D*P*Q
u=s.symbols('u',real=True)
L=s.I*A/s.sqrt(15)+u*B
G=s.simplify(L.H*L)
S=s.Matrix.hstack(*(P*Q).columnspace())
assert D*B*S==S
M=(S.T*S).inv()*S.T*D*A*S
assert D*A*S==S*M
print('charpoly of D A on HC+ dark',M.charpoly().as_expr().factor())
print('trace',s.factor(s.trace(G)))
