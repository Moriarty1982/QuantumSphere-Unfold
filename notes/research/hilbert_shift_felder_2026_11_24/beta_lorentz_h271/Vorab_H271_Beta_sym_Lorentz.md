# Vorab H271 (k488): Fehlerkorridor von β_sym und β_sym als Lorentz-Bild von ½

**Datum:** 2026-11-29, vor der Rechnung festgeschrieben. **Anlass:** Frage des Autors (29.11.2026, 10:40 MEZ) zu OP1: „wie eng ist dort der
Fehlerkorridor? Es könnte sein, dass dieses spezielle Verhältnis das System bootet, oder dass unser [½] in c gemessen wird, dann sähe das
etwas wie ein Lorentzfaktor aus.“ Nummern H271/k488 am 29.11.2026 gegen `origin/main` und alle offenen Zweige geprüft (frei).
Mit Opus. Keine Companion-Runde.

## Vorwissen geprüft

- r67 (Zählpostulat): Σ_{k≥1} 2^(1−γ a_k) = 1, a_k = √(k(k+2)/3); γ_L = 1,8646997646, β_sym = 0,5494056410. Es gilt
  γ_L = (1+β²)/(1−β²) = cosh 2η mit β = tanh η: γ_L ist schon der Lorentzfaktor des **verdoppelten** Boosts β ⊕ β.
- H45/H46 (Maske ε = artanh β_sym = 0,61753): β_sym wird dort als Geschwindigkeit, ε als Rapidität gelesen.
- k358 (`op1_herkunft_beta_sym_h165/Nachrechnung_k358_Empfindlichkeit.md`): schärfste Stelle m_W = m_Z γ_L/√(1+γ_L²); 2σ-Fenster
  (PDG 2026, 80,3625 ± 0,0077 GeV) entspricht β ∈ [0,549074; 0,549784]; alle anderen Fenster sind mindestens zehnmal breiter.
- k395/k396 (`renderschleife_k395/`, `beta_erwartungswert_k396/`): HC-Schleife hat Fixpunkt ½; nachträglich 2^(1−γ_L) = 0,5491607 ≈ β_sym
  (0,045 %), gleich wären beide bei β = 0,5493155; Zufallsabschätzung dort grob 0,3–0,6 % über 13 Kenngrößen der Spinverteilung.
- H165 und `Sichtung_Herleitungsversuche.md`: 37 Herleitungsversuche der Casimir-Fläche gescheitert; H215–H220 widerlegt.
- r29 (`op1_readout_frequency_2026_11_17/`): ln 3 tritt als Quasinormal-Quant auf (γ_L = log₂3 geprüft, kein Treffer).
  `op1_t_rule_2026_11_18/Einheitenliste.md` führt ln 3 als Zählkonstante („Trit“).
- r11/k219 (OP5): cosh(2 artanh ½) = 5/3 als Lorentzfaktor von v = 4/5 kommt dort schon vor; artanh ½ als Rapidität ist also im Bestand.
- Eine Lesart „β_sym = Rapidität von v = c/2“ habe ich im Repo nicht gefunden (Suche nach artanh(1/2), ½ ln 3, 0,549306).
- H247 (Spinor-Holonomie), k395 (HC-Fixpunkt), H270 (Spektralversatz D₋) geben je ½.

**Nicht blind (offen gesagt):** Beim Lesen der Aufgabe habe ich artanh(½) = ½ ln 3 = 0,549306 im Kopf überschlagen, bevor diese Notiz
stand. Kandidat L1 ist deshalb **nicht blind**; seine Lage im Fenster ist nachträglich gefunden. Blind sind die Zufallsbasis (Teil A2)
und alle anderen Kandidaten der Liste.

## Teil A: Fehlerkorridor (Erkundung mit fester Methode)

A1. Für β_sym (Postulat), 2^(1−γ_L), den Fixpunkt β = 2^(1−γ(β)) und jeden Kandidaten aus Teil B: m_W(β), Abstand zur Messung in σ
(Unsicherheit aus m_Z eingerechnet, wie k358), Lage im 1σ- und 2σ-Fenster in β, Abstand zu β_sym in „Schritten“ (Schritt = 5,74·10⁻⁵ wie k358).

A2. Zufallsbasis (Look-elsewhere), Grammatik **vorab fest**:
- Atome: Stufe a = {½}; Stufe b = {½, ⅓, ⅔, ¼, ¾, 1, 2, 3}; Stufe c = Stufe b ∪ {ln 2, ln 3, π/4, π/6, 1/√2, 1/√3, √3/2, γ_L, 1/γ_L}.
- Einstellige Operationen U (22): artanh, tanh, arctan, tan, arcsin, sin, cos, √x, x², 1/x, ln x, eˣ, e^(−x), γ(v) = 1/√(1−v²), 1/γ(v),
  v ⊕ v = 2v/(1+v²), Doppler √((1+v)/(1−v)), 1/Doppler, 2^(1−x), 2^(−x), 1 − x, x/2.
- Ausdrücke: Atom (Tiefe 0), U(Atom) (Tiefe 1), U(U(Atom)) (Tiefe 2); nur reelle, endliche Werte; Werte auf 10⁻¹² gerundet und dedupliziert.
- Dichte ρ = (Zahl verschiedener Werte in [0,50; 0,60]) / 0,10; erwartete Zufallstreffer im 2σ-Fenster λ = ρ · w (w = Fensterbreite in β);
  p = 1 − e^(−λ). Zusätzlich die tatsächlichen Treffer je Stufe und Tiefe auflisten.
- Ausgewertet für (Stufe, Tiefe) ∈ {a, b, c} × {1, 2}. Maßgeblich für das Urteil ist die **kleinste** Grammatik, die den besten Kandidaten
  enthält (bei L1: Stufe a, Tiefe 1), mit der zweitkleinsten als Gegenstück; beide werden genannt.

## Teil B: H271, β_sym als Lorentz-Bild von ½

**Hypothese H271:** β_sym ist das Bild des natürlichen Werts ½ (Ruheframe R) unter einer Lorentz-Abbildung, die das Modell schon kennt
(Rapidität ↔ Geschwindigkeit wie in der Maske H45, Boost-Verdopplung wie γ_L = cosh 2η, Dopplerfaktor), oder der Fixpunkt einer solchen
Abbildung („bootet“).

Feste Kandidatenliste (nichts wird nachträglich ergänzt; Nachträge kämen als k488c und zählen nicht):

| Nr. | Kandidat | Lesart |
|---|---|---|
| L1 | artanh(½) = ½ ln 3 | v = c/2 in R, Rapidität im anderen Frame als Geschwindigkeit gelesen (**nicht blind**) |
| L2 | tanh(½) | Rapidität ½ als Geschwindigkeit |
| L3 | ½ ⊕ ½ = 4/5 | Boost-Verdopplung |
| L4 | tanh(½ artanh ½) | halber Boost von c/2 (Wurzel der Verdopplung) |
| L5 | γ(½) = 2/√3 und 1/γ(½) = √3/2 | Lorentzfaktor von c/2 |
| L6 | √((γ−1)/(γ+1)) mit γ = 2 | Geschwindigkeit, deren verdoppelter Boost γ = 2 hat (= glatter Fall 1/√3) |
| L7 | Doppler(½) = √3 und Kehrwert 1/√3 | Lichtfrequenz zwischen R und dem mit c/2 bewegten Frame |
| L8 | arctan(½) | Tachyon-Abbildung z ↦ iz macht aus der Rapidität einen Winkel |
| L9 | artanh(1/γ_L) − ½ und tanh(artanh ½ + ½) − ½ ... nicht aufgenommen | (nur zur Abgrenzung: keine Summen mit freien Gliedern) |
| F1 | Fixpunkt β = 2^(1−γ(β)), γ(β) = (1+β²)/(1−β²) | „Boot“: Spin-½-Anteil = Geschwindigkeit (k396) |
| F2 | Fixpunkt β = artanh(β ⊕ β)/2 ... nur β = 0 | (Abgrenzung; trivial) |
| F3 | Fixpunkt β = 1/γ(β ⊕ β) ⇔ β = (1−β²)/(1+β²) | „Boot“: Geschwindigkeit = Kehrwert des Lorentzfaktors ihres Doppelboosts |
| F4 | Fixpunkt β = tanh(½ + β ...) nicht aufgenommen | (Abgrenzung: freie Konstante) |


**Präzisierung des Autors (29.11.2026, 10:42 und 10:43 MEZ, vor der Rechnung eingearbeitet):** „prüfe mal, ob das ein Lorentz-Faktor eines
anderen Frames sein könnte; wir sind ja versetzt, also könnte unser Lorentz-Faktor ein anderer sein als der der darüberliegenden Struktur“
und „quasi ein Lorentz-Faktor für unseren Lorentz-Faktor“. Dafür kommen vorab dazu:

| Nr. | Kandidat | Lesart |
|---|---|---|
| N | Familie verschachtelter Boosts: alle Ausdrücke O₃(O₂(O₁(½))) mit Tiefe 1 bis 3, Oᵢ ∈ {artanh, tanh, γ(v), 1/γ(v), v ⊕ v, Halbboost tanh(½ artanh v), Doppler, 1/Doppler} (8 Operationen, bis 584 Ausdrücke) | „Lorentz-Faktor für unseren Lorentz-Faktor“: übergeordnete Stufe misst ½, jede Stufe bildet mit einer Lorentz-Operation weiter ab |
| V1 | tanh(artanh ½ ± φ), φ = 0,0395773 | ½ der übergeordneten Struktur, unser Frame um die Rapidität φ (Versatz) verschoben |
| V2 | (½ ± φ)/(1 ± φ/2) | dasselbe mit φ als Geschwindigkeit |
| V3 | tanh(artanh ½ · γ_L^(±1)) und tanh(artanh ½)·γ_L^(±1) ... nur die erste Form | Rapidität ½-Frame mit unserem γ_L gestreckt |
| Fr | Frame-Zuordnungen einzeln: R (Ruheframe, Wert ½ direkt), M (Materie-Frame, Rapidität ↔ Geschwindigkeit wie Maske H45), T (Dual-Frame, z ↦ iz: Rapidität ↔ Winkel, artanh ↔ arctan), P (Lichtpunkt, v = 1: kein endliches Bild), Zeitumkehr z ↦ z̄ (ändert reelle Werte nicht) | für jeden Frame wird das Bild von ½ angegeben |

Für die Familie N gilt (c) in ihrer eigenen Grammatik (Dichte der N-Werte in [0,50; 0,60]); gewertet wird der beste N-Treffer.

Gewertet werden L1–L8, F1, F3, N, V1–V3 und die Frame-Liste Fr.

**Kriterien (fest):**
- (a) Kandidat liegt im 2σ-Fenster aus m_W, β ∈ [0,549074; 0,549784].
- (b) Die Abbildung ist im Modell schon vorhanden (Maske H45: β ↔ ε = artanh β; γ_L = cosh 2η; Konvention F) und braucht keine neue
  Konstante. Ist die Lesart neu gesetzt (z. B. „eine Rapidität wird als Geschwindigkeit gelesen“), zählt (b) als nicht erfüllt.
- (c) Zufallsbasis: p < 0,05 in der kleinsten Grammatik, die den Kandidaten enthält (Teil A2).
- **trägt:** ein Kandidat erfüllt (a), (b), (c). **trägt teilweise:** (a) und (c), aber (b) nicht (Lesart gesetzt), oder (a) und (b), aber
  p ≥ 0,05. **widerlegt:** kein Kandidat erfüllt (a), oder ein Treffer nur mit p ≥ 0,05 und gesetzter Lesart (Zufall nicht auszuschließen).
- Zusatz unabhängig vom Urteil: Liegt ein Kandidat im Fenster, wird seine m_W-Vorhersage neben der des Zählpostulats und F1 festgeschrieben
  (Abstand in MeV), damit eine künftige m_W-Messung zwischen ihnen entscheidet. Kein Nachjustieren: die Zahlen aus dieser Notiz gelten.
- Konsistenz: Zählpostulat und L1 (falls Treffer) sind zusammen überbestimmt; der Restabstand wird genannt, nicht wegerklärt.

## Werkzeuge

Python (mpmath 30 Stellen; Kandidaten, m_W, Grammatik-Aufzählung): `k488_test_h271.py`, Ausgabe `k488_out.txt`. Gegenprobe Wolfram Language
(exakte Formen, Fixpunkte, m_W, Fenster, Stichprobe der Grammatikdichte): `k488b_gegenprobe.wl`, Ausgabe `k488b_out.txt`. Qiskit passt nicht
(keine Schaltung, keine Messsimulation, nur geschlossene Formeln).
