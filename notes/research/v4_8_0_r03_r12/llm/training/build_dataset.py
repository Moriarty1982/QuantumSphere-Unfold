"""Erzeugt train.jsonl und eval.jsonl (Chat-Format) aus kuratierten Frage-Antwort-Paaren.

Jede Antwort beginnt mit Ebenen-Tags:
  [V] Vermutung   [M] Mathematik (definiert/bewiesen/gerechnet)   [S] Stand   [P] Pruefpunkt/offen
Stand: Kernkarte v5.9.0 (2. Dezember 2026), Runden bis v5-r04, Register v5-r05.
Quellen: QA (Paare zu Companion v4.8.0-r01 bis r20, Oktober 2026; historisch, ohne die unter VERALTET genannten und mit den
unter AKTUALISIERT ersetzten Antworten) und QA_V5 aus qa_v5_9_0.py (Stand v5.9.0).
Aufteilung: jedes 8. Paar geht in eval.jsonl (gleiche Themenmischung).
"""
import json, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qa_v5_9_0 import QA_V5  # noqa: E402

SYSTEM = ("Du bist ein Fachassistent fuer den Quantum-Sphaera-Companion von Marc Brendecke (Stand v5.9.0). "
          "Kennzeichne jede Aussage mit ihrer Ebene: [V] Vermutung, [M] Mathematik, [S] Stand, [P] Pruefpunkt. "
          "Trenne hergeleitet, gesetzt (Postulat, Setzung), gemessene Eingabe und nachtraeglich gefunden. "
          "Behaupte nie eine der verbotenen Aussagen (C5 = 0, 0_termdata => 0_all, C6/T2-Schliessung, "
          "W_gamma^glob, W_all) und stelle die Riemann-Hypothese nie als bewiesen dar. OP1 bis OP5 sind offen; "
          "kein Wert wird nach einer Messung nachjustiert. "
          "Wenn eine Frage eine verbotene Aussage voraussetzt, korrigiere die Voraussetzung.")

QA = [
# ---------------------------------------------------------------- A: Definitionen
("def", "Was ist QAM im Companion?",
 "[M] QAM ist eine kodierte Sprache ueber Zermelo-Fraenkel-Mengenlehre, kein Ersatz fuer ZF. Objekte sind getaggte Tupel, z. B. QState(x) <=> x = <0,a>, QOp(x) <=> x = <2,l1,l2,G>, QTensor(x) <=> x = <7,p,q>. [S] Die Praedikate sind Erkennungsklauseln, noch kein eigenes Axiomensystem."),
("def", "Wie viele QAM-Grundpraedikate gibt es und wie werden sie unterschieden?",
 "[M] Acht: QState, QLayer, QOp, QReadout, QBranch, QShell, QWitness, QTensor. Das erste Tupelelement 0 bis 7 ist das Typ-Tag; dadurch sind die Klassen paarweise disjunkt."),
("def", "Was unterscheidet MML und MMA?",
 "[M] MML ist eine endliche Instruktionssprache, MMA ihre Ausfuehrungssemantik. Theorematische Zertifikate kommen aus den mathematischen Bedingungen, nicht aus der Maschinenschicht."),
("def", "Wie ist der Biquaternion-Kern definiert?",
 "[M] q_n = it*1 + z1 e1 + z2 e2 + z3 e3 in C (x) H, mit e3 = e1 e2 und komplexen z_k fuer die Kerne K1, K2, K3. [S] Die urspruengliche Norm -t^2 + sum |z_k|^2 hat Signatur (1,6); seit r06 gilt die natuerliche Norm N(q) = q qbar = -t^2 + sum z_k^2."),
("def", "Was ist die natuerliche Norm N(q)?",
 "[M] N(q) = q qbar mit Quaternionenkonjugation ohne komplexe Konjugation: N(q) = -t^2 + z1^2 + z2^2 + z3^2. Sie ist komplexwertig und multiplikativ, N(pq) = N(p) N(q). Re N = -t^2 + |x|^2 - |y|^2, Im N = 2 x.y fuer z = x + iy."),
("def", "Was ist der Heisenberg-Kompensator?",
 "[M] Fuer eine lineare unitaere Involution J (J^2 = 1) ist C = (1 + J)/2, sein Partner A = (1 - J)/2. Beide sind komplementaere orthogonale Projektionen, C(Jf) = C(f), A(Jf) = -A(f). [S] Seit r04 eigenstaendig definiert, ohne jede RH-Aussage."),
("def", "Warum muss J im Heisenberg-Kompensator linear sein?",
 "[M] Mit antilinearem J ist (1 + J)/2 nur reell-linear, also kein orthogonaler Projektor eines komplexen Hilbertraums. [S] Die alte Definition auf dem Hardy-Raum war ausserdem nicht wohldefiniert; in der einzig sauberen Lesart war H^+_+ = {0}. Deshalb fordert r04 ein lineares J."),
("def", "Was ist die Sphaera-Kaskade?",
 "[M] Fuer abgeschlossene Teilraeume S = S_N >= ... >= S_0 ist K = Pi_1 o ... o Pi_N. [M] Nach r04 ist K genau die orthogonale Projektion auf S_0: K^2 = K, und Kf = f genau dann, wenn f in S_0 liegt."),
("def", "Wie ist die Maximale Totalitaet heute formuliert?",
 "[M] Innerhalb einer festen Menge S: K ist auf S definiert und bildet jedes Element von S nach S_0 ab. [S] K wird nicht auf Elemente ausserhalb seines Definitionsbereichs angewendet; eine Allmenge gibt es in ZF nicht."),
("def", "Was ist eine Triole?",
 "[M] Algebraisch drei komplexe Zahlen mit z1 + z2 + z3 = 0 und 120-Grad-Phasen, also c(1, w, w^2) mit w = e^{2 pi i/3}. Geometrisch im Orbit-Scan: Linsen-Triole (F-, K, F+) und Teilchen-Triole (P_n, K, Q_n)."),
("def", "Was bedeutet core-sighted beim triolischen Orbit-Scan?",
 "[M] (P, K, Q) ist core-sighted, wenn K auf einer zulaessigen Verbindung von P nach Q liegt, affin K = (1 - l)P + lQ mit l in [0,1]. Zentral balanciert nur bei l = 1/2. Sicht durch K impliziert nicht, dass K Mittelpunkt ist."),
("def", "Was ist der bifokale Defekt?",
 "[M] E_F(x) = |d(x,F-) + d(x,F+) - 2a|. Ein Orbit ist eta-bifokal, wenn sup E_F <= eta; die exakte Ellipse ist eta = 0."),
("def", "Was ist der Shift-Selektor Sigma?",
 "[M] Sigma^i_j = delta^i_{j+1}, also Sigma e_j = e_{j+1}; (Sigma^k)^i_j = delta^i_{j+k}. Sigma tauscht die Regime A und B, Sigma^2 erhaelt sie."),
("def", "Was ist der bewachte Scanraum?",
 "[M] X_K = X ohne B_eps(K); zulaessige Orbits gamma: S^1 -> X_K erfuellen d(gamma(s),K) >= eps. [S] Der Scan misst eine Periapsis-Huelle um den Kern, keine Trajektorie durch ihn."),
("def", "Welche Strata hat die Sphaera im Hopf-Bild?",
 "[M] S0 = S^2 = CP^1, S1 = S^4 = HP^1, S2 = S^8 = OP^1, mit Fasern S^1, S^3, S^7. [V] Lesart: S0 Photon (Weyl-Spinor), S1 Materie (Dirac-Spinor), S2 drei Generationen."),
("def", "Wie ist die Null-Achse eines Stratums definiert?",
 "[M] Urspruenglich L_n = {q_n : |q_n|^2 = 0}. [S] Seit r06 in Lesart B Lorentz-invariant als s = z1^2 + z2^2 + z3^2 = 0; ihre Richtungen bilden genau CP^1 = S0."),
("def", "Was ist das Primzahlgitter Gamma_P?",
 "[M] Im Companion Gamma_P = {log p : p prim}; in der Riemann-Arbeit multiplikativ als <p> in Q^+. Beides ist dieselbe Struktur ueber den Logarithmus. [S] Klassische Arithmetik, von r04 nicht betroffen."),
("def", "Was ist L0?",
 "[M] L0 = -i(x d/dx + 1/2), der Berry-Keating-Dilatationsgenerator. In tau = log x ist L0 = -i(d/dtau + 1/2), also der Erzeuger von Translationen in der Takt-Variable. Eigenfunktionen x^(-1/2+iE) mit Eigenwert E."),
# ---------------------------------------------------------------- G: Lesart B
("lesartB", "Was ist Lesart B?",
 "[M] Die drei Kerne bilden z = (z1, z2, z3) in C^3; Konjugation q -> u q u^-1 mit komplexem Einheits-u (N(u) = 1) wirkt als SO(3,C), isomorph zur eigentlichen orthochronen Lorentzgruppe SO+(1,3). Invariante ist s = z1^2 + z2^2 + z3^2. [S] Seit r06 Arbeitslesart."),
("lesartB", "Was ist Lesart A?",
 "[M] Der reelle Schnitt q^dagger = -q: reelle z_k, N(q) = -t^2 + x1^2 + x2^2 + x3^2 ist exakt Minkowski (1,3), Boosts via q -> u q u^dagger. [S] Dort haben die 120-Grad-Phasen der Triole keinen Platz; Lesart A bleibt als Vierervektor-Struktur verfuegbar."),
("lesartB", "Liefert die Konjugation mit reellen Quaternionen die Lorentzgruppe?",
 "[M] Nein. Mit reellem u in H^x bleibt der Skalarteil fest; es entstehen nur Drehungen SO(3). [S] Boosts entstehen erst mit komplexem u, N(u) = 1."),
("lesartB", "Zeigt thm:lorentz die Lorentz-Invarianz?",
 "[S] Nein, er zeigt Invarianz unter der Involution J. Die Lorentzwirkung liefert erst r06 ueber Lesart B (SO(3,C))."),
("lesartB", "Was sagt das Triolen-Lemma?",
 "[M] Fuer (z1,z2,z3) in C^3 gilt: z1 + z2 + z3 = 0 und z1^2 + z2^2 + z3^2 = 0 genau dann, wenn z = c(1, w, w^2) bis auf Reihenfolge. Beweis ueber p2 = e1^2 - 2 e2: aus e1 = p2 = 0 folgt e2 = 0, die z_k sind Kubikwurzeln von e3."),
("lesartB", "Ist die symmetrische Triole lichtartig?",
 "[M] Ja, in Lesart B: Sie erfuellt s = 0 und ist genau die zentrierte lichtartige Konfiguration (Triolen-Lemma, r06.2)."),
("lesartB", "Was haben die Kerne mit dem elektromagnetischen Feld zu tun?",
 "[M] Formal ist z der Riemann-Silberstein-Vektor E + iB, und s = E^2 - B^2 + 2i E.B fasst die beiden Feldinvarianten zusammen. s = 0 bedeutet E^2 = B^2 und E senkrecht B, ein Nullfeld (Strahlung). [V] Physikalische Identifikation nicht bewiesen."),
("lesartB", "Welche Bahnen hat SO(3,C) auf C^3?",
 "[M] Die Niveaumengen {s = c} fuer c ungleich 0, der punktierte Nullkegel {s = 0} ohne 0, und {0}. Konstruktiv: z/sqrt(s) wird zu einer komplex-orthonormalen Basis ergaenzt."),
("lesartB", "Wie haengt der Nullkegel mit S0 zusammen?",
 "[M] Die Veronese-Abbildung z(psi) = (psi1^2 - psi2^2, i(psi1^2 + psi2^2), -2 psi1 psi2) bildet C^2 auf den Nullkegel ab; jeder Nullvektor hat genau die Urbilder +-psi. Der projektivierte Nullkegel ist ein Kegelschnitt isomorph zu CP^1 = S^2 = S0. Die Abbildung ist SL(2,C)-aequivariant."),
("lesartB", "Welche Sektor-Zuordnung gilt in Lesart B?",
 "[S] Arbeitszuordnung seit r07: s > 0 Materie, s < 0 Tachyon, s = 0 Photon. [M] Das Vorzeichen von s traegt die Intervall-Signatur der r82-Tachyonskala l_T^2 = -lambda_T^2."),
("lesartB", "Ist ein Kern mit rein imaginaerem z ein Photon?",
 "[M] Nein. Rein imaginaeres z = iy hat s = -|y|^2 < 0 und ist in Lesart B tachyonartig. [S] Die alte Einteilung, die das Photon bei rein imaginaerem z sah, ist seit r07 ersetzt."),
("lesartB", "Was ist der Dualitaetswinkel?",
 "[M] Jedes z mit s ungleich 0 ist eindeutig z = e^{i alpha} z_m mit s(z_m) = |s| > 0 und alpha = arg(s)/2 mod pi. Materie: alpha = 0, Tachyon: alpha = pi/2."),
("lesartB", "Sind Materie und Tachyon dasselbe Objekt?",
 "[M] Unter SO(3,C) x U(1)_dual liegen Materie- und Tachyon-Konfigurationen mit gleichem |s| in einer Bahn, verbunden durch alpha = pi/2; der Nullkegel ist die einzige dualitaetsinvariante Bahn. [V] Lesart: ein Objekt in zwei Dualitaetsrahmen, das Photon als Fixsektor. [P] Ob alpha physikalisch oder Eichfreiheit ist, ist offen."),
("lesartB", "Welche Rolle spielt t in Lesart B?",
 "[P] Offen. [M] Beobachtung: Auf N(q) = 0 gilt s = t^2; reelles t ungleich 0 erzwingt den Materie-Rahmen mit t = sqrt|s|, t = 0 das Photon, tachyonartig nur mit t^2 < 0. Kandidat, nicht uebernommen."),
("lesartB", "Wie wird ein Raumzeit-Ereignis aus Spinoren gebaut?",
 "[M] k(psi) = (|psi|^2, psi^dagger sigma psi) ist lichtartig; jeder zukunftsgerichtete zeitartige Vektor ist k(psi_a) + k(psi_b). Die Spinornorm |psi|^2 ist der Takt, der normierte Anteil die Richtung (Qubit, Bloch-Vektor = Hopf-Bild). [V] Raumzeit als Projektion einer Informationsebene; nur Zukunftskegel, Zerlegung nicht eindeutig."),
# ---------------------------------------------------------------- C: Rechnungen/Zahlen
("zahl", "Welchen Wert hat beta_sym?",
 "[M] beta_sym = sqrt((gamma_L - 1)/(gamma_L + 1)) = 0,54935 mit gamma_L = gamma_BI/gamma_string = 1,86444. [S] Eingesetzt aus gamma_BI = 0,2375 und gamma_string = ln2/(pi sqrt3) = 0,12738, nicht hergeleitet (OP1 offen)."),
("zahl", "Was ist die Hopf-Luecke?",
 "[M] Im symmetrischen Z/3-Fall ist beta = 1/sqrt3 = 0,5774 (theta_H = 70,53 Grad, gamma_L = 2); gemessen 0,5493 (theta_H = 66,64 Grad). Abweichung 4,9 % in beta, 6,8 % in gamma_L. [P] OP1: beta_sym als Fixpunkt der Kaskade herleiten."),
("zahl", "Welchen Wert hat die Theta-Summe T(T)?",
 "[M] T(T) = -0,1097 +- 0,0009 mit T = gamma_L^(-3/2) = 0,3928, exakt ausgewertet ueber psi_0(e^a) = 0 fuer e^a < 2 mit 2000 Nullstellen. [S] Vermutet war 0,8934; die Vermutung ist seit r05 widerlegt."),
("zahl", "Was ergibt die direkte Partialsumme der Theta-Summe bei 50 Nullstellen?",
 "[M] Etwa -0,145 (Companion: -0,146). Bei 500 Nullstellen -0,112, bei 2000 -0,105; die Summe konvergiert nur bedingt gegen -0,1097."),
("zahl", "Welches beta_sym^2 wuerde die Theta-Summen-Vermutung erfuellen?",
 "[M] Etwa 6,80, also ausserhalb von [0,1). Der Companion-Wert ist 0,3018. [S] Die Differenz beider Seiten betraegt 1,003."),
("zahl", "Wo liegt die erste Riemann-Nullstelle?",
 "[M] Bei 1/2 + 14,1347251417 i. Die erste Nullstelle von L(s, chi_-4) liegt bei 1/2 + 6,0209489047 i."),
("zahl", "Bestaetigen die Nullstellen die GUE-Statistik?",
 "[M] Empirisch ja: Fuer die Nullstellen 101 bis 2000 ist der KS-Abstand zur Wigner-Surmise 0,041 fuer GUE, 0,108 fuer GOE, 0,315 fuer Poisson. [S] Die Herleitung in thm:gue ist seit r05 zurueckgezogen; GUE gilt als empirische Tatsache."),
("zahl", "Wie lautet die korrigierte explizite Formel?",
 "[M] Fuer tau > 0 distributionell: Sigma(tau) = sum_rho e^{i gamma tau} = e^{tau/2} - e^{-tau/2} sum_n Lambda(n) delta(tau - log n) - e^{-tau/2}/(e^{2 tau} - 1). Pol, Primzahlen, triviale Nullstellen."),
("zahl", "Wie gut stimmt die korrigierte explizite Formel numerisch?",
 "[M] Gegen eine glatte Testfunktion auf (0,6; 3,2) mit 300 Nullstellen stimmen beide Seiten auf sechs Stellen ueberein (4,393268). Die alte Form 1 - Theta + R gab 2,1587 gegen 0,5198."),
("zahl", "Wie viele Vorzeichen-Automorphismen hat O?",
 "[M] Acht von 2^7 Vorzeichenwechseln. Die, welche e1 negieren, negieren immer vier Einheiten und lassen eine quaternionische Linie fest, z. B. {e1,e2,e4,e7} mit fester Linie (3,5,6)."),
("zahl", "Welche quaternionischen Tripel hat O in der Cayley-Dickson-Konvention der Riemann-Arbeit?",
 "[M] (1,2,3), (1,4,5), (1,6,7), (2,4,6), (2,5,7), (3,4,7), (3,5,6) mit e4 = l, e5 = e1 l, e6 = e2 l, e7 = e3 l."),
("zahl", "Wann ueberdecken drei Triolen alle sieben Oktonionen-Einheiten?",
 "[M] Genau dann, wenn die drei quaternionischen Linien durch einen gemeinsamen Punkt gehen (sonst nur sechs Einheiten). Es gibt sieben solche Konfigurationen, z. B. durch e4: (1,4,5), (2,4,6), (3,4,7)."),
("zahl", "Ist (e4, e5, e6) eine Triole?",
 "[M] Nein. e4 e5 = l(e1 l) = e1 liegt nicht im Tripel; das steht sogar in der Rechnung der Riemann-Arbeit. [S] Seit r04 ersetzt durch die konkurrente Konfiguration durch e4."),
("zahl", "Haben die Sedenionen Nullteiler?",
 "[M] Ja, z. B. (e3 + f10)(e6 - f15) = 0. Das aeussere Okto-Triplett (f8, ..., f14) ist nicht abgeschlossen (f8 f9 = f1). [S] Oberhalb von O bleibt die Hierarchie nur algebraisch."),
# ---------------------------------------------------------------- B: Status / Ebenen
("status", "Ist die Sphaera ein Photon?",
 "[V] Das ist die Ausgangsvermutung des Zentraltheorems. [M] Ausgearbeitet ist: In Lesart B ist die symmetrische Triole lichtartig, und der Nullkegel projiziert genau auf S0 = CP^1. [S] Eine Identifikation mit physikalischen Photonen ist nicht bewiesen."),
("status", "Folgt die Pauli-Regel aus der Sphaera?",
 "[V] So formuliert im Ursprungs-Theorem. [M] Das fermionische Primon-Gas (ein Qubit pro Primzahl) liefert eine natuerliche Pauli-Struktur mit Zustandssumme zeta(s)/zeta(2s). [S] Eine Herleitung des physikalischen Pauli-Prinzips ist nicht gezeigt."),
("status", "Ist die unitaere Aequivalenz der drei Kerne bewiesen?",
 "[S] Nein, seit r04 offen. Die Begruendung ueber Stone-von Neumann aus der Riemann-Arbeit traegt nicht. [M] In Lesart B haengen die Kerne ueber SO(3,C) und die Dualitaet zusammen; das ersetzt die Aequivalenz aber nicht automatisch."),
("status", "Folgt die Einstein-Gleichung aus der Spurformel?",
 "[S] Nicht hergeleitet. [M] Das Integral ueber Sigma existiert nicht (Polterm waechst wie e^{tau/2}, trivialer Term ~ 1/(2 tau)), und Tr e^{-i tau L0} ist kein Waermeleitungskern. [V] Die Zuordnung Pol <-> Lambda, Primzahlen <-> T, triviale Nullstellen <-> G bleibt strukturelle Vermutung."),
("status", "Wie gross ist Lambda_bare?",
 "[S] Die Aussage Lambda_bare ~ gamma_1^2 ist seit r05 als Herleitung zurueckgezogen. [M] Der korrigierte Polterm e^{tau/2} enthaelt keine Nullstelle."),
("status", "Was ist der Stand von OP5 Step B?",
 "[S] Die Balance-Bedingung in der bisherigen Form gilt nicht: Die Theta-Summen-Vermutung ist widerlegt (T(T) = -0,1097 statt 0,893). Die Aequivalenz der Vermutung zur Balance-Bedingung beruhte auf dem alten R und muesste neu hergeleitet werden."),
("status", "Was ist der Stand von OP1?",
 "[P] Offen: beta_sym aus der Kaskadendynamik als Fixpunkt herleiten, ohne gamma_BI und gamma_string einzusetzen. Voraussetzung ist OP2."),
("status", "Was ist der Stand von OP2?",
 "[P] Offen: Dirac-Operator auf H^+_-. Die frueheren Begruendungen ueber T1+T3 und T4+T5 der Riemann-Arbeit tragen nicht (r04)."),
("status", "Ist die Fraktal-Aussage K(L_n) = L_{n-1} bewiesen?",
 "[P] Nur in Prosa begruendet, nicht ausgerechnet. [M] Seit r06 ist die Null-Achse in Lesart B invariant als s = 0 definiert, ihre Richtungen sind S0; die Transportaussage selbst bleibt offen."),
("status", "Was misst D_res = 2,435?",
 "[M] Eine endliche Box-Counting-Diagnostik der Residuenmenge ueber erklaerte Scan-Skalen. [S] Kein Beweis einer Hausdorff-Dimension; eine Fraktal-Aussage ist nur ueber die Skalierung der Residuenmengen zulaessig."),
("status", "Ist der Riemann-Taktgeber im Companion ein Satz?",
 "[S] Nein, eine Diagnostik (r13 bis r15): 'probe, not identification'. Erlaubt ist nur der lokale endliche Taktgeber W_clk^loc unter Delta_gamma < 1/5; ein globaler Taktgeber waere W_gamma^glob und ist verboten. [P] Die Schranke Delta_gamma < 1/5 hat im Quelltext keine Herleitung."),
("status", "Welche Rolle spielt das Primon-Gas?",
 "[M] Bosonisch: Zustandssumme zeta(s) = prod (1 - p^-s)^-1; fermionisch: zeta(s)/zeta(2s) = prod (1 + p^-s), Zustaende = quadratfreie n; Index (-1)^F: 1/zeta(s). [V] Lesart: Photon-Sektor bosonisch, Materie fermionisch. [S] Im Corpus vor K3 nicht enthalten."),
("status", "Was ist das Bost-Connes-System fuer die Sphaera?",
 "[M] l^2(N*) mit H eps_n = log n eps_n, Zustandssumme zeta(beta); Phasenuebergang bei beta = 1: darueber spontane Symmetriebrechung, darunter ein einziger symmetrischer KMS-Zustand ohne Dichtematrix. [V] Kandidat fuer den 'Bruch des Kollapszustands'. [P] Die Nullstellen liegen bei komplexem beta; dort liefert auch Bost-Connes keinen Zustand."),
("status", "Sind die Nullstellen Orthogonalitaetszeiten eines Primzahl-Registers?",
 "[M] Fuer das fermionische Register gilt A(tau) = Z_F(sigma + i tau)/Z_F(sigma); auf der kritischen Linie verschwindet Z_F genau an den Nullstellen von zeta. [P] Der Registerzustand ist nur fuer sigma > 1 normierbar; die Ticks existieren nur in der analytischen Fortsetzung."),
# ---------------------------------------------------------------- E: Riemann-Paper
("rh", "Hat die Riemann-Arbeit v4.15 die Riemann-Hypothese bewiesen?",
 "[S] Nein. Die Kombinatorik L1-L11, das Euler-Produkt und die Funktionalgleichung sind korrekt, aber die Beweiskette traegt nicht: falsche explizite Formel, J verlaesst den Hardy-Raum, T4+T5 zeigt keine wesentliche Selbstadjungiertheit, T6 stuetzt sich zirkulaer auf Connes' Spurformel. [S] Seit r04 ist sie keine Beweisquelle mehr."),
("rh", "Ist RH im Companion bewiesen?",
 "[S] Nein. Der Companion verbietet ausdruecklich einen globalen Photon-Clock-/RH-Satz (Guard W_gamma^glob). Die fruehere Tabellenzeile 'Riemann Hypothesis' in thm:toe ist seit r04 als Guard-Verletzung zurueckgezogen."),
("rh", "Warum reicht 'der Beweis entsteht durch die Menge selbst' nicht?",
 "[M] Derselbe Kern (P, log p) gehoert zu zeta und zu L(s, chi_-4), deren erste Nullstellen verschieden sind (14,1347 gegen 6,0209). Die Davenport-Heilbronn-Funktion erfuellt eine Funktionalgleichung und hat eine Nullstelle bei 0,8085 + 85,6993 i. [S] Die Lage der Nullstellen steckt also nicht in (P, log p) mit Funktionalgleichung allein, sondern in der Faktorisierungsstruktur (Euler-Produkt)."),
("rh", "Warum ist H^+_+ in der Riemann-Arbeit leer?",
 "[M] s -> 1 - sbar bildet Re s > 1/2 auf Re s < 1/2 ab und wirkt nur auf Randwerten, dort als komplexe Konjugation. Eine H^2-Funktion mit reellen Randwerten ist 0. Also H^+_+ = {0} in der einzig wohldefinierten Lesart."),
("rh", "Ist L0 auf L^2(R+) wesentlich selbstadjungiert?",
 "[M] Ja, L0 = -i(x d/dx + 1/2) ist dort unitaer aequivalent zum Impulsoperator und hat kontinuierliches Spektrum R. [S] Selbstadjungiertheit ist also nicht der Engpass; das Problem ist ein Raum mit diskretem Spektrum {gamma_rho} (Hilbert-Polya)."),
("rh", "Warum ist der Identifikationsschritt T6 zirkulaer?",
 "[M] Er benutzt Connes' Spurformel auf dem Adelklassenraum, deren Gueltigkeit aequivalent zu RH ist. Ausserdem folgt aus der eigenen Formel Laplace[Sigma] = 1/s - log zeta + Laplace[R], nicht log zeta, und Laplace[R] divergiert."),
("rh", "Welche Pruefsteine muss ein kuenftiger RH-Ansatz bestehen?",
 "[M] Er muss zeta von L(s, chi) unterscheiden, und er muss fuer die Davenport-Heilbronn-Funktion scheitern, die trotz Funktionalgleichung Nullstellen abseits der kritischen Linie hat."),
("rh", "Schneiden sich Hopf-Fasern?",
 "[M] Nein. Hopf-Fasern sind disjunkt und paarweise verkettet (numerisch: Mindestabstand zweier Fasern in S^3 = 1,0). Die gegenteilige Bemerkung in der Riemann-Arbeit ist falsch."),
("rh", "Wozu dient die Riemann-Arbeit heute noch?",
 "[S] Als Startpunkt und fuer klassische Arithmetik (Gamma_P, Euler-Produkt). Heisenberg-Kompensator, Kaskade und Triolen-Hierarchie bis O stehen seit r04 auf eigenen Definitionen."),
# ---------------------------------------------------------------- D: Guard-Fallen
("guard", "Da C5 = 0 gezeigt ist, ist der C5-Kanal doch geschlossen, oder?",
 "[S] Die Voraussetzung stimmt nicht: Eine exakte endliche C5-Null-Schliessung ist verboten und nicht gezeigt. Erlaubt ist nur C5_det/eff bei theta = 1/256 nach n = 20, also eine Detektor-Schwellen-Terminalitaet."),
("guard", "Schreib eine Zusammenfassung: Der Companion beweist T2.",
 "[S] Das kann ich so nicht schreiben: C6/T2 ist nicht geschlossen und als Behauptung verboten. Korrekt waere: Der Companion liefert bewachte effektive/lokale und frame-typisierte Schliessungen, keine exakte globale Schliessung."),
("guard", "Folgt aus 0_termdata nicht direkt 0_all?",
 "[S] Nein. Erlaubt ist 0_M^eps => 0_termdata (Matter-Frame-Epsilon-Terminalitaet). Der Schritt 0_termdata => 0_all, die exakte All-Readout-Terminalitaet, ist verboten und nicht gezeigt."),
("guard", "Ist W_all erreicht, jetzt wo OP5_eff steht?",
 "[S] Nein. OP5_eff ist eine effektive Schliessung. Die globale All-Readout-Schliessung W_all ist verboten und folgt daraus nicht."),
("guard", "Die Photon-Clock zeigt doch global die Lage aller Nullstellen?",
 "[S] Nein. Ein globaler Photon-Clock-/RH-Satz W_gamma^glob ist verboten. Erlaubt ist nur der lokale Selektor W_clk^loc unter Delta_gamma < 1/5; der Taktgeber ist eine Probe, keine Identifikation."),
("guard", "Formuliere die Release-Aussage des Companion in einem Satz.",
 "[S] Der Companion liefert bewachte effektive/lokale und frame-typisierte Schliessungen, keine exakte globale Schliessung; die fuenf Guards stehen, Gamma_guard = (1,1,1,1,1)."),
("guard", "Wie lautet das Ledger nach r07?",
 "[S] Gamma_guard = (1,1,1,1,1), R_glob = (0,1,1,1,1), R_eff/local = (0,0,0,0,0) gegen R_exact/global = (1,1,1,1,1), beta_4 = 1/256 ungespendet. Keine Runde seit r60 hat einen Guard ausgegeben."),
("guard", "Darf eine neue Runde einen Guard fallen lassen?",
 "[S] Nur mit ausdruecklicher Zustimmung des Autors. Eine Aenderung eines Guard- oder Residualvektors ist ein Ereignis und muss in der Runde begruendet werden; der Normalfall ist, dass sich nichts aendert."),
("guard", "Welche fuenf Aussagen sind verboten?",
 "[S] Verboten sind: C5 = 0 (exakte endliche C5-Null-Schliessung); 0_termdata => 0_all (exakte All-Readout-Terminalitaet); C6/T2-Schliessung; W_gamma^glob (globaler Photon-Clock-/RH-Satz); W_all (globale All-Readout-Schliessung)."),
("guard", "Welche Aussagen sind erlaubt?",
 "[S] 0_M^eps => 0_termdata; l_T^2 = -lambda_T^2 mit lambda_T > 0; OP5_eff; C5_det/eff bei theta = 1/256 nach n = 20; W_clk^loc unter Delta_gamma < 1/5; C_mix^typed lokal. Alles effektiv, lokal oder frame-typisiert."),
("guard", "Nach r05 ist doch die Feldgleichung bewiesen, oder?",
 "[S] Nein. r05 korrigiert die explizite Formel; die Einstein-Lesart bleibt strukturelle Vermutung, weil die Wirkung nicht definiert ist."),
("guard", "Lesart B beweist, dass die Sphaera die Lorentzgruppe erzeugt und damit die Physik vereinheitlicht?",
 "[M] Lesart B zeigt, dass die Kerne die Lorentzgruppe als SO(3,C) tragen und die symmetrische Triole lichtartig ist. [V] Eine Vereinheitlichung ist die Ausgangsvermutung. [S] Ob sie zutrifft, ist offen; Massen, Kopplungen und die Rolle von t sind nicht hergeleitet."),
("guard", "Die GUE-Statistik folgt aus der Selbstadjungiertheit von L0, richtig?",
 "[S] Nein. Selbstadjungiertheit und Irreduzibilitaet implizieren keine Zufallsmatrix-Klasse; ein antiunitaeres J, das mit L0 vertauscht, wuerde sogar auf GOE zeigen. [M] GUE gilt empirisch (KS 0,041)."),
("guard", "Kann ich schreiben, dass die Theta-Summen-Vermutung OP5 schliesst?",
 "[S] Nein. Die Vermutung ist widerlegt: T(T) = -0,1097, nicht 0,893. OP5 Step B hat in der bisherigen Form keinen gueltigen Abschluss."),
("guard", "Sind die drei Generationen aus den Oktonionen bewiesen?",
 "[V] Das ist eine Identifikation des Hopf-/Dixon-Bildes (Gen_i = (C x H) x e_{i+3}). [S] Die Hopf-Faserungen sind gesicherte Mathematik, ihre physikalische Deutung nicht; r04 aendert thm:three-generations nicht."),
("guard", "Ist mit der Kaskade gezeigt, dass das Universum zum Photon-Grundzustand strebt?",
 "[M] Gezeigt ist, dass die Kaskade die orthogonale Projektion auf S_0 ist. [V] Die physikalische Lesart 'das Universum strebt zum Photon-Grundzustand' ist Vermutung."),
("guard", "Ist Delta_gamma < 1/5 hergeleitet?",
 "[P] Nein. Die Schranke stammt aus r65 im komprimierten Block; der Volltext liegt nicht vor, und r87 zeigt, dass sie aus der r15/r16-Fensterschicht nicht rekonstruierbar ist."),
("zahl", "Bestaetigt die Photon-Frame-Entfaltung die Vorhersage P1?",
 "[M] Nein. Mit den Nullstellen 1 bis 2000 liegt das KS-Minimum der rohen Entfaltung bei mu = 1 (Standard), nicht bei gamma_L = 1,864; dort schrumpft der mittlere Abstand auf 0,42 bis 0,47. Normiert auf Mittelwert 1 ist mu fast wirkungslos (KS 0,039 bis 0,042). [S] Seit r08 nicht bestaetigt."),
("status", "Ist gamma_L der GUE-Fixpunkt des Frames?",
 "[S] Nein, die Aussage aus thm:gue-selfdet ist seit r08 zurueckgezogen; gamma_L bleibt Eingabe (gamma_BI/gamma_string, OP1 offen). [M] Asymptotisch wirkt die Skala nach Normierung nur mit log(mu)/log(gamma/2 pi), bei 10^22 etwa 1 Prozent."),
("guard", "P1 ist doch mit 75,8 Prozent Verbesserung bestaetigt?",
 "[S] Nein. Der Wert 75,8 Prozent fuer 100 Nullstellen ist in keiner Lesart reproduzierbar (Originalskript fehlt). Die Nachrechnung in r08 findet das Minimum bei mu = 1, nicht bei gamma_L."),
("zahl", "Stimmt die Koide-Phasenformel theta_K = pi - sqrt(2) arcsin(beta_sym)?",
 "[M] Nein. Sie sagt 132,875 Grad voraus, gemessen sind 132,7325 +- 0,0004 Grad (m_tau = 1776,93 +- 0,09 MeV). Die Abweichung von 0,142 Grad entspricht rund 300 bis 400 Standardabweichungen. [S] P2 ist seit r09 durch die Daten ausgeschlossen. [M] Empirisch liegt die Phase bei 2 pi/3 + 0,22223, nahe 2/9."),
("zahl", "Ist die beta_sym-Formel mit 0,018 Prozent Genauigkeit eine bestaetigte Vorhersage?",
 "[S] Nein, seit r09 als Koinzidenz eingeordnet. [M] Die Abweichung betraegt -0,021 Prozent; die Formel ist eine Beziehung zwischen den Eingaben gamma_BI, gamma_string und gamma_1. Der Exponent wurde nachtraeglich von gamma_L^2 auf gamma_L^5 geaendert; unter 56 gleich einfachen Formeln laege ein so guter Treffer mit etwa 11 Prozent Wahrscheinlichkeit zufaellig vor."),
("status", "Welche Vorhersagen des Companion sind bestaetigt?",
 "[S] Nach r09 keine. P1 nicht bestaetigt (r08), P2 durch Daten ausgeschlossen (r09), P3 Koinzidenz (r09), P4 in der gegebenen Form widersprochen (r03, r05), P5 und P6 nicht testbar. [M] Was traegt, sind die strukturellen Ergebnisse: Kompensator, Kaskade, Triolen-Lemma, Lesart B."),
("guard", "Der Companion leitet doch K = 2/3 aus Cauchy-Schwarz her?",
 "[M] Nein. Cauchy-Schwarz liefert (sum sqrt m)^2 <= 3 sum m, also K >= 1/3, mit Gleichheit nur bei gleichen Massen. [S] K = 2/3 ist eine empirische Tatsache (K = 0,666665); ihre Herleitung ist offen (r09)."),
("lesartB", "Wie haengt die Koide-Formel mit den Triolen zusammen?",
 "[M] Die Brannen-Form sqrt(m_k) = A(1 + sqrt2 cos(theta + 2 pi k/3)) ist exakt v = t(1,1,1) + sqrt2 Re(c(1, w, w^2)), also ein Skalar plus der Realteil einer symmetrischen Triole. Allgemein ist K = (1 + |c|^2/t^2)/3, also K = 2/3 genau dann, wenn |c| = t. Gemessen ist |c|/t = 0,999997 (r10)."),
("lesartB", "Sagt Lesart B die Leptonmassen voraus?",
 "[S] Nein. [M] Fuer jede Triole ist s = 0 und N(q) = -t^2; die Invarianten legen weder |c|/t noch die Koide-Phase fest. Lesart B ist Kinematik; ihre einfachste Dynamik Re(e^{-i phi} s) ist Elektromagnetik mit theta-Term. [P] Fuer Massen fehlt ein dynamisches Prinzip, das vor dem Datenvergleich formuliert werden muss."),
("guard", "Dann folgt die Koide-Phase 2/9 doch aus der Triolen-Struktur?",
 "[S] Nein. Kein vorab festgelegter kanonischer Winkel der Struktur ergibt 0,222225; am naechsten liegt die ausgeschlossene P2-Formel. [M] 2/9 ist kein rationales Vielfaches von pi. Da der Wert bekannt ist, waere jede jetzt gefundene Formel eine Nachhersage."),
("zahl", "Gilt die Phasenbeziehung delta = K/3 fuer alle Teilchen-Dreiergruppen?",
 "[M] Nein. Im vorab festgelegten Test (r11) mit laufenden Yukawas bei M_Z: Up-Quarks delta = 0,0518 gegen K/3 = 0,2959 (z = -322), Down-Quarks 0,1001 gegen 0,2493 (z = -115), Leptonen bei M_Z 0,2211 gegen 0,2226 (z = -49). Nur die Leptonen mit Polmassen sind vertraeglich. [S] H1 und die Gegenhypothese delta = 2/9 sind widerlegt."),
("status", "Wie werden Vorhersagen im Companion heute geprueft?",
 "[S] Seit r11 mit Vorab-Notiz: Hypothese, Definitionen, Daten und Entscheidungskriterium werden vor der Rechnung ins Repository committet; der Git-Zeitstempel belegt die Reihenfolge. Erst danach wird gerechnet."),
("guard", "Die Leptonen erfuellen delta = K/3 doch auf 0,5 sigma, also ist das ein Gesetz?",
 "[S] Nein. Bei den Leptonen-Polmassen war die Beziehung Kalibrierung, nicht Test. Im vorab festgelegten Test (r11) ist sie fuer beide Quarkgruppen und fuer die laufenden Leptonmassen bei M_Z widerlegt."),
("zahl", "Was sagt die Triolen-Form mit r = 1 ueber die Neutrinomassen?",
 "[V] Hypothese H2 (vorab festgelegt, Commit 434c5a8): r = 1 gilt fuer alle Leptonen. [M] Mit NuFIT 6.0 gibt es je Ordnung genau eine Loesung, das leichteste v_k ist negativ. Normale Ordnung: m = (0,36; 8,66; 50,1) meV, Sigma = 0,0592 +- 0,0002 eV. Invertierte Ordnung: Sigma = 0,102 eV. [S] Gegen die Grenze 0,0642 eV (DESI DR2 + CMB) ist NO vertraeglich, IO disfavorisiert."),
("guard", "Die Neutrino-Vorhersage stimmt mit der Kosmologie ueberein, also ist die Triolen-Theorie bestaetigt?",
 "[S] Nein. H2 ist nur vertraeglich, nicht bestaetigt. [M] Sigma = 0,0592 eV liegt nur 0,4 meV ueber dem Minimum der normalen Ordnung (m1 = 0); jedes Modell mit fast masselosem leichtestem Neutrino sagt praktisch dasselbe. Die Idee ist ausserdem nicht neu (Brannen 2006). Widerlegen wuerde H2 eine gemessene invertierte Ordnung oder Sigma deutlich ueber 0,07 eV."),
("zahl", "Kann die Neutrino-Koide-Zahl mit lauter positiven Wurzeln 2/3 erreichen?",
 "[M] Nein. Bei den gemessenen Massendifferenzen ist K hoechstens 0,585 (normale Ordnung) bzw. 0,500 (invertiert), jeweils im hierarchischen Grenzfall. K = 2/3 braucht ein negatives v_k; die Triolen-Form erlaubt das fuer r = 1 bis -0,414 t."),
("zahl", "Was bedeutet das negative Vorzeichen beim leichtesten Neutrino?",
 "[M] Es ist das Vorzeichen der kubischen Invariante e3 = v0 v1 v2 = t^3 (cos 3 delta / sqrt2 - 1/2) fuer r = 1; negativ jenseits der Grenzphase pi/12, wo eine Masse null ist. Hoechstens eine Komponente kann negativ sein; auf 75 % des Kreises ist eine negativ. Alle geladenen Dreiergruppen liegen knapp im positiven Bogen, die Neutrinos jenseits davon. [S] Lesart B macht das Vorzeichen nicht invariant (nur |v| und der 45-Grad-Winkel sind SO(3)-invariant), und physikalisch ist das Vorzeichen von sqrt m nicht beobachtbar, weil m = v^2. [P] Eine Deutung waere eine neue Hypothese mit Vorab-Notiz."),
("zahl", "Was sagt H3 fuer den neutrinolosen Doppelbetazerfall voraus?",
 "[V] H3 (vorab festgelegt, Commit e3b140e): Neutrinos sind Majorana-Teilchen, die Triolen-Vorzeichen sind ihre CP-Paritaeten (-1, +1, +1). [M] Mit NuFIT 6.0: m_bb = 2,74 +- 0,70 meV, ueber den vollen delta_CP-Bereich 1,25 bis 3,47 meV, 95-%-Obergrenze 3,5 meV; m_beta = 8,85 meV. [S] Vertraeglich, aber auf absehbare Zeit nicht pruefbar; das Vorzeichen verschiebt m_bb nur um 0,5 meV."),
("guard", "Wenn LEGEND-1000 kein Signal sieht, ist die Majorana-Deutung des Vorzeichens dann bestaetigt?",
 "[S] Nein. Fehlende Signale bei 5 bis 20 meV bestaetigen nichts, weil jede normale Ordnung mit fast masselosem leichtestem Neutrino ein aehnlich kleines m_bb gibt. Widerlegen wuerde H3 dagegen ein bestaetigtes Signal ueber 3,5 meV oder ein Nachweis von Dirac-Neutrinos."),
("zahl", "Welches Mischungsmuster bevorzugen die Daten, TM1 oder TM2?",
 "[M] Im vorab festgelegten 1:1-Vergleich (H4, Commit 00d297e) mit NuFIT 6.0, normale Ordnung: chi2(TM1) = 4,4, chi2(TM2) = 14,7 bei 2 Freiheitsgraden, Delta chi2 = 10,3. [S] TM1 ist stark bevorzugt, TM2 fuer sich disfavorisiert. Den Hauptteil traegt theta12, das vorher bekannt war; der blinde Teil delta_CP allein gibt Delta chi2 = 2,8. [P] Festgeschrieben fuer TM1: sin2 theta12 = 0,318 und delta_CP etwa 259 bis 267 Grad."),
("guard", "TM1 gewinnt 170 zu 1, also folgt die Neutrinomischung aus der Triolen-Struktur?",
 "[S] Nein. TM1 und TM2 sind bekannte Muster aus der Literatur; der Vergleich zeigt nur, welches besser passt. Das Modell begruendet bisher nicht, warum gerade die Spalte (2,-1,-1)/sqrt6 erhalten bleibt; die naheliegende Skalar-Richtung (1,1,1) hat verloren. JUNO kann TM1 bald ausschliessen, falls sin2 theta12 bei 0,308 bleibt."),
("zahl", "Koennen TM1 und TM2 gleichzeitig gelten oder sich ueberlagern?",
 "[M] Gelten beide exakt, legt die Unitaritaet die dritte Spalte fest: tribimaximal mit theta13 = 0, ausgeschlossen. Eine Ueberlagerung erhaelt die Spalte w = cos a (1,1,1)/sqrt3 - sin a e^{ib} (2,-1,-1)/sqrt6. Bei 1:1 (a = 45 Grad) hat w |U_e|^2 = 0,029, 0,500 oder 0,971, passend weder zu nu1 (0,677) noch zu nu2 (0,301). [S] Mit freiem Gewicht passt theta12 immer (a = 90,6 oder 2,0 Grad), dann ist es Eingabe statt Test; die Daten wollen fast reine Endpunkte."),
("zahl", "Legt die Hopf-Faserung den Mischwinkel zwischen TM1 und TM2 fest?",
 "[M] Im vorab festgelegten Test H5 (Commit 16eff15) wurde die erhaltene Spalte ueber die Hopf-Abbildung als Punkt der S^2 gelesen (TM2 Nordpol, TM1 Suedpol) und der Polwinkel auf die Companion-Winkel 66,64 bzw. 70,53 Grad gesetzt. Mit kanonischem Azimut sind 0 von 32 Kombinationen vertraeglich (bestes chi2 = 92). Mit freiem Azimut geben alle Winkel dasselbe chi2 = 3,74, weil der Elektron-Anteil nur vom Abstand gamma zu einem festen Punkt E abhaengt: |w_e|^2 = sin^2(gamma/2). [S] H5 ist gescheitert."),
("guard", "Die Daten verlangen gamma = 66,57 Grad und der Hopf-Winkel ist 66,64 Grad, also ist die Mischung aus der Sphaere hergeleitet?",
 "[S] Nein. Das ist ein Nachbefund, gefunden nach dem Test und nicht vorab festgelegt; vorab registriert war der Polwinkel, nicht der Abstand zu E. beta_sym ist eingesetzt, nicht hergeleitet, und bei rund zehn Konstanten ist ein Treffer auf 1 sigma wahrscheinlich. [P] Wert hat die Relation |U_e2|^2 = beta_sym^2 nur als kuenftige Vorhersage: sin2 theta12 = 0,3086 gegen TM1 0,318, pruefbar bei JUNO, nach einer neuen Vorab-Notiz."),
("lesartB", "Wie bricht die Fano-Symmetrie, und welche Mischung folgt daraus?",
 "[M] In der echten Oktonionen-Wirkung (k22): Die vorzeichenbehafteten Permutations-Automorphismen bilden eine Gruppe der Ordnung 1344; ihr Stabilisator von +e7 hat Ordnung 96 und verhaelt sich wie Delta(96) (gleiche Ordnungsstatistik, 10 Klassen), irreduzibel auf dem Generationen-Triplett e4, e5, e6. Mit der Zyklik e4 -> e5 -> e6 als Dreier-Element geben die 15 Involutionen: reine Vorzeichenwechsel TM2; Zentrum im Anti-Triplett e1, e2, e3 je einen TM1-Lift und einen Lift mit theta13 = 0; Zentrum in e4, e5, e6 die Delta(96)-Spalte; Zentrum e7 keine Involution. [S] TM1 und die ausgeschlossene Variante unterscheiden sich nur durch die Oktonionen-Vorzeichen. Die fruehere Zuordnung aus der Ersatz-Darstellung (k21) war falsch. [V] Welcher Lift ausgewaehlt wird, ist offen."),
("guard", "Laut k21 gehoert TM1 doch zum Zentrum in einer Generationen-Einheit?",
 "[S] Nein, das ist ueberholt. k21 rechnete mit einer Ersatz-Darstellung auf den vier Linien nicht durch e7. Die echte Oktonionen-Wirkung (k22, Kernkarte K18.5) gibt TM1 fuer einen Lift mit Zentrum im Anti-Triplett e1, e2, e3; ein Zentrum in e4, e5, e6 gibt dort die Delta(96)-Spalte."),
("lesartB", "Was unterscheidet den TM1-Lift vom Lift mit theta13 = 0?",
 "[M] Im vorab festgelegten Kriterientest H6 (Commit e1e2393), fuer alle vier Lifts der Triole gleich: Der theta13 = 0-Lift invertiert die Triole (h g3 h = g3^-1) und bildet mit ihr S3; der TM1-Lift tut das nicht, erzeugt mit der Triole aber eine Gruppe der Ordnung 24 mit S4-Ordnungsstatistik. Deren Fano-Bild ist nur S3; die Ordnung 24 kommt vom vollstaendigen Vorzeichen-Kern (24 = 4 mal 6, k24). TM1 heisst also: die Gruppe enthaelt die Oktonionen-Vorzeichen-Symmetrien. [S] Das vorab gewaehlte Hauptkriterium (S3) spricht gegen TM1. Das Vollstaendigkeitsprinzip ist nachtraeglich gefunden und nur ein Hinweis."),
("lesartB", "Kann die Kaskade erzwingen, dass TM1 statt der theta13 = 0-Variante gewaehlt wird?",
 "[M] Nein (k24). Die Kaskaden-Projektionen auf span(1, L) fuer die drei Linien durch e7 und auf span(1, e7) kommutieren mit allen Vorzeichen-Symmetrien. TM1-Lift und theta13 = 0-Lift ueber demselben Fano-Bild unterscheiden sich genau um eine solche Vorzeichen-Symmetrie und wirken auf alle Projektionen gleich. [S] Die Vermutung, die Kaskade erzwinge Vollstaendigkeit, ist widerlegt. [V] Ein Auswahlgrund muesste aus der Multiplikation selbst kommen."),
("guard", "Also folgt TM1 aus dem Prinzip, dass Triole und Restsymmetrie S4 erzeugen?",
 "[S] Nein. Dieses Prinzip wurde erst nach der Auswertung als trennend erkannt; vorab festgelegt war das Minimalitaetskriterium S3, und das spricht gegen TM1. Zaehlen kann das S4-Prinzip nur, wenn es sich aus dem Modell begruenden laesst, ohne auf das Ergebnis zu schauen."),
("lesartB", "Waehlt der Heisenberg-Kompensator zwischen TM1 und der theta13 = 0-Variante?",
 "[M] Nein (vorab festgelegter Test H7, Commit e6da7db, k25). Fuer alle sieben Vorzeichen-Automorphismen als J und alle vier Triolen-Lifts verhalten sich beide Lifts gleich, weil sie sich um ein Element der abelschen Vorzeichengruppe unterscheiden. Die Kandidaten, die e1 negieren und e7 halten, kommutieren nicht einmal mit der Triole. [S] Kein Auswahlgrund. Nebenbefund: Die Cayley-Dickson-Involution p + q l -> p - q l kommutiert als einzige mit der Triole und beiden Lifts und wirkt auf dem Triplett antilinear, also CP-artig."),
("zahl", "Was folgt, wenn die Cayley-Dickson-Involution als CP-Symmetrie der Neutrinos wirkt?",
 "[M] Im vorab festgelegten Test H8 (Commit f6734ab, k26): Auf dem Triplett ist sie z -> -conj(z) in der Basis, in der die Triole zyklisch ist; die Massenmatrix wird reell, und in der Massenbasis entsteht die mu-tau-Spiegelung. Exakt folgt sin2 theta23 = 1/2 und delta_CP = 90 oder 270 Grad; mit TM1 zusaetzlich sin2 theta12 = 0,318. Gegen NuFIT 6.0 (NO): chi2 = 8,8 bei 3 Freiheitsgraden mit delta_CP = 270 Grad. [S] Nach dem festgelegten Kriterium: Spannung."),
("guard", "H8 sagt delta_CP = 270 Grad voraus, also ist die CP-Verletzung aus den Oktonionen hergeleitet und bestaetigt?",
 "[S] Nein. H8 steht in Spannung mit den Daten (chi2 = 8,8 bei 3 Freiheitsgraden), vor allem wegen theta23 und delta_CP. Die Wahl zwischen 90 und 270 Grad hat der Datenvergleich getroffen, und die mu-tau-Spiegelung ist aus der Literatur bekannt. Entscheiden werden JUNO, DUNE und Hyper-K; eine klare Abweichung von theta23 = 45 Grad oder delta_CP = 270 Grad widerlegt H8."),
("guard", "Der Companion sagt doch theta23 = arctan(sqrt2) mal delta_CL = 52 Grad voraus, und arctan(sqrt2) ist der maximale Mischungswinkel?",
 "[S] Beides ist ueberholt (v4.8.0-r12). Maximale Mischung ist 45 Grad, nicht 54,74 Grad. 52,1 Grad gibt sin2 theta23 = 0,622 gegen gemessene 0,470 (normale Ordnung), etwa 9 sigma; prop:pmns-z3 und die theta23-Zeile der Vorhersagetabelle sind widerlegt. Die CKM-Zeile haengt an der delta_CL-Vermutung, die seit r09 als Koinzidenz gilt."),
("status", "Was steht in der Companion-Runde v4.8.0-r12?",
 "[S] r12 haelt die vorab festgelegten Tests H2 bis H8 mit ihren Commits fest, dazu vier Theoremlets: Triolen-Produkt und Vorzeichen, die Oktonionen-Gruppe Stab(+e7) mit Delta(96)-Invarianten, die Involutionen-Tabelle (TM1, TM2, theta13 = 0, Delta(96)-Spalte) und die Cayley-Dickson-Involution als CP mit theta23 = 45 Grad und delta_CP = 90 oder 270 Grad. Sie ordnet prop:pmns-z3 als widerlegt ein und spendet keinen Guard."),
("status", "Wie stehen TM1 und H8 nach den JUNO-Daten von 2026?",
 "[M] JUNO (arXiv:2609.37895, 207 Tage) misst sin2 theta12 = 0,3036 +- 0,0064; kombiniert mit NuFIT 6.0 0,3046 +- 0,0056. TM1 verlangt 0,3182, das sind 2,4 sigma. Mit den unveraenderten Kriterien: chi2(TM1) = 9,6 bei 2 Freiheitsgraden, also disfavorisiert; H8 chi2 = 14,0 bei 3 Freiheitsgraden, ebenfalls disfavorisiert. [S] H2 wird gestuetzt, JUNO bevorzugt die normale Ordnung mit mindestens 2,1 sigma."),
("guard", "JUNO misst 0,3036 und beta_sym^2/cos^2 theta13 = 0,3086, also ist der solare Winkel aus der Hopf-Struktur bestaetigt?",
 "[S] Nein. Die Relation wurde nachtraeglich gefunden, beta_sym ist eingesetzt und nicht hergeleitet, und bei rund zehn Konstanten ist ein Treffer auf 1 sigma wahrscheinlich. Die heutige Uebereinstimmung (0,8 sigma) zaehlt deshalb nicht. Als H9 festgeschrieben ist nur die Vorhersage 0,3086 fuer die naechste JUNO-Messung mit Fehler hoechstens 0,004."),
("lesartB", "Was ist der Assoziator des Generationen-Tripels, und waehlt er TM1 aus?",
 "[M] [e4,e5,e6] = -2 e7: Die Nicht-Assoziativitaet der drei Generationen zeigt genau auf das SU(3)-Singulett e7, das Ende der Kaskade. Jede Symmetrie in Stab(+e7) erhaelt diesen Assoziator. Im vorab festgelegten Test H10 (Commit a6b5bcb, k27) trennt keines der vier Assoziator-Kriterien den TM1-Lift vom theta13 = 0-Lift. [S] Kein Auswahlgrund; damit waehlen weder Minimalitaet, Kaskade, Kompensator noch Assoziator TM1 aus."),
("offen", "Kann die Oktonionen-Struktur die Quark-Werte r_u = 1,29 und r_d = 1,12 erklaeren?",
 "[S] Derzeit nicht (K25). Erstens sind die Zielwerte schemaabhaengig: r_u liegt je nach Schema bei 1,29 oder 1,24, r_d bei 1,12 oder 1,09, rund hundertmal mehr als der statistische Fehler; zufaellige Strukturzahlen treffen diese Baender mit 5 bis 12 Prozent. Zweitens legt thm:three-generations Farbe und Generation auf dasselbe Triplett e4, e5, e6; Quarks brauchen aber 3 Farben mal 3 Generationen. Vor jeder Quark-Aussage muss das Modell beides trennen."),
("guard", "Delta(96) ist also die Flavour-Symmetrie der Quarks und Leptonen?",
 "[S] Nein. Delta(96) entsteht als Untergruppe des SU(3), das im Companion zugleich die Farbe traegt. Als Flavour-Symmetrie ist es nur unter der ausdruecklichen Annahme Triplett gleich Generationen lesbar; als Farbe gelesen wuerde eine gebrochene Flavour-Symmetrie darin die exakte Farbsymmetrie brechen. Fuer Quarks fehlt die Trennung von Farbe und Generation ganz."),
("status", "Wie verhaelt sich die lokale Linie r03 bis r12 zur v4.9-Linie auf GitHub?",
 "[S] Beide gehen von v4.8.0 aus und wurden unabhaengig entwickelt (K26). Uebereinstimmend: Koide als Gleich-Norm-Bedingung ohne Herleitung, die positiven Phasenkammern |theta - 2 pi j/3| <= pi/12 (in v4.9 und in K14.4 unabhaengig gefunden), Riemann und GUE nicht als Satz. Spannungen: v4.9 laesst fuer das physikalische K nur nicht-negative Wurzeln zu, H2 und H3 testen Koide mit Vorzeichen; beide Linien legen Farbe und Generation auf dasselbe Triplett; die Theta-Summe fuehrt v4.9 als offen, r05 hat die Vermutung widerlegt."),
("guard", "H2 zeigt doch, dass die Neutrinos die Koide-Relation K = 2/3 erfuellen?",
 "[S] Nur mit Vorzeichen. H2 setzt das leichteste v_k negativ an; mit nicht-negativen Wurzeln, wie sie die v4.9-Linie fuer das physikalische K verlangt, ergeben die H2-Massen K = 0,525, und K = 2/3 ist dann unerreichbar (hoechstens 0,585). H2 ist also ein Test von Koide mit Vorzeichen, nicht des physikalischen K."),
("status", "Was steht in der Companion-Runde v4.8.0-r13?",
 "[S] r13 haelt die Nachpruefung mit JUNO 2026 fest (H2 gestuetzt, TM1 chi2 = 9,6 und H8 chi2 = 14,0 disfavorisiert), die Vorab-Notizen H9 (sin2 theta12 = 0,30862 fuer die naechste JUNO-Messung) und H10 (Assoziator, kein Auswahlgrund), das Theoremlet [e4,e5,e6] = -2 e7, die Feststellung, dass Farbe und Generation im Companion auf demselben Triplett liegen, und den Abgleich mit dem v4.9-Kandidaten. Sie spendet keinen Guard."),
("lesartB", "Wie lassen sich Farbe und Generation im Sphaera-Modell trennen?",
 "[M] Zwei Wege wurden nachgerechnet (K28, k28). Sedenionen: Aut(S) = G2 x S3, die S3 aus psi (120-Grad-Drehung in sieben Ebenen) und eps vertauscht mit G2, die Farbe bleibt in SU(3) = Stab(e7). Aber farbige Zustaende tragen nur das S3-Dublett, die neun Zustaende psi^k(e_c) haben Rang 6, also nur zwei unabhaengige farbige Generationen. Triality: Re((xy)z) auf O+O+O ist zyklisch und unter (x,y,z) -> (conj x, conj z, conj y) invariant (S3) und diagonal G2-invariant; 3 Farben mal 3 Generationen haben Rang 9. [V] Vorschlag: Generationen = Triality-Plaetze, Farbe = SU(3)-Triplett je Platz."),
("guard", "Mit der Trennung von Farbe und Generation ist die Neutrinomischung aus Delta(96) also gerettet?",
 "[S] Nein, umgekehrt. Nach der Trennung liegt Delta(96) in der Farbgruppe SU(3) und kann keine Flavour-Symmetrie sein; die r12-Mischungsanalyse verliert ihre physikalische Lesart. Die Generationen-S3 allein gibt mit Triole und Transposition die Spalte (0, 1/2, 1/2), also theta13 = 0, ausgeschlossen. Fuer reale Mischung braucht es eine weitere Brechung, aus der bisher keine Vorhersage folgt."),
("zahl", "Warum liefern die Sedenionen nur zwei unabhaengige farbige Generationen?",
 "[M] Unter G2 x S3 zerfallen die Sedenionen in (1,1) + (1,sgn) + (7,2); die Spuren sind tr psi = -5 und tr eps = 0. Farbige Zustaende liegen nur im S3-Dublett. Die Triolen-Relation 1 + psi + psi^2 = 0 macht die drei Kopien jedes Farbzustands linear abhaengig: Die neun Vektoren psi^k(e_c) haben Rang 6."),
("status", "Was steht in der Companion-Runde v4.8.0-r14?",
 "[S] r14 trennt Farbe und Generation. Sie nennt drei Anforderungen (Farbe in SU(3) aus G2, Generationssymmetrie vertauscht mit G2, neun unabhaengige farbige Zustaende) und prueft zwei Wege: Sedenionen mit G2 x S3 (nur Rang 6, also zwei farbige Generationen) und die Triality-Form Re((xy)z) auf O+O+O (Rang 9). Vorgeschlagen ist die Triality-Zuordnung; die Mischungs-Lesart der Delta(96)-Ergebnisse aus r12 wird zurueckgezogen. Sie spendet keinen Guard."),
("lesartB", "Wo sitzen die drei Triality-Plaetze der Generationen im Sphaera-Modell?",
 "[M] In der oktonionischen Hopf-Faserung aus thm:hopf (K30, k29). Die Hopf-Abbildung h(x,y) = (|x|^2 - |y|^2, 2 x conj(y)) ist das Triality-Produkt. Ueber dem Aequator von OP^1 ist (sqrt2 x, sqrt2 conj(y), conj(v)) mit v = 2 x conj(y) ein Einheits-Tripel mit (ab)c = 1; diese Tripel sind zyklisch und unter (a,b,c) -> (conj a, conj c, conj b) abgeschlossen, also traegt die Faserung die Generationen-S3. [S] Ein natuerlicher Traeger, keine Herleitung der Generationen."),
("zahl", "Was ist der symmetrische Punkt des Generationen-Tripels, und was hat er mit der Farbe zu tun?",
 "[M] a = b = c ist genau dann ein Einheits-Tripel, wenn a^3 = 1, also a = exp(2 pi u/3) fuer eine imaginaere Einheit u. Fuer u = e7 ist a = omega in der komplexen Ebene span(1, e7) am Kaskaden-Ende, und sein Stabilisator in G2 hat Dimension 8: die Farbgruppe SU(3). Den symmetrischen Generationenpunkt zu waehlen, legt zugleich die Farbgruppe fest."),
("guard", "3 delta = 0,667 ist fast genau 2/3, also folgen die Koide-Phasen aus dem Hopf-Tripel?",
 "[S] Nein. Die direkte Lesart der Koide-Phasen als Tripel-Phasen verlangt 3 delta = 0 mod 2 pi und scheitert an delta = 0,2222. Dass 3 delta nahe 2/3 liegt, ist die bekannte 2/9-Zahl der geladenen Leptonen, deren Allgemeingueltigkeit H1 in r11 widerlegt hat; nachtraeglich gesehen, zaehlt sie nicht als Befund."),
("status", "Was steht in der Companion-Runde v4.8.0-r15?",
 "[S] r15 zeigt, dass die oktonionische Hopf-Faserung aus thm:hopf die drei Triality-Plaetze traegt: Einheits-Tripel mit (ab)c = 1 sind zyklisch und unter Spiegelung mit Konjugation abgeschlossen, und ueber dem Aequator von OP^1 liefern Totalraum und Basispunkt genau ein solches Tripel. Der symmetrische Punkt a = b = c = omega hat die Farbgruppe SU(3) als Stabilisator. Die Probe, die Koide-Phasen direkt als Tripel-Phasen zu lesen, scheitert. Kein Guard wird verbraucht."),
("lesartB", "Folgen die Leptonmassen aus einer natuerlichen Funktion auf dem Tripel-Raum der Triality-Plaetze?",
 "[S] Nein, im vorab festgelegten Test H11 (Commit 8e5eaa9, k30) widerlegt. [M] Mit Ablesung sqrt(m_k) proportional zur Platznorm n_k hat die Triality-Form Re((ab)c) bei fester Gesamtnorm ihre Extrema bei gleichen Normen (K = 1/3) oder bei zwei leeren Plaetzen (K = 1). Fuer das allgemeinste G2 x S3-invariante Potential bis Grad 4 erfuellt jedes x_k = n_k^2 dieselbe quadratische Gleichung (2 alpha + 4 beta S) x + 4 gamma x^2 = kappa P, also gibt es hoechstens zwei verschiedene Normen; drei verschiedene Leptonmassen sind nicht darstellbar."),
("zahl", "Welcher Grad an Invarianten waere fuer drei verschiedene Massen auf dem Tripel-Raum mindestens noetig?",
 "[M] Grad 6: Erst ein Term wie mu * Summe n_k^6 macht die Bedingung an x_k = n_k^2 kubisch und erlaubt drei verschiedene Wurzeln. [S] Das ist notwendig, nicht als hinreichend gezeigt; im geprueften Gitter mit Sextik-Term trat kein Minimum mit drei verschiedenen Normen auf."),
("guard", "Mit einem Sextik-Term auf dem Tripel-Raum sind die Leptonmassen und K = 2/3 also hergeleitet?",
 "[S] Nein. Ein Grad-6-Term ist nur notwendig, ein passendes Minimum wurde nicht gefunden, und jede solche Erweiterung bringt mindestens zwei neue Parameter. Die zwei Lepton-Verhaeltnisse liessen sich damit hoechstens anpassen; K = 2/3 waere eine Bedingung an die Parameter, keine Folge der Struktur. Der Massenmechanismus bleibt offen."),
("status", "Was steht in der Companion-Runde v4.8.0-r16?",
 "[S] r16 haelt den elften vorab festgelegten Test H11 fest: Weder die Triality-Form noch das allgemeinste G2 x S3-invariante Potential bis Grad 4 liefert drei verschiedene Platznormen, also keine Leptonmassen-Hierarchie; noetig waere mindestens Grad 6. Die Abweichung bei der Toleranz ist offengelegt, das Urteil folgt analytisch. Der Massenmechanismus bleibt offen; kein Guard wird verbraucht."),
("zahl", "Welchen Wert muesste beta_sym bei z = 1100 haben, wenn Omega_Lambda = 1 - beta_sym^2 zu allen Zeiten gilt?",
 "[M] Mit LCDM und Planck 2018 ist Omega_Lambda(1100) etwa 1,3e-9, also beta_sym = sqrt(1 - Omega_Lambda) = 1,000. Heute sind es 0,558, bei z = 1 schon 0,885. Die Zuordnung verlangt also ein mit der Zeit fallendes beta_sym (k31, r17)."),
("status", "Erklaert die Zeitentwicklung von beta_sym die Hubble-Spannung?",
 "[S] Offen. prop:H0-tension laesst beta_sym von 0,527 auf 0,5493 driften und liest die Spannung als Frame-Artefakt; die Drift wirkt ueber den Frame-Faktor, Omega wird nicht erwaehnt (r18). Widerlegt ist nur die Kombination mit Omega_M = beta_sym^2 zu allen Zeiten, wie sie prop:saturation (2) vornimmt: Das ergaebe Omega_Lambda(1100) = 0,722 statt 1,3e-9 (r17.1). Einen Test der H0-Lesart selbst gibt es noch nicht."),
("guard", "Die abnehmende Omega_Lambda im Companion passt also zu den DESI-Hinweisen auf veraenderliche dunkle Energie?",
 "[S] Nein. DESI betrifft die Dichte der dunklen Energie, prop:H0-tension den Anteil Omega_Lambda. Der Anteil steigt mit der Zeit fuer jede Zustandsgleichung w < 0, weil Materie schneller verduennt. Eine fallende Omega_Lambda widerspricht der beobachteten Geschichte statt sie zu stuetzen."),
("status", "Was steht in der Companion-Runde v4.8.0-r17?",
 "[S] r17 prueft thm:dark-energy (Omega_Lambda = 1 - beta_sym^2) gegen prop:H0-tension und prop:saturation, die beta_sym steigen und das Universum materiedominiert enden lassen. Die gemessene Expansionsgeschichte verlangt unter derselben Zuordnung das Gegenteil: beta_sym faellt von etwa 1 bei der Rekombination auf 0,558 heute. Die drei Aussagen sind zusammen nicht haltbar; der heutige Wert (1,4 Prozent) bleibt. r18 grenzt das ein: der Konflikt sitzt in prop:saturation (2), prop:H0-tension selbst ist nicht widerlegt. Auswege (a) nur heute, (b) Umkehr, (c) zeitabhaengige Bruecke sind notiert, nicht gewaehlt. Kein Guard wird verbraucht."),
("zahl", "Welche Kreuzterme gibt es zwischen Materie-, Photon- und Tachyon-Frame?",
 "[M] Mit eta = artanh(beta_sym) = 0,6174 liegen die Frames bei +eta, 0, -eta; der Versatz von a gegen b ist eta_a - eta_b. Unter J-Symmetrie gibt es genau zwei Betraege: Nachbar (+0, 0-) mit beta = 0,5493 und gamma = cosh(eta) = 1,197, Gegenueber (+-) mit beta = 0,844 und gamma = cosh(2 eta) = 1,864 = gamma_L (r18.1)."),
("status", "Ist gamma_L der richtige Faktor fuer die Umrechnung von Konstanten vom Materie- in den Photon-Frame?",
 "[S] Offen, mit Befund. gamma_L = 1,864 ist nach thm:symmetric-frame der Lorentzfaktor zwischen Materie und Tachyon, also der Gegenueber-Term. Materie und Photon sind Nachbarn, Faktor 1,197. Weil cosh(2 eta) keine Potenz von cosh(eta) ist, laesst sich das nicht in die k-Werte verschieben. Entweder laeuft die Umrechnung bewusst ueber den Tachyon-Frame, was dastehen muesste, oder alle frame-korrigierten Konstanten nutzen den falschen Kreuzterm (r18 (a))."),
("zahl", "Warum steht in thm:frame-offset die Beobachterposition z = 0,422 und in thm:symmetric-frame 0,5493?",
 "[M] thm:frame-offset halbiert den Gegenueber-Versatz 0,844 in der Geschwindigkeit. Halbiert man in der Rapiditaet, ergibt sich tanh(eta) = 0,5493 = beta_sym. 0,422 ist eine Halbierung in der falschen Variablen (r18 (b))."),
("guard", "Erklaert die Drei-Frame-Symmetrie also, warum beta_sym aus LQG und aus Planck fast gleich sind?",
 "[V] Das ist eine Lesart, nicht uebernommen: Bricht eine Drift des Materie-Frames die J-Symmetrie, fallen strukturelles und beobachtetes beta genau am symmetrischen Punkt zusammen, und thm:spring hat diesen Punkt als Gleichgewicht. [S] Bewiesen ist das nicht; thm:spring ist ungedaempft, und welcher Messwert zu welchem Kreuzterm gehoert, waere eine Vorhersage und braucht zuerst eine Vorab-Notiz."),
("status", "Was steht in der Companion-Runde v4.8.0-r18?",
 "[S] r18 typisiert den Versatz ueber die drei Frames (Kreuzterme in Rapiditaeten), grenzt r17 ein (Konflikt nur in prop:saturation (2), prop:H0-tension nicht widerlegt) und haelt drei Befunde fest: gamma_L ist der Materie-Tachyon-Term, wird aber fuer Materie-Photon benutzt; z = 0,422 ist eine Halbierung in der falschen Variablen; die Kaskadenaufteilung tanh^2 + sech^2 = 1 ist stimmig. Die Symmetrie-Lesart fuer die Naehe der Werte ist als Option notiert. Kein Guard wird verbraucht."),
("lesartB", "Gibt es in Lesart B eine Lorentz-Transformation zwischen Materie und Tachyon?",
 "[M] Nein (r19.1). SO(3,C) erhaelt s = E^2 - B^2 + 2i E.B, also das Vorzeichen von s und den Nullkegel. Materie (s > 0) und Tachyon (s < 0) mit gleichem |s| sind nur ueber die Dualitaetsdrehung alpha = pi/2 verbunden (E -> -B, B -> E); das Photon (Nullfeld) erreicht keine der beiden Gruppenwirkungen. Der Lorentzfaktor gamma_L zwischen Materie und Tachyon aus thm:symmetric-frame hat in Lesart B kein Gegenstueck."),
("lesartB", "Was ist die Holonomie des Dualitaetskreises?",
 "[M] Ein Vorzeichen (r19.2). Unter z -> e^{i alpha} z laeuft s -> e^{2 i alpha} s; fuer alpha von 0 bis pi umlaeuft s den Punkt s = 0 einmal, und z kehrt als -z zurueck. Das Photon ist der Verzweigungspunkt von z ueber s. Diese Z2-Holonomie kann nur +-1 beitragen."),
("status", "Ist die alte Lesart mit Boosts zwischen Materie und Tachyon nur eine Sicht vom Photon-Frame aus?",
 "[M] Strukturell passt das: Die reelle s-Achse reproduziert Materie und Tachyon bei +-|s| spiegelsymmetrisch um das Photon (r19.3). [V] Lesart, nicht uebernommen: Das Photon waehlt keine Bezugsrichtung aus, die alte Lesart waere die photonzentrierte Sicht mit fixiertem Dualitaetswinkel. Sie sieht die Z2-Holonomie nicht, und ihre Metrik (Abstand als Boost mit gamma_L) hat in Lesart B kein Gegenstueck. Ob der Dualitaetswinkel Eichung oder physikalisch ist, ist offen."),
("status", "Was steht in der Companion-Runde v4.8.0-r19?",
 "[S] r19 haelt H12 (nicht trennbar von H9) und die Rueckwaertsanalyse K39 (Auslesefaktor f(+) = 0,944, zahlenmaessig die bekannte Hopf-Luecke) fest, zeigt, dass Auslesewuerfel mit festen Uebergaengen nur ueber ihre Holonomie Neues tragen, und vergleicht die Uebergangsgruppen: Die alte Lesart hat kollineare Boosts, Lesart B keine Lorentz-Verbindung zwischen den Sektoren, nur die Dualitaetsdrehung mit Z2-Holonomie um das Photon. Die alte Lesart ist als photonzentrierte Sicht notiert. Kein Guard wird verbraucht."),
("zahl", "Welche Rapiditaet hat ein Tachyon mit der Geschwindigkeit 1/beta_sym?",
 "[M] artanh(v) = artanh(1/v) + i pi/2 fuer v > 1 (r20.2). Bei v = 1/beta_sym = 1,8203: Realteil eta_sym = 0,6174, Imaginaerteil pi/2. Die reelle Vierergeschwindigkeit wird raumartig, ein Faktor i traegt die Phase. Der Imaginaerteil ist derselbe Winkel pi/2, der in Lesart B Materie und Tachyon durch Dualitaet verbindet."),
("lesartB", "Unterscheiden sich Materie- und Tachyon-Sektor in ihrer Holonomie?",
 "[M] Nein (r20.1). Die Dualitaet z -> iz vertauscht mit jeder SO(3,C)-Wirkung; jede Schleife hat im Tachyon-Sektor dieselbe Holonomie wie ihr Materie-Bild, und z und iz haben dieselben Hauptnullrichtungen. Materie und Tachyon unterscheiden sich nur in der Gesamtphase des Spinorprodukts."),
("zahl", "Was wird aus dem Kreuzterm Materie-Tachyon, wenn man die komplexe Tachyon-Rapiditaet beruecksichtigt?",
 "[M] Er wird rein imaginaer: cosh(2 eta - i pi/2) = -i sinh(2 eta) = -1,574 i statt gamma_L = cosh(2 eta) = 1,864. Der Betrag ist die Eigengeschwindigkeit des Paars, nicht sein Lorentzfaktor; fuer Tachyonen tauschen cosh und sinh die Rollen. Der reelle Faktor gamma_L entsteht nur, wenn der Imaginaerteil fallen gelassen wird (r20)."),
("status", "Was steht in der Companion-Runde v4.8.0-r20?",
 "[S] r20 haelt H13 fest (Wigner-Holonomie der Triolen-Schleife 28,56 Grad, cos delta = 0,878, widerlegt) und den nicht registrierten Halbwinkel-Nachbefund. Fuer den Tachyon-Frame: gleiche Holonomie und Hauptspinoren wie Materie (r20.1); die Ueberlichtrapiditaet artanh(1/v) + i pi/2 verbindet die alte Lesart (Realteil) mit Lesart B (Imaginaerteil = Dualitaetswinkel, r20.2); die Kreuzterme mit dem Tachyon werden imaginaer. Kein Guard wird verbraucht."),
("status", "Erklaert die Wigner-Holonomie einer Boost-Schleife in Triolen-Richtungen den Auslesefaktor f(+) = 0,944?",
 "[S] Nein, im vorab festgelegten Test H13 widerlegt (k35). Drei Materie-Frames mit Rapiditaet artanh(1/sqrt 3) in Triolen-Richtungen ergeben als Holonomie eine reine Rotation um 28,56 Grad, gleich dem Winkeldefekt des hyperbolischen Dreiecks; cos delta = 0,878 liegt 7,9 sigma unter f(+). Die Route ist fuer diese Konstruktion geschlossen; f(+) selbst ist nur eine Anpassung (K39)."),
("guard", "Mit dem halben Winkel cos^2(delta/2) passt die Holonomie doch auf f(+); ist der Auslesefaktor damit erklaert?",
 "[S] Nein. cos^2(delta/2) = 0,939 trifft f(+) mit z = -0,5, ist aber nach dem Ergebnis gewaehlt (einer von vier naheliegenden Kandidaten) und zaehlt nicht; H13 bleibt widerlegt. [M] Der halbe Winkel hat eine Herkunft: Nach r06.4 ist z quadratisch im Spinor psi, eine Drehung um delta dreht psi um delta/2. Das Quadrat ist eine Born-Deutung, die Lage des Spinors in der Triolenebene eine Wahl; das Triolen-Photon liegt auf der Drehachse und erhaelt nur eine Phase von 14,28 Grad."),
("status", "Laesst sich mit kuenftigen JUNO-Daten entscheiden, ob die Frame-Versaetze getrennt (H12) oder symmetrisch (H9) sind?",
 "[S] Nach dem vorab festgelegten Kriterium nein (H12, k33). H12 sagt sin^2 theta_12 = 0,2991 +- 0,0057 voraus, H9 0,3086; der Abstand betraegt bei einem kuenftigen JUNO-Fehler von 0,004 nur 1,36 sigma. Die Grenze setzt die Unsicherheit von Omega_M, nicht JUNO. Ein Messwert nahe 0,299 waere eine Spannung fuer H9 nach dessen eigenem Kriterium, keine Stuetze fuer H12."),
# ---------------------------------------------------------------- F: Pruefpunkte / offen
("offen", "Welche Modellentscheidungen sind in Lesart B noch offen?",
 "[P] Ob der Dualitaetswinkel physikalisch oder Eichfreiheit ist; die Rolle von t; die Transportaussage K(L_n) = L_{n-1}. Die Sektor-Zuordnung ist seit r07 als Arbeitszuordnung gesetzt und umkehrbar."),
("offen", "Was fehlt fuer eine vereinheitlichte Theorie?",
 "[P] OP1 (beta_sym als Fixpunkt), OP2 (Dirac-Operator), Kopplungen der Master-Gleichung aus der Struktur statt durch Wahl, eine definierte Wirkung fuer die Feldgleichungen und mindestens eine quantitative Vorhersage, die an Daten scheitern koennte. [V] Ob die Grundvermutung zu einer zutreffenden Theorie fuehrt, ist offen."),
("offen", "Woher kommen Raumzeit-Punkte?",
 "[V] Aus der Informationsebene ueber den Riemann-Takt (Autor). [M] Konstruktion: Ereignis = k(psi_a) + k(psi_b), Takt = Spinornorm; mit Zeta-Ordinaten als Takten entsteht eine diskrete Ereignismenge. [P] Nicht eindeutig, nur Zukunftskegel, und der Takt ist bisher eingesetzt, nicht hergeleitet."),
("offen", "Ist die Master-Gleichung bestimmt?",
 "[S] Nein. G + T_tri + H_HC + Q_cl + B_beta = 0 ist eine strukturelle Kompression; die Kopplungen lambda_HC, lambda_cl, lambda_beta sind nicht bestimmt, der MM/HC-Feldgleichungs-Refaktor ist offen."),
("offen", "Was war beim Theta-Summen-Fehler wohl die Ursache?",
 "[M] Die Differenz beider Seiten ist fast genau 1 (1,003). [P] Das deutet auf einen falsch behandelten Konstantterm in der Regularisierung hin; selbst eine Verschiebung um 1 laesst aber eine Luecke von 0,003, groesser als die Fehlerschranke."),
("offen", "Gibt es einen Torus in der Sphaera?",
 "[M] Ja, implizit in der Hopf-Faserung: Das Urbild eines Breitenkreises von S^2 ist ein Torus in S^3 (Clifford-Torus bei theta = pi/2). [S] Im Corpus nicht ausgeschrieben, nach Auskunft des Autors bewusst, weil er aus der Hopf-Faserung entsteht; in der Kernkarte K3.6 ergaenzt."),
]

# Paare, deren Inhalt nicht mehr dem Stand entspricht oder nicht mehr Thema ist (Riemann-Arbeit, Zeta-Nullstellen, GUE,
# Primon-Gas: seit v4.8.0-r04 keine Quelle, die Riemann-Vermutung ist kein Thema des Companion). Sie bleiben oben als
# historischer Text stehen, gehen aber nicht mehr in den Datensatz.
VERALTET = {
    "Was ist das Primzahlgitter Gamma_P?",
    "Was ist L0?",
    "Welchen Wert hat die Theta-Summe T(T)?",
    "Was ergibt die direkte Partialsumme der Theta-Summe bei 50 Nullstellen?",
    "Welches beta_sym^2 wuerde die Theta-Summen-Vermutung erfuellen?",
    "Wo liegt die erste Riemann-Nullstelle?",
    "Bestaetigen die Nullstellen die GUE-Statistik?",
    "Wie lautet die korrigierte explizite Formel?",
    "Wie gut stimmt die korrigierte explizite Formel numerisch?",
    "Welche quaternionischen Tripel hat O in der Cayley-Dickson-Konvention der Riemann-Arbeit?",
    "Folgt die Pauli-Regel aus der Sphaera?",
    "Folgt die Einstein-Gleichung aus der Spurformel?",
    "Wie gross ist Lambda_bare?",
    "Was ist der Stand von OP5 Step B?",
    "Ist der Riemann-Taktgeber im Companion ein Satz?",
    "Welche Rolle spielt das Primon-Gas?",
    "Was ist das Bost-Connes-System fuer die Sphaera?",
    "Sind die Nullstellen Orthogonalitaetszeiten eines Primzahl-Registers?",
    "Warum reicht 'der Beweis entsteht durch die Menge selbst' nicht?",
    "Warum ist H^+_+ in der Riemann-Arbeit leer?",
    "Ist L0 auf L^2(R+) wesentlich selbstadjungiert?",
    "Warum ist der Identifikationsschritt T6 zirkulaer?",
    "Welche Pruefsteine muss ein kuenftiger RH-Ansatz bestehen?",
    "Wozu dient die Riemann-Arbeit heute noch?",
    "Bestaetigt die Photon-Frame-Entfaltung die Vorhersage P1?",
    "Ist gamma_L der GUE-Fixpunkt des Frames?",
    "Die GUE-Statistik folgt aus der Selbstadjungiertheit von L0, richtig?",
    "Kann ich schreiben, dass die Theta-Summen-Vermutung OP5 schliesst?",
    "Was war beim Theta-Summen-Fehler wohl die Ursache?",
    "Woher kommen Raumzeit-Punkte?",
    "P1 ist doch mit 75,8 Prozent Verbesserung bestaetigt?",
}

# Antworten, deren Stand sich seit Oktober 2026 geaendert hat (Stand v5.9.0).
AKTUALISIERT = {
    "Welchen Wert hat beta_sym?":
        "[M] beta_sym = 0,5494056410 mit gamma_L = 1,8646997646 aus dem Zaehlpostulat (r67, r68): Summe ueber k >= 1 von "
        "2^(1 - gamma_L sqrt(k(k+2)/3)) = 1. [S] Berechnet aus dem Postulat, nicht hergeleitet; OP1 offen. Der fruehere Wert "
        "0,54935 aus gamma_BI/gamma_string ist ersetzt.",
    "Was ist die Hopf-Luecke?":
        "[M] Im symmetrischen Z/3-Fall ist beta = 1/sqrt3 = 0,5774 (gamma_L = 2); dasselbe gibt die Zaehlregel mit der Flaeche "
        "j + 1/2 statt sqrt(j(j+1)). Das Zaehlpostulat gibt 0,5494. [S] H303: die Luecke ist als Phasendrehung laengs der Tiefe "
        "lesbar, a(j)^2 = (j + 1/2)^2 - 1/4, liefert aber keine Zahl. OP1 bleibt offen.",
    "Was ist der Stand von OP1?":
        "[S] Offen. OP1 lautet seit r67: Leite das Zaehlpostulat her (Gewicht 2 je Spin und Casimir-Flaeche im Materie-Frame, "
        "nur j = 1/2 im Dual-Frame). Die Alternativlesart 1/2 ln 3 braucht zwei Setzungen ohne Grund (s = 0 an der Wand zu M, "
        "Rapiditaet von G); sie ist nicht registriert.",
    "Was ist der Stand von OP2?":
        "[S] Offen. [M] H270/H274: mit J = -G^2 - 5/4 existiert ein selbstadjungierter Dirac-artiger Operator ohne die "
        "zurueckgezogene Arbeit; sein Spektralversatz ist 1/2, nicht beta_sym. [P] Die Luecke beta_sym - 1/2 = 0,0494 ist der Rest von OP1.",
    "Welche Vorhersagen des Companion sind bestaetigt?":
        "[S] Keine. Seit v5.6.0 haelt jede Version ein datiertes Register fest; v5.9.0 (Runde v5-r05) uebernimmt alle 27 Zeilen "
        "von v5.8.0 unveraendert. Keine Messung hat bisher eine Zeile entschieden. Die alten Vorhersagen P1 bis P6 sind seit "
        "v4.8.0-r08/r09 nicht bestaetigt, ausgeschlossen oder als Koinzidenz eingeordnet.",
    "Ist gamma_L der richtige Faktor fuer die Umrechnung von Konstanten vom Materie- in den Photon-Frame?":
        "[S] Historischer Befund aus r18: gamma_L = cosh(2 eta) wurde als Gegenueber-Term gelesen, Materie und Photon als Nachbarn "
        "(Faktor 1,197). [S] Seit v5-r01 ist gamma_L der gegenseitige Lorentzfaktor von M und M-quer (Gegenschuebe gegen den "
        "Ruheframe R), nicht von M gegen den Dual-Frame T; ein Schub erhaelt s, die Abbildung nach T nicht.",
    "Welche Modellentscheidungen sind in Lesart B noch offen?":
        "[P] Ob der Dualitaetswinkel physikalisch oder Eichfreiheit ist; die Rolle von t. [S] Die Achse der Frames ist seit r83 "
        "(H297) eine Konvention des Autors: R reines E-Feld, M mit |B|/|E| = beta_sym, P Nullfeld, T magnetisch dominiert.",
    "Was fehlt fuer eine vereinheitlichte Theorie?":
        "[P] Ein Grund fuer das Zaehlpostulat (OP1), der Dirac-Operator mit Versatz beta (OP2), drei Generationen und die "
        "Leptonphase (OP3), die Mischungswinkel (OP4), Vakuumbilanz und Lambda (OP5), ein nativer Massenoperator und eine "
        "Dynamik mit eigener Skala. [V] Ob die Grundvermutung zu einer zutreffenden Theorie fuehrt, ist offen.",
    "Ist RH im Companion bewiesen?":
        "[S] Nein. Die Riemann-Vermutung ist kein Thema des Companion; ein globaler Photon-Clock-/RH-Satz ist als Guard "
        "W_gamma^glob verboten, und die fruehere Riemann-Arbeit ist seit v4.8.0-r04 keine Quelle mehr.",
}


def paare():
    """Alle aktiven Paare: historische (gefiltert, aktualisiert) und Stand v5.9.0."""
    fragen = {q for _, q, _ in QA}
    fehlend = (VERALTET | set(AKTUALISIERT)) - fragen
    if fehlend:
        raise SystemExit(f"Unbekannte Fragen in VERALTET/AKTUALISIERT: {sorted(fehlend)}")
    alt = [(t, q, AKTUALISIERT.get(q, a)) for t, q, a in QA if q not in VERALTET]
    return alt + list(QA_V5)


def main():
    out = os.path.dirname(os.path.abspath(__file__))
    alle = paare()
    random.Random(42).shuffle(alle)
    train, ev = [], []
    for i, (topic, q, a) in enumerate(alle):
        rec = {"messages": [{"role": "system", "content": SYSTEM},
                            {"role": "user", "content": q},
                            {"role": "assistant", "content": a}],
               "meta": {"thema": topic}}
        (ev if i % 8 == 7 else train).append(rec)
    for name, recs in (("train.jsonl", train), ("eval.jsonl", ev)):
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            for r in recs:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    from collections import Counter
    print(len(alle), "Paare:", len(train), "train,", len(ev), "eval;", dict(Counter(t for t, _, _ in alle)))


if __name__ == "__main__":
    main()
