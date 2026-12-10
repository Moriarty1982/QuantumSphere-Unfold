# Einfluss der übrigen Nullstellen auf den oberen Fixpunkt

Seien K₁ der quadratikbereinigte Logarithmus des ersten Nullstellenpaars und K_ξ der entsprechende volle Ausdruck aus ξ, jeweils bei t = y₁/μ. Untersucht wird die numerische Fortsetzung für K_w = K₁ + w(K_ξ−K₁). w ist ausschließlich ein Diagnoseparameter. Es wird keine native Kopplung oder neue physikalische Dynamik postuliert.

| Gewicht w des Rests | Obere verfolgte Wurzel | Steigung der algebraischen Iteration |
|---:|---:|---:|
| 0 | 1,85790551 | 0,311860 |
| 1/4 | 1,83791834 | 0,352406 |
| 1/2 | 1,81627173 | 0,396038 |
| 3/4 | 1,79255307 | 0,443491 |
| 1 | 1,76614878 | 0,495851 |

Die Steigung an einer Wurzel ist (μ²−1) K_w′(μ), aus direkter Differentiation derselben Rückeinspeisung wie in der vorherigen Notiz. Auf allen fünf geprüften Werten bleibt die verfolgte Wurzel attraktiv. Der historische Wert μ≈1,86366225 würde in dieser Interpolation w≈−0,088783 verlangen. Das ist eine rückwärts berechnete Diagnose und keine Auswahlregel: Am historischen Wert wirkt die natürliche Addition des vollen Rests in die falsche Richtung.

Für jedes weitere auf der kritischen Linie liegende Paar oberhalb von y₁ gilt bei 0<t<y₁ der strikte Term log(1−x)+x<0 mit x=(t/y_n)². Die Aussage über das Vorzeichen einzelner bekannter Paare erfordert keine globale Annahme über alle Nullstellen. Der volle Rest stammt separat aus direkter Auswertung von ξ. Die fünf Wurzeln und ihre Steigungen sind numerisch; keine Aussage über das gesamte Intervall aller w wird beansprucht. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
