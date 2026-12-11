# k816 Schritt 5: Auszaehlung der Wirkung von Monodromie / Blattvertauschung / Decktransformation in den Wandketten-Skripten

Skripte unter `notes/research/op1_topologie_pruefung_2026_12_09/`. Nur gezaehlt und zitiert, nicht bewertet.
Kuerzel: **M_k** = Zustand per Linksmultiplikation mit k = sigma_x (= J_B|Kern, in (CC,AA)- bzw. (e0,e8)-Basis; in B+-Basis diag(+1,-1)). **M_i** = Zustand per Linksmultiplikation mit d(pi) (= -L8 bzw. +L8 je Konvention; im Kern [[0,1],[-1,0]]). **Op k** / **Op d(pi)** = nur Operator-Ebene, Konjugation mit k bzw. d(theta), d(pi). "Phase" = nur Zahl/Phase, keine Matrix.

| Datei:Zeile | Was | Wirkung auf | Element / Matrix | Klasse |
|---|---|---|---|---|
| k776:20-21 (Kommentar P2), :66-67 | `k_g*e_p*k_g.inv() == e_m` und umgekehrt (assert) | Operatoren e± | Konjugation mit k = sigma_x | Op k |
| k776:73-78, :81-90 | `d = exp(-theta*i_g/2)`, `d*j_g*d.inv()`, `d*k_g*d.inv()`; theta = pi/2 | Operatoren j, k | Konjugation mit d(theta) (i_g = [[0,1],[-1,0]]) | Op d (theta, pi/2) |
| k776:21-22 (Kommentar P5), :108-117 | `kpsi = k_g*psi`; b_S, b_C vor/nach | Zustand psi (Dublett, sigma_z-Basis) | Linksmult. mit k = sigma_x | **M_k** |
| k777:12-17 (Kommentar P6), :35-36, :41 | `d_pi = exp(-pi*i_g/2)`; `d_pi*j_g*d_pi.inv() == -j_g` | Operator j | Konjugation mit d(pi) | Op d(pi) |
| k777:37, :42 | `k_g*j_g*k_g.inv() == -j_g` | Operator j | Konjugation mit k | Op k |
| k777:51-71, :73-81 | Schliessung 4 pi w/beta = 2 pi k + tau0; "Faserphase sammelt +pi je Umlauf" | keine Matrix | Zahl/Phase | Phase |
| k778:17-22 (Kommentar I1, I2) | I2: Monodromie = Blattvertauschung; Alternative M' = diag(+1,-1) auf (CC,AA) ausgeschlossen | (Text) | M = Austausch CC<->AA | M_k (Festlegung) |
| k778:56-58 | `M = sx`; `M*cc == aa`, `M*aa == cc` | Zustaende CC, AA (Paarraum) | Linksmult. sigma_x in (CC,AA) | **M_k** |
| k778:64-72 (P8) | `M*Bp == Bp`, `M*Bm == -Bm` | Zustaende B± | sigma_x = diag(+1,-1) in B±-Basis | **M_k** |
| k778:76-78 (P9) | `sx*C == C`, `sx*A == -A` | Zustaende C, A (Strangraum) | sigma_x (diag(+1,-1) auf {C,A}) | **M_k** |
| k778:91-96 (P10) | `psi2 = sx*psi`; b_C(sigma_x psi) | Zustand psi | Linksmult. sigma_x | **M_k** |
| k778:105-112, :118-120 (P11) | `rho_nach = M*rho*M`, `psi_nach = M*psi_p`, Amplituden alpha', beta' | Zustand psi_p, Dichtematrix rho | Linksmult. sigma_x (bzw. Konjugation von rho mit sigma_x als Folge) | **M_k** |
| k779:4-6, :51 (`qc.cx(1,0)`), :9-10 | "kontrollierte Monodromie" als CX auf Paar-Qubit | Zustand (Paar-Qubit |0>=CC,|1>=AA) | X = sigma_x kontrolliert | **M_k** |
| k781:58-66 (P2) | `phasen = [pi, 2 pi]`, `exp(i pi) = -1`, "B−-Eigenphase" | keine Matrix | Phase (Zahl -1 als B−-Eigenwert aus k778) | Phase |
| k781:43-53 (P1), :70-79 (P3) | Lift-Kriterium lk mod 2; Schliessbedingungen mod 2 pi | keine Matrix | Zahl/Phase | Phase |
| k787:99-104, :105-121 (P1) | `d = c*eye - s*i_g`; `Ad_j = d*j_g*dinv`, `Ad_k = d*k_g*dinv`, allgemeines theta | Operatoren j, k | Konjugation mit d(theta) | Op d |
| k787:123-146 (P2) | konjugierte Buchhaltung tau0 -> -tau0 | keine Matrix | Zahl | Phase |
| k787:189 | `deck_swap = k_g*j_g*k_g.inv()`; `== -j_g` | Operator j | Konjugation mit k | Op k |
| k787:191-196 | `bC_nach = ((sx*bC).T*sz*(sx*bC))`; b_C invariant | Zustand bC = (1,1)/sqrt2 (Dublett) | Linksmult. sigma_x | **M_k** |
| k788:81-91 (`X`, `U(f,s)`), :118-122 (P1) | `U_s(1) == X`; U_s(f) = |B+><B+| + e^{i s pi f}|B-><B-| | Zustaende (Paar-Qubit, B+-Eigenbasis) | f = 1: sigma_x (= diag(1,-1) in B±); f < 1: diag(1, e^{i s pi f}) in B± (Pfadmodell, keine d(pi)) | **M_k** (f = 1); Teildurchgang eigene Familie |
| k788:93-102, :104-112, :190-205 | `gate4`, `verteilung`, `qiskit_lauf` (U_s(f) als 4x4/qiskit-Operator, kontrolliert) | Zustaende | wie vorige Zeile | **M_k** (f = 1) / Familie U_s(f) |

## Zaehlung (nach Tabellenzeilen)
- Zustandswirkung **M_k** (Linksmultiplikation mit sigma_x = J_B|Kern, bzw. U_s(1) = X): 11 Tabellenzeilen: k776:108-117; k778:56-58, :64-72, :76-78, :91-96, :105-120; k779:51; k787:191-196; k788:81-122 (zwei Zeilen: Definition/P1 und gate4/qiskit); dazu 1 Festlegungszeile (I2, k778:17-22) und die k788-Teildurchgangsfamilie U_s(f<1), die weder M_k noch M_i ist. In 4 Dateien (k776, k778, k779, k787) plus k788.
- Zustandswirkung **M_i** (Linksmultiplikation mit d(pi)): **0 Stellen**.
- **Nur Operator-Ebene**: Konjugation mit k: 3 Stellen (k776:66-67, k777:37/42, k787:189); Konjugation mit d(theta): 3 Stellen (k776:73-90, k777:35-36/41 mit d(pi), k787:99-121).
- Nur Zahl/Phase, keine Matrix: 4 Stellen/Gruppen (k777:51-81, k781:43-79 gesamt, k781:58-66, k787:123-146).
- k781 enthaelt keine Matrixwirkung der Monodromie auf Zustand oder Operator.

## Wortlaut aus `op1_topologie_pruefung_2026_12_09/README.md` und Skriptkoepfen (kurz)
- README:42: "Die Spiegelung der Blaetter IST die Monodromie."
- README:39-41: "die Monodromie ist ... ein Deck-Transport *um* den Verzweigungskreis"; "sie ist auch nicht J_B (H121 bleibt unberuehrt: J_B ist Automorphismus ...)".
- README:76: "die Blattvertauschung ist die innere Konjugation mit k = sigma_x."
- README:79 (P5 Zustandswirkung): "psi -> k psi: b_S -> -b_S, b_C bleibt - die Monodromie laesst alle vier Frames (auf der b_C-Achse) fest: Decktransformation, kein Frame-Transport."
- README:86-87: "J_B ist nicht nur Automorphismus, sondern die **Decktransformation der Wand-Ueberlagerung**" (widerspricht textlich Zeile 39-40 "nicht J_B").
- README:147-148 / k778:19-22 (I2): "die Monodromie ist Blattvertauschung, nicht Phasendrehung eines Einzelblatts; die Alternative M' = diag(+1,-1) auf (CC, AA) wuerde B+ <-> B- tauschen statt pi zu geben und ist durch k776 P2 (Decktransformation, kein Phasentransport) ausgeschlossen."
- README:143-144 (k778-Raumtrennung): Monodromie "Austausch CC <-> AA" im Paarraum; "unter der Austausch-Operation ... wechselt das Vorzeichen" (Kraus-Operator).
- README:373 / k787:118-121 (P1): "Kraeuselung (Ad_d(K*l), H276/H280) und Monodromie (Ad_d(pi), k777 P6) sind dieselbe Operator-Familie" (Operator-Ebene).
- k777:12-17 (P6): "Die Decktransformation (Konjugation mit k) bildet j auf -j ab: -j = k j k" (Operator-Ebene; d(pi) und k geben dasselbe j -> -j).
- k788:20-28: "der VOLLE Durchgang wirkt als X (exakt, beide Familien)"; "U_s(1) = X EXAKT in beiden Familien".
- Eine Aussage, die M_i als Zustandswirkung ausdruecklich ausschliesst oder festlegt, steht nicht im README/den Skriptkoepfen; ausdruecklich ausgeschlossen ist nur M' = diag(+1,-1) auf (CC,AA) (I2, k778:19-22), dies ist weder M_k noch M_i.
