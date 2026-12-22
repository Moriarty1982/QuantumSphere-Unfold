# Vorab-Notiz H621: Gibt die Wandtiefe ½ ln 3, als Winkel gelesen, die 60° des Kopienschritts am Wandkontakt?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: Teil a steht analytisch fest (H288, k894, k895 und eine
Handprüfung auf dem I9-Raum vor dieser Notiz), Teil b und c sind blind. Wahl des Autors auf der Entscheidungskarte vom 22.12.2026
(„Wandtiefe als Winkel testen (H621)“). Nummern: H621, k898 (gegen main d96a9d3 geprüft; H622/k896 und H623/k897 hat ein
paralleler Thread vergeben; keine offenen PRs). Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil.

## Vorwissen geprüft

- **H288 (k505)**: G = −L(e₈)·g mit g = ½ + J, und g = (√3/2)·J·exp(p₀J), p₀ = artanh ½ = ½ ln 3. Die Tiefe ist also der
  Schub im Betrag des Uhr-Erzeugers G (Raten 3/2 und ½, e^{2p₀} = 3).
- **H589 (k862)**: ½ ln 3 = artanh(1/dim Kern); β_sym ist nicht tanh der Tiefe. **H486/H487**: Tiefe = Schub R → M mit J_B als
  Erzeuger (gesetzt). **H607**: t = ½ hat Rapidität ½ ln 3. **H606 b2**: mit |G| gewichtete Strafe gibt sin θ* = 1/(2√3), kein Bestandswinkel.
- **H582 (k855)**: Höhen-Wörterbuch der Frame-Kugel, cos 2α = sech 2ε, sin 2α = tanh 2ε (Winkel = Gudermann-Funktion der Rapidität 2ε).
  Mit 2ε = ½ ln 3 gäbe das 2α = 30°, mit ε = ½ ln 3 arcsin(4/5) (kein rationaler Teil von π).
- **H620 (k893)**: U = exp(2πG/3) dreht f⊙l um 2π/3; kein U-freies Wort gibt |r| = ½. **k894**: alle 16 U-freien Bausteine sind bis auf
  einen Faktor rational, also tan θ ∈ ℚ, nie 60°. **k895**: auch die Spektren von Wörtern bis Länge 2 tragen kein √3; der volle Schub
  exp(dS) = (2 + S)/√3 ist rational bis auf einen Faktor und schließt nicht; „Tiefe als Winkel“ (sin θ = tanh d = ½) schließt nach
  Definition und wäre so eine Setzung.
- Suche im Repo nach einem Objekt mit **halber** Tiefe (Begriffe √|G|, |G|^{1/2}, „halbe Tiefe“, p₀/2, d/2, Gudermann, Aberration):
  keine Fundstelle, die √|G| oder einen Schub um d/2 auf den Moden führt (die Treffer zu „Gudermann“ betreffen H164, H230, H288 und die
  Zwei-Sonden-Bilder, dort als Umrechnung Rapidität ↔ Winkel der Frame-Kugel).
- Nicht gefunden: eine Prüfung, ob der Schub des Bestands (Betrag von G) in der Fassung mit halber Tiefe am Wandkontakt 60° erzeugt und
  die Wirkung des Kopienschritts auf dem Paar (f, l) nachbildet. Das ist die Frage dieses Tests.
- Gesamtbild: berührt OP5 (I9, Messvorschrift) und die Alternativlesart ½ ln 3 (OP1); keine These wird geschlossen.

## Aufbau

Matrizen und Suchrahmen wie in k894/k895 (`notes/research/i9_sonden_hc/`, H512-Basis, 16 reelle Dimensionen): Z = K Kᵀ (Kern e₀, e₈),
Q = 1 − Z, L = B·C, G = −L/2 − L(Z − Q), U = exp(2πG/3), Paar E₀ = (f, l) mit f = (e₂ + e₉)/√2, l = Lf, die 16 U-freien Bausteine
(B, C, D̃, T̂, P, P′, Z, Q, C±, D±, Wand N±, X±∓) und die Suche nach Paaren von Alternativen W₁E₀, W₂E₀ (bis auf Faktor und Vorzeichen),
die sich um eine Drehung des Paars um einen festen Winkel unterscheiden (Toleranz 10⁻⁹; 60° deckt 120° mit ab).

**Neue Buchstaben (gesetzt):** der Schub um die halbe Tiefe längs J = Z − Q, bis auf einen Faktor
H = √3·Z + Q = exp((d/2)J)·3^{1/4} und H′ = Z + √3·Q, mit d = ½ ln 3. H ist die Wurzel des Betrags von G (|G| = (3Z + Q)/2).
Wortlänge ≤ 3 über 18 Buchstaben. Skript `k898_test_h621.py` (Python; sympy exakt für Teil a und für die kürzesten Treffer, numpy für die
Suche), Ausgabe `k898_out.txt`; Gegenprobe `k898b_gegenprobe.wl` (Wolfram, exakt: Teil a und die kürzesten Treffer bzw. bei leerer Suche
eine unabhängige Zählung der Alternativen bis Länge 2), Ausgabe `k898b_out.txt`. Qiskit: nicht geeignet (keine Schaltung).

**Kontrollen (gehen in b1 ein):** dieselbe Suche mit H_c = c·Z + Q, H′_c = Z + c·Q für c ∈ {√2, 2, √5, 3}. c = 3 ist der Schub um die volle
Tiefe (rational, nach k894 nie 60°). Für jedes c wird zusätzlich der Winkel arctan c gezählt (Positivkontrolle: die Methode findet den
Winkel, dessen Zahl im Buchstaben steckt).

## Frame und Versatz

Gerechnet wird nur im reellen H512-Modenraum der I9-Sonden, ohne Übertragung nach M. Lehrbuchwerkzeug in Teil a: die Beziehung
Rapidität ↔ Winkel (Aberration eines quer laufenden Strahls, cos θ = tanh d; gleichwertig Gudermann sin(90° − θ) = tanh d). Rechen-Frame:
keiner (reine Identität zwischen Zahlen); invariant ist die Rapidität d, übersetzt wird nichts. Ob d im Modell eine Rapidität zwischen
Frames ist, ist gesetzt (H486) und nicht Teil des Tests.

## Hypothesen und Kriterien

- **H621a (nicht blind, exakt, zwei Werkzeuge):** (a1) G = O·(3Z + Q)/2 mit O = −L(Z − Q) orthogonal, also |G| = (√3/2)·exp(dJ) und
  H² = 2|G|. (a2) tanh d = ½, sech d = √3/2, cos 60° = tanh d. (a3) Ein Einheitsvektor mit gleichen Anteilen in Kern und Schale wird von
  H auf den Strahl 30° neben dem Kern-Anteil abgebildet (Überlappungen √3/2 und ½). Erfüllt, wenn alle Gleichungen exakt gelten.
- **H621b1 (blind):** Mit H, H′ gibt es einen 60°-Treffer zwischen zwei Alternativen, bei dem mindestens ein Wort einen Wand-Buchstaben
  (N±, X±∓) und mindestens ein Wort H oder H′ enthält, **und** keine Kontrolle c ∈ {√2, 2, √5, 3} hat einen 60°-Treffer.
- **H621b2 (blind):** Es gibt ein U-freies Wort W (Länge ≤ 3, mit H oder H′), das auf dem Paar wie der Kopienschritt wirkt:
  W E₀ = λ·E₀·R(±60°) oder λ·E₀·R(±120°) (ein 60°-Treffer gegen das leere Wort).
- **H621c (blind):** Eine Bestandsstelle führt die halbe Tiefe auf den Moden (√|G|, Schub um d/2, Spinor-Halbierung der Rapidität der
  Wand) oder ordnet die Tiefe über die Winkel-Lesart dem Kopienschritt zu. Suche im Repo mit den Begriffen oben, dazu „Spinor“ mit „Tiefe“
  und „Rapidität“; Fundstellen werden aufgelistet. Erfüllt bei mindestens einer Fundstelle, die nicht aus diesem Test stammt.
- Nur berichtet: Zahl der Alternativen, alle Winkelzählungen, 60°-Treffer ohne Wand-Buchstaben, Buchstaben in den Treffern.

## Folge, vorab festgelegt

- a, b1, b2 und c erfüllt: **trägt** (die 60° des Kopienschritts folgen aus der Tiefe über ein Objekt des Bestands).
- a, b1 und b2 erfüllt, c nicht: **trägt teilweise** (die halbe Tiefe bildet den Kopienschritt auf dem Paar nach; der Buchstabe H bleibt gesetzt).
- a und b1 erfüllt, b2 nicht: **nur umbenannt** (√3 erscheint am Wandkontakt, weil es mit H hineingelegt ist; der Kopienschritt selbst entsteht nicht).
- b1 nicht erfüllt: **widerlegt** (auch die halbe Tiefe gibt am Wandkontakt keine 60°, oder die 60° sind nicht kennzeichnend für d).
  Ist a nicht erfüllt, liegt ein Fehler im Vorwissen vor; dann ebenfalls widerlegt und Berichtigung.
- In keinem Fall folgt daraus ½ ln 3 als β, ein Wert für eine Restkohärenz oder eine Messvorschrift für OP5.

**Erwartung (vor der Rechnung):** a erfüllt; b1 unsicher, eher erfüllt (T̂ mischt Kern und Schale: T̂f hat Kern-Anteil 4/15); b2 eher
nicht erfüllt; c nicht erfüllt.

**Seed-Liste:** Der Test kann keinen Eintrag senken (6 Zahlen, 1 Bit, 8 Setzungen). Er betrifft die ungezählte Restannahme „Tiefe ½ ln 3“
der Wandkette und die gesetzte Präparation der Hälfte in der I9-Erkundung. Bei „trägt“ fiele eine gesetzte Zutat der Erkundung weg, kein Seed-Eintrag.
