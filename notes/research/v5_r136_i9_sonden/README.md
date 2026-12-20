# v5-r136 Two HC probes and the wall contact

[I9 scripts and protocols](../i9_sonden_hc/README.md)

This retrospective exploration uses the H512 matrices and the two wall
directions of the I9 calculation. The checks concern a specific pair of modes.
They do not supply a measurement law for OP5.

\paragraph{A four-dimensional carrier.}
In the real basis \(e_0,\ldots,e_{15}\), let \(B\) exchange indices
\(i\) and \(i+8\) for \(0\le i<8\) with sign positive for \(i=0\)
and negative otherwise. Use the H512 time and selector matrices
in the order of k743b. Write
\(P=(1+B)/2\), and let \(L\) denote left multiplication by \(e_8\).
For light input \(f=(e_2+e_9)/\sqrt{2}\), form the two columns
\(V=\sqrt{2}[Pf,(1-P)f]\) and set \(W=LV\).
Here \(f^\top Bf=0\), hence \(V^\top V=I_2\).
On the shell \(G=L/2\) and \(L^2=-I\), so the rotation angle is \(\pi/3\).
The H571 step \(U=\exp(2\pi G/3)\) gives
\[
 UV=V/2+\sqrt{3}W/2,\qquad V^\top W=0,\qquad W^\top W=I_2.
\]
The columns of \(W\) lie in the twelve-dimensional space decoupled
from the core under H512. Their smallest joint invariant space under
the time matrix \(T\) and selector \(D\) has dimension four.
On this space set \(X=DB\), \(Y=(T+XTX)/2\).
Direct multiplication gives \(X^2=-I\), \(Y^2=-14I\) and \(XY=-YX\).
The three generators \(X,Y/\sqrt{14},XY/\sqrt{14}\), each divided by two,
therefore have negative sum of squares \(3I/4\).
The real carrier is one quaternionic line. Its complexification contains
two spin-one-half doublets for this algebra. Identifying that spin with
a horizon puncture would require a further physical argument.

\paragraph{What the wall sees.}
Let \(K=[e_0,e_8]\) and let \(L_i\) denote left multiplication by \(e_i\).
For the directional term of H561 take
\(A_\pm=K^\top L(L_1\pm L_2)G/\sqrt{2}\).
On the pair \(W\) the two contact matrices obey
\[
 (A_+W)^\top A_+W=\tfrac14\operatorname{diag}(0,1),\qquad
 (A_-W)^\top A_-W=\tfrac14\operatorname{diag}(1,0).
\]
The squared contacts restricted to the full carrier each have two
nonzero eigenvalues, \(1/4\) and \(1/28\), by direct matrix evaluation.
On the pair, \(DW=Wd\) with \(d\) the negative exchange matrix.
In dimensionless H512 time the singular term \(D/(4t^3)\) gives
\(R(x)=\exp(i x d)\) with \(x=1/(8t^2)\) up to a phase origin.
For either orientation separately, write \(M=(A_\pm W)^\top A_\pm W\).
Then \(\pi^{-1}\int_0^\pi R(x)^\dagger M R(x)\,dx=I_2/8\).
This phase average assumes uniform sampling modulo \(\pi\).
The ratio to the peak \(1/4\) is one half. It measures contact strength.
For the initially invisible unit column \(v\) of \(W\), the full H512
derivative gives \(\|A_\pm(T/\sqrt{15}-iD/(4t^3))v\|^2
=1/30+1/(64t^6)\) at nonzero time.

\paragraph{What tracing out the modes measures.}
Under passive linear mode evolution, for a pure single excitation in \(V\), discarding the two modes in \(W\)
after the step gives vacuum weight \(3/4\) and surviving excitation weight
\(1/4\). Conditional on survival the excitation stays pure.
These weights describe different outcomes from the electric and magnetic
ports of H297. The choice to discard precisely these modes is an extra input.
For coherent alternatives the passive bosonic extension also needs an
input intensity and a time window. Setting a coherence factor \(r=1/2\) by hand would give
\(\arccos(\sqrt r)/2=\pi/8\) and \(\operatorname{artanh}(r)=(\ln3)/2\).
The calculation does not identify these parameters with individual probe
angles or a Lorentz boost.
The counting postulate and OP1 through OP5 remain unchanged.

The calculations are in \texttt{notes/research/i9\_sonden\_hc/},
in particular \texttt{i9\_spinlift.py}, \texttt{i9\_quaternion.py},
\texttt{i9\_halo\_spur.py} and \texttt{i9\_fock.md}.
