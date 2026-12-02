# Kernkarte Quantum Sphaera — Stand v5.9.0 (2. Dezember 2026)

Grundlage: Companion-Quellen auf `main` (Merge von PR #588) mit den Runden bis v5-r04 und dem Register v5-r05 der
Version v5.9.0 aus der Release-Vorbereitung (PR #589; Version-DOI noch nicht reserviert). Öffentliche Baseline bis zur
Veröffentlichung: v5.8.0 (10.5281/zenodo.24685167, Concept-DOI 10.5281/zenodo.19210728). Maßgeblich ist immer der Companion
(`sources/research/parts/`); diese Karte gibt ihn verkürzt wieder. Abschnitte 0–6 sind die Kurzfassung (RTX 2060, num_ctx 8192),
ab Abschnitt 7 folgen Einzelheiten.

---

## 0. Lesart und Regeln

**Ebenen.** Jede Aussage steht auf einer Ebene: **[V]** Vermutung (Ausgangsidee des Autors), **[M]** Mathematik (definiert,
bewiesen, gerechnet), **[S]** Stand (bewiesen, gesetzt, offen, widerlegt), **[P]** Prüfpunkt (was noch fehlt).
Grundregel: Dass Mathematik aus einer Vermutung gebaut wurde, beweist die Vermutung nicht.

**Herkunft jeder Zahl.** *Hergeleitet* (aus genannten Eingaben gerechnet), *gesetzt* (Postulat oder Setzung, benannt, nicht
hergeleitet), *gemessene Eingabe* (an Daten abgelesen oder angepasst), *nachträglich* (nach dem Sehen der Daten gefunden; nur gegen
künftige Messungen blind). Urteile der Tests: trägt / trägt teilweise / widerlegt; Erkundungen ohne Vorab-Notiz prüfen nichts.

**Guard-Regeln (gelten für jede Antwort).** Verboten sind: exakte endliche C5-Null-Schließung (C5 = 0), exakte
All-Readout-Terminalität (0_termdata ⇒ 0_all), Schließung von C6/T2, ein globales Photon-Clock-Theorem (W_γ^glob) und die globale
All-Readout-Schließung (W_all). Keine Runde hat einen Guard aufgehoben. Die Riemann-Vermutung ist kein Thema des Companion und wird
nie als bewiesen dargestellt. Setzt eine Frage eine verbotene Aussage voraus, korrigiert die Antwort die Voraussetzung.

**Weitere Regeln.** OP1–OP5, C5 und C6/T2 sind offen. Kein Wert wird nach einer Messung nachjustiert; Korrekturen nur in einer
neuen Version mit Begründung. Größen verschiedener Frames erst nach einer erklärten Abbildung vergleichen. Tachyon-Abbildung
z ↦ iz und Zeitumkehr z ↦ z̄ nicht verwechseln. Bestehende Runden werden nie umgeschrieben (append-only).

**Namen (seit v4.10.0-r69).** Ruheframe R (alt: Bezugs-/Referenzframe), Materie-Frame M, Dual-Frame T (alt: Tachyon-Frame),
Lichtpunkt P (alt: Photon-Eigenframe). Re-Sektor = neutrale Leptonen (c = 0), Im-Sektor = geladene Leptonen (c = 1), nur für
Leptonen und als Lesart unter H99; Quarks behalten Up/Down. Alte Runden behalten die alten Namen.

## 1. Grundbausteine

- **QAM** ist die Sprach- und Ausleseschicht über ZF-Mengenlehre: Aussagen mit Frame, Status, Prämissen und Hash; **MML** ist die
  Befehlssprache, **MMA** die Ausführung mit Quittung. QAM ist Frame-Schnittstellensprache, keine physikalische Theorie.
- **Heisenberg-Kompensator (HC).** Für eine Involution J ist C = (1 + J)/2, Partner P₋ = (1 − J)/2; C² = C, CP₋ = 0, C + P₋ = 1.
- **Feld.** z = E + iB, Invariante s = z·z = |E|² − |B|² + 2i E·B; s = 0 und z ≠ 0 heißt lichtartig. Lorentz wirkt als SO(3,ℂ)
  (Lesart B, Biquaternion-Kern q = it·1 + Σ z_k e_k, N(q) = −t² + s). Dualitätsvierteldrehung z ↦ iz wechselt das Vorzeichen von s.
- **Frames auf der Zustandsscheibe (r70, Konvention r83/H297).** Achse b_S = (|E|² − |B|²)/(2u). R: reines E-Feld (b_S = 1).
  M: |B|/|E| = β_sym, b_S = 1/γ_L, Energieanteile 76,8 : 23,2 %. P: Nullfeld (lichtartig). T: b_S = −1/γ_L, magnetisch dominiert.
  R und M sind ein Zustand für zwei Beobachter; T erreicht nur die Dualitätsdrehung. Die Achse ist eine Konvention, keine Zahl
  ändert sich. Port der Frames ½(1 + σ_z); der HC ½(1 + J_B) behält an allen Frames die Hälfte (J_B tauscht M und T).
- **Sedenionen-Träger.** In 𝕊 gibt es genau drei G₂-stabile Oktonionen-Kopien (kubische Abschlussbedingung), Kern span{1, e₈}.
  Feldgleichung der Kopien D_θ = ∂₀ + Σ L(u_θ(e_i))∂_i + L(e₈)∂₈, Fluss S(θ) = exp(θG), Erzeuger G = −L(e₈)(½ + J).
  Komplexe Sprache ℂ ⊕ ℂ⁷ (H290): Kopien = reelle Formen bei kπ/3, G = −i/2 auf ℂ⁷.

## 2. Die eine Zahl β_sym (OP1)

[S] **Zählpostulat** (Autor, 26.11.2026): M zählt jeden Spin mit Gewicht 2 und Casimir-Fläche √(j(j+1)), T nur j = ½.
Daraus Σ_{k≥1} 2^{1 − γ_L √(k(k+2)/3)} = 1 mit **γ_L = 1,8646997646**, **β_sym = 0,5494056410** (γ_L = cosh 2η, β = tanh η).
Berechnet aus dem Postulat, nicht hergeleitet. OP1 lautet: Leite das Zählpostulat her. Mit Fläche j + ½ käme exakt 1/√3 (Hopf-Wert).
[M] Seit v5-r01: γ_L = cosh 2η_M = 1/b_M ist der **gegenseitige Lorentzfaktor von M und M̄** (Gegenschübe gegen R), nicht M gegen T.
[S] β_sym geht über fünf gesetzte Gleichsetzungen ein (Spektralversatz, Restbiegung, |U_e2|² = β², Ω_M = β², cot θ_W = γ_L);
vier wurden in Kenntnis der Daten gewählt. Treffer sind mit Zufall verträglich, solange das Paar der Zählregeln gewählt ist.
[S] **Alternativlesart ½ ln 3 = artanh ½ = 0,5493061** (H271, nachträglich): m_W = 80,3572 GeV, nicht registriert. Sie braucht
zwei Setzungen ohne Grund: u² = 0 an der Wand zu M (bzw. s = 0, H312) und „die Wand zu M trägt die Rapidität von G“.
Die Zwei in K = 2 ist hergeleitet (HC-Projektor ½(1 + j), H311), u² = 0 selbst nicht. Die Nähe β_sym ≈ ½ ln 3 folgt nicht aus der
Zählregel (H316). Trennen wird eine genauere m_W-Messung (Abstand 4,3 MeV).

## 3. Leptonen

[S] Brannen-Form je Sektor: √m_k = μ_s(1 + √2 cos(δ_s + 2πk/3)); √2 ⇔ **K = ⅔** (Postulat der Frame-Gleichberechtigung J,
mit gesetzter Skala). Seit v5-r04 ist K = ⅔ fest unter dem Tausch X als Lesart (eingeschränktes Postulat T1).
[S] Leptonwinkel **φ = 0,0395773** ist **gemessene Eingabe** (aus den Polmassen der geladenen Leptonen); kein Weg legt ihn fest
(H224–H236, H290–H294); φ ist ein fester Drehwinkel, keine Streuung. Zweigvorzeichen (größeres cos 3δ) folgt aus √m ≥ 0 und N̂ reell
(H245); N̂ reell bleibt gesetzt (H173).
[M] H227 (festgeschrieben): normale Ordnung, m₁,₂,₃ = 0,379 / 8,808 / 50,11 meV, Σm_ν = 59,30 ± 0,24 meV, m_β = 8,87 meV,
m_ββ 1,29–4,00 meV; m_τ (Koide) = 1776,969 MeV (+0,43σ, nicht blind). Eingaben: φ, μ_e, μ_ν.

## 4. Neutrinomischung

[M] Baum TM1 (|U_e1|² = ⅔, sin²θ₁₂ = ⅓) plus Störung in der Ebene G_anti (gesetzt). Volles Modell (H261, H263, nachträglich):
sin²θ₁₂ = 0,30405, sin²θ₁₃ = 0,02180, sin²θ₂₃ = 0,49449, |δ_CP| = 101,5°, Vorzeichen offen. Lage a = −30° − φ/2, Stärke
κ = 2√(2/3)φ. Gesetzt: Störebene, Wörterbuch Kopie ↔ gegenüberliegende Kante („Kopie = Generation“), Kopien-Anteil ⅔ und
**SÂ** (Â = +1), gleichwertig mit der **Lage N** der Generationen (auf keiner Fano-Geraden; H293, H295). Für die Lage fand sich
kein Grund (H298–H300, Strang angehalten). Messbare Form von SÂ: |U_e1|² = 0,68078.
[S] Vorzeichen von δ_CP: H125 (Dixon-Wörterbuch, Setzung S1) sagt sin δ < 0; H325 gibt relativ zur Zeitrichtung des eigenen Zweigs
sin δ < 0 (258,49°) unter drei Setzungen, Grundwahrscheinlichkeit ½, nicht registriert. Copy- und Dixon-Wörterbuch haben in 𝕊 nicht
zugleich Platz (H342).

## 5. Register v5.9.0 (Runde v5-r05, Stand 2.12.2026)

Alle 27 Zeilen von v5.8.0 unverändert, keine neu, keine entfallen; kein Wert verschoben. Ältere Register (r75, r80 + r81.8,
r85 + r86.14) bleiben sichtbar; als Test zählt die vor der Messung festgeschriebene Version.

| Größe | Vorhersage | Art |
|---|---|---|
| Ordnung | normal | hergeleitet (H227) |
| Σm_ν | 59,30 ± 0,24 meV (widerlegt unter 58 meV) | hergeleitet, nicht blind |
| m₁, m₂, m₃ | 0,379; 8,808; 50,11 meV | hergeleitet |
| m_β / m_ββ | 8,87 meV / 1,29–4,00 meV | hergeleitet |
| R = Δm²₂₁/Δm²₃₁ | A 0,030839; B 0,030087; C 0,030375 | hergeleitet, nachträglich |
| sin²θ₁₂ | H9 0,30862; H176 0,3019; minimal 0,3195; volles Modell 0,30405 | je Lesart, schließen sich aus |
| sin²θ₂₃ | ≤ 0,54; [0,49; 0,50]; 0,4954; 0,49445; volles Modell 0,49449 | je Lesart |
| sin²θ₁₃ | 0,0223 (H176); 0,02164 (H207); volles Modell 0,02180 | je Lesart |
| δ_CP | ±77,7° (H176) mit sin δ < 0 (H125) ≈ 282°; volles Modell 101,5°, mit H125 ≈ 258,5° | Betrag angepasst/hergeleitet, Vorzeichen gesetzt |
| Ω_m | β_sym² = 0,30185 (nur heute, Ausweg a) | gesetzt (H96) |
| sin²θ₁₂ cos²θ₁₃ = Ω_m | Gleichheit beider Stellen | gesetzt (H112) |
| m_W | 80,3615 ± 0,0018 GeV (Zählpostulat) | gesetzt, nachträglich (H15) |
| m_τ | 1777,134 MeV (H102) gegen Koide 1776,969 MeV | nachträglich / hergeleitet |
| Flächenschritte | ΔA = 4 ln 2 ℓ_P² (unter V1), Frist 31.12.2028 | gesetzt (H105) |

Geänderte Beschreibungen (kein Wert): γ_L als M gegen M̄ (Fehler der Benennung, v5-r01); Vorzeichen δ_CP weiter nicht festgelegt
(H324–H326); Ω_M = β² nur heute (H319, H323); K = ⅔ als Lesart fest unter X (H311, H317, H322); drei Generationen, vierte widerlegt,
kein steriles Singulett (H339, H340).
**Außerhalb des Registers (Regel des Autors):** Vermutung H333 vom 1.12.2026: K_Down = ¾, K_Up = 8/9 bei μ = M_Z; gemessen
K_Down = 0,74889 ± 0,00046 (−2,4σ), K_Up = 0,88743 ± 0,00096 (−1,5σ), p = 0,017 (in Spannung); nachträglich, kein Mechanismus;
entschieden, wenn eine Unsicherheit halbiert ist, spätestens 31.12.2030; Brüche und Maßstab werden nicht nachgestellt.
Ebenfalls nicht registriert: m_W 80,3572 GeV (½ ln 3), sin δ < 0 nach H325, |U_e1|² = 0,68078.

## 6. Stand der offenen Probleme und Setzungen

- **OP1** Herkunft von β_sym (Zählpostulat herleiten). **OP2** selbstadjungierter Dirac-Operator auf dem antisymmetrischen Sektor;
  H270/H274: existiert ohne frühere Arbeit, Spektralversatz ½, nicht β_sym. **OP3** zulässige Übergänge, drei Generationen, Phase
  und Vorzeichen der Leptonphase. **OP4** Mischungswinkel von Neutrinos und Quarks. **OP5** Vakuumbilanz, Λ, Materiequelle der
  Geometrie; Λ ist im Bestand eine Eingabe (r56). Alle offen; C5 und C6/T2 offen.
- **Postulate:** Zählregel (β_sym), Frame-Gleichberechtigung J (K = ⅔). **Setzungen:** Brannen-Form, H99, N̂ reell, G_anti,
  Wörterbuch, Anteil ⅔, SÂ ⇔ Lage N, S1 (H125), V1 (H105), Ω_M = β² (heute). **Gemessene Eingaben:** φ, μ_e, μ_ν, Polmassen,
  Δm², m_Z, Mischungsdaten. **Konvention:** Achse b_S (r83).
- **Angehaltene Stränge** (Autor): Grund für die Lage der Generationen (30.11.), Higgs-Bild H301–H303 (1.12.), β_sym läuft (H323,
  1.12.), Quark-Koide H335–H338 (2.12.), Grund für β aus dem Ring (2.12.), Drei-Kopf-Maschine H309/H310. φ ruht.
- **Keine Herleitung** von β, einer Masse, eines Mischungswinkels oder Λ in den Runden v4.10.0-r60 bis v5-r05. Keine Messung
  hat bisher eine Registerzeile entschieden.

**Kurzregister der Tests (Auswahl; t = trägt, tt = trägt teilweise, w = widerlegt, E = Erkundung).**
H9 sin²θ₁₂ = β²/cos²θ₁₃ (offen, JUNO) · H15 m_W (offen) · H96 Ω_M = β² (offen) · H102 m_τ (offen, nachträglich) · H105 Flächenschritte
(offen, Frist 2028) · H112 gleiche Zahl an zwei Stellen (offen) · H125 sin δ_PMNS < 0 (offen, Frist 2035) · H165 w · H173 N̂ reell
(Setzung) · H213 gemeinsamer Versatz verträglich · H214 K = ⅔ nur für Polmassen · H221 Versatz ist Winkel · H223 w · H224–H236 φ nicht
hergeleitet · H227 Neutrinomassen festgeschrieben · H245 Zweigvorzeichen folgt · H246 tt · H261 t · H263 tt · H265 tt · H268, H269 w ·
H270, H274 E (OP2) · H271 tt · H272 tt (SÂ) · H273 t · H275–H278 tt/w · H279 w · H280 tt · H281 tt · H282 w · H283 w · H284–H289 tt ·
H290 tt · H291 w (Satz nachträglich) · H292 w · H293 tt · H294 w · H295 verträglich · H296, H297 tt · H298–H300 tt · H301, H302 w ·
H303 tt · H304 E · H305 w · H306–H308 E · H309, H310 tt · H311 tt · H312, H313 w · H314 tt · H315, H316 w · H317, H318 tt · H319 tt ·
H320 w · H321 E · H322 w · H323 tt · H324, H325 tt · H326, H327 tt · H328 tt · H329 tt · H330 w · H331 tt · H332 E · H333 Vermutung
(Spannung) · H334 E · H335–H337 tt · H338 w · H339, H340 w · H341 tt · H342, H343 w · H344, H345, H346 tt · H348, H349 tt · H350 w ·
H351 tt (negativ) · H352, H353 tt · H354 w.

---

## 7. Einzelheiten nach Strängen

### K1 — Versionen und Runden
- Releases: v5.6.0 (28.11., erstes datiertes Register r75), v5.7.0 (29.11., r76–r81, Register r80 + r81.8), v5.8.0 (30.11., r82–r86,
  Register r85 + r86.14), v5.9.0 in Vorbereitung (v5-r01–v5-r05). Begleitend Preprint (de), „One Object, Three Frames“ (en),
  QAM-Paper; je Version gegenseitig verlinkt, mit Register und Anhang „Änderungen je Version“.
- Rundenzählung: v4.9.0-r01–r86, v4.10.0-r01–r86 (`v4100-post-release-layers.tex`), ab 30.11.2026 v5-rNN in
  `v5-research-layers.tex` (Label `sec:v5-rNN-…`, Ordner `notes/research/v5_rNN_<thema>/`).
- v5-r01: Korrektur des Chiralitätsbeweises (Rang 4 auf ℂ⊗𝕆, Ladungen 0, ⅓, ⅔, 1 mit Farbdimensionen 1, 3, 3, 1; Tr Y³ = 8 Tr y³;
  Vorzeichen-Permutations-Argument gehört zu r60), γ_L als M gegen M̄, äußere Konjugation ϑ (J ↦ −J, Q ↦ 1 − Q, T₃ ↦ −T₃),
  Einheiten der Wirkung und der OP5-Auslesen, Lean `QSFormal.Ladungen` (trY3 = ±324 in Einheiten 6³ ist Tr y³ = ±3/2).
- v5-r02: H335–H338 (Frame-Tausch auf dem farbigen Block). v5-r03: H341–H346, H348–H354 (Wörterbücher, Zeit, HC als Schritt in die
  Tiefe, Zwei-Sonden-Bild, Ring, Hopf-Schicht). v5-r04: H311–H334, H339, H340. v5-r05: Register v5.9.0.

### K2 — Wand, u² = 0 und ½ ln 3 (H271–H289, H296, H311–H316)
- Wandgleichung φ′ = (1 − φ²)/w ist die Schubgleichung dβ/dη = 1 − β²: Tiefe = Rapidität (H275, exakt). Feldregel ψ′ = u w ψ:
  Spiegel (j² = +1) wächst wie tanh, Verdrehung (i² = −1) wie tan; bei u² = 0 ist das Verhältnis gleich der Tiefe (H276).
- u = A n₊ + B n₋, u² = −AB: u² = 0 heißt „kein Rückweg“ (H277); m_W erlaubt nur B/A zwischen −0,004 und +0,009.
  Gekräuselte Wand mit Drehsinn: u² = 1 − K²/4, null bei K = 2 (H280); Ganghöhe 2π/ln 3 = 5,72 Wandtiefen, keine Skala (H283).
- Fünf Umbenennungen von u² = 0 ohne Grund: kleinste Verdrehung (H284), gleiche Gewichte von Schub und Dualitätsdrehung (H285),
  Haftbedingung einer Strömung (H286), Nullteiler-Scherung M³ = 0 für alle 336 Paare (H287, H289), Feld des Lichtpunkts (H296).
- H288: Eingabe ½ = Gewicht des Spin-Lifts in G = −L(e₈)(½ + J); ½ + J hat in der Ebene (1, J) die Rapidität ½ ln 3; in allen
  28 nicht-assoziativen Wandmustern Gewichte ½ : 1 erzwungen (blind). −G² = 2C + ¼.
- H281 (Sektoren als Seiten der Wand) trägt teilweise; H282 widerlegt: φ-unabhängige Ablesungen verfehlen das Fenster
  (β = 0,548959, −2,58σ; Seite 0,537511).
- H311 trägt teilweise: e₊ = c + d j ist genau für c = d = ½ Projektor ⇒ K = 2, u² = 0 für Einheiten, die nur durch ihn laufen
  (42 Fälle, Python/Qiskit/Wolfram); die Bindung an M folgt nicht. H312 widerlegt: HC läuft in beide Richtungen, nötig ist s = 0;
  Rückweg : Hinweg = x = (1 − b)/(1 + b), an M gleich β_sym². H313 widerlegt (Rückweg rund 30 % statt ≤ 0,9 %). H314 formal
  trägt teilweise (Gegenwelle B/A = +0,0018 ist Umrechnung), H315 widerlegt (Katalogtreffer Zufall, 9 %), H316 widerlegt
  (Schnitt nur bei g₀ = 2,000194, alle Spins; Zufallsquote 6,8 %).

### K3 — t = it, Grenzfälle und Lauf von β (H317–H323)
- H317: Tausch X von 1 und Einheit lässt genau Kern bei 45° (K = ⅔) und u² = 0 fest; „Richtung mal Kern“ gibt exakt
  u² = n² cos 2κ in allen 28 Mustern; Kopplung beider bleibt gesetzt.
- H318: mit x₀ = it hat der Tiefen-Erzeuger das Quadrat ω² − k²; u² = 0 ist der Lichtkegel von D_θ; Faktor i zwischen
  Polarisation und Koide-Kern fehlt. H322 widerlegt als Symmetrie des ganzen Feldes (nur Baum mit m_e = 0); bleibt als (T1), (T2).
- H319: zwischen R und M ändern sich Zählgröße und |B|/|E|, nicht c; P bleibt fest. β → 0: M fällt auf R; Bild bricht bei
  β = 0,922. H320 widerlegt (kein Haltefluss in D_θ). H321 Erkundung: abgeschnittene Regel ab k_max = 9 im 2σ-Fenster.
- H323 trägt teilweise: laufendes β bräuchte vier neue Setzungen; Atomuhren/Oklo: |d ln β/d ln t| ≲ 2·10⁻⁶. Autor 1.12.:
  Ausweg (a) bleibt, Ω_M = β² gilt nur heute.
- H304: Planck-Länge der Frames skaliert mit γ_L^{±1/2}; ℓ_T = 1,18·10⁻³⁵ m oder 2,21·10⁻³⁵ m je Lesart; älteres γ_L^{−3/2} nicht
  gestützt; keine Registerzeile.

### K4 — Higgs-Bild (H301–H303, angehalten)
- H301 widerlegt als Quelle: Vakuum hat kein Ruhesystem (w = −1); rotierendes Kondensat gibt m₀²/ω² = 2 − γ_L = 0,1353, keine Zahl;
  Treffer √γ_L m_Z = 124,52 GeV nicht blind. H302 widerlegt: am Maßstab M_Z folgt M_h = 119,58 GeV. H303 trägt teilweise:
  Casimir-Fläche a(j)² = (j + ½)² − ¼ als Phasendrehung längs der Tiefe; keine Zahl.

### K5 — Vorzeichen von δ_CP und Zeit (H125, H324–H327, H341–H345)
- H125 (vorab, blind gegen künftige Daten): Familien-su(2) der Sedenionen ist auf Leptonen das konjugierte Dublett, auf Quarks
  nicht (Bargmann ¼ ∓ i/4); unter S1 und gleicher Multiplikationsseite folgt sign J_PMNS = −sign J_CKM, sin δ_PMNS < 0;
  Entscheidung bei 3σ, spätestens Ende 2035.
- H324 trägt teilweise: erster Stoß aus dem stehenden Feld von R ist ½ : ½; beide Ausgänge sind Zeitumkehrbilder; Schritt zu M hat
  die Stärke 2β/(1 + β²) = 0,844; alle 24 Betragszeilen gleich, nur δ_CP ↦ 360° − δ_CP. G kennt die Hand, nicht die Zeitrichtung.
- H325 trägt teilweise: unter (a) Zeit läuft längs des G-Flusses, (b) positive Frequenz legt i fest, (c) ℂ-lineares Wörterbuch gilt
  sin δ_CP = −0,980 (258,49°). H326: Abbildung zwischen den Wörterbüchern fehlt. H327: Fluss-Richtung = Orientierung der Tiefe x₈.
- H341 trägt teilweise: jedes Generationsfeld liegt im Bildraum seiner Oktonionen-Richtung; im Dixon-Wörterbuch ist der
  Generationswechsel eine Farbdrehung der Ordnung drei. H342 widerlegt: beide Wörterbücher passen nicht zugleich in 𝕊.
  H343 widerlegt (Zeit fließt, wo Nettostrom ≠ 0; Pfeil ohne Zweigwahl). H345 trägt teilweise: HC-Ausgang = Schritt in die Tiefe,
  zweites Feld Π mit |Π|/|F| = β_sym an M (Identität), keine Rate.

### K6 — Quarks (H328–H338)
- Gemessen (k376, M_Z): K_d = 0,7478 ± 0,0011, K_u = 0,8876 ± 0,0008. H328: Rechtsmultiplikation mit farbiger Einheit spiegelt den
  Leptonblock auf drei Bildräume ohne Kernanteil („Leptonen ohne Kern“). H335: Tausch auf den Bildern exakte Spiegelung, Koide-Wert
  dort keine Größe; berichtigt H178. H336/H337: kopienfeste Größe K_q = ⅓ + tan²χ/(6 cos²(t/2)), Ladungsphase χ frei (Leptonen 45°,
  Down 48,11°, Up 52,21°). H338 widerlegt (zweiter Tausch keine Symmetrie von D_θ). H329–H331: „Licht als Koppler“ gibt kein
  Quarkmodell. H332/H334: T = 1/(3K − 1) = 1 − t/5 mit t = 3(|Q| mod 1) ist dieselbe Information, kein Mechanismus.
- H333 siehe Abschnitt 5 (datierte Vermutung, außerhalb des Registers). Strang am 2.12.2026 angehalten.

### K7 — Generationen (H293–H300, H309, H310, H339, H340)
- H293: Rest² = cos² 6δ, lösbar bei δ = π/12 + nπ/6; Lage N ⇒ σ = +1 (1344/1344), Lage G (Gerade) ⇒ σ = −1 (336/336).
  H295: mit ℂ-linearem Wörterbuch kein weiteres Vorzeichen, keine vierte Generation darstellbar.
- H298: Orthonormalität folgt numerisch (600/600); Lage N ⇔ gemeinsame Parität Automorphismus ⇔ FJ = 0. H299: Parität keine
  Symmetrie der Massenauslese. H300: Generationen = Bahn U_k = Θ^k U₀, Θ = ψ∘g; C(d) hat das Spektrum 1 + √2 cos(d + 2πk/3).
- H309/H310 (Drei-Kopf-Maschine, angehalten): sechs Kollisionslagen je Umlauf, voller Twist von B₃; Lage wandert in die Richtung
  der Linien. H339 widerlegt (vierte Generation: Phasensymmetrie Ordnung drei, ν-Zahl 136σ, Higgs-Erzeugung ×8,6). H340 widerlegt
  (steriles Singulett ohne Platz; Seesaw mit einem Singulett hat Rang eins).

### K8 — Zwei-Sonden-Bild, Ring, Hopf-Schicht (H344, H346, H348–H354)
- H344: mit W1/W2 (Einstein–Cartan) Ablenkung 4m/b, γ = 1 gesetzt; ART-Arm und Quantenarm im Bestand gleich; Tachyon-Sonde
  v = 1/β_sym wird angezogen (2,604 m/b). Cassini: α² < 3,4·10⁻⁵.
- H346: kubische Lichtlinie, Startrichtungen 15° + k·120° = Baum des Im-Sektors (m_e = 0); φ folgt nicht. H349: Klebung mit J
  gibt Spinorband (J² = −1), Spiegelung ein Möbiusband; K = 2 folgt nicht.
- H348: Linie mit Spin in Einstein–Cartan: Keil 8πGμ/c², Zeitsprung 8πGs/c³, Länge 2√π ℓ_P. H350 widerlegt (Casimir-Brücke I8
  zu stark), H351 in der Sache negativ (Spalt 8·10⁻¹⁸ bis 3·10⁻¹⁶ m nötig). I8 bleibt zurückgestellt.
- H352: Ring mit Verdrehung 230,48° schließt glatt, Kopien einmal verschlungen = topologisch eine Hopf-Schicht; Halsloch frei.
  H353: π/β_sym = 5,7182 nahe 2π/ln 3 = 5,7192 ist die Nähe β ≈ ½ ln 3. H354 widerlegt (Regel längs der Linie gibt β = 0,6758).
  Strang „β aus dem Ring“ ruht (2.12.).

### K9 — Abhängigkeitskarte und Register gegen Daten (k525–k527, H305–H308)
- k525: 25 Zahlenzeilen aus 13 Eingaben; stärkster Stellwert K (Elastizität von φ 20,8, θ₁₃ 23,7). SÂ umgeklappt gibt
  sin²θ₁₂ = 0,344 (+6,4σ). k526: Daten ziehen an keiner Setzung mehr als 1σ; θ₂₃ (+1,4σ) strukturell festgelegt.
- k527: m_W allein verlangt β = 0,549429 ± 0,000182. H305 widerlegt (Karte fast flach, keine Teichmüller-Geometrie).
- H306/H307: Prüf-Qubit im SWAP-Test, χ² = −4 ln F. H308: ganzes Register χ² = 9,14 bei acht Größen, p = 0,33; zählt nicht als Test.

### K10 — Ältere Stränge seit v4.10.0-r52 (Kurzfassung)
- Zählregeln (r52, r53, r67, r68): M nach Domagala–Lewandowski (γ_M = 0,237533), T nach ABCK (γ_T = ln 2/(π√3) = 0,127384),
  γ_L = γ_M/γ_T. Ein unitärer Boost ändert das Flächenspektrum nicht; Holst-Term und J_B liefern die Abbildung nicht (r31, r52).
  Zufallsabschätzung (r30): für zufälliges γ_L Wahrscheinlichkeit 0,018–0,023 für ≥ 3 Treffer; 37 frühere Herleitungsversuche
  scheiterten. H165 widerlegt: Σ 2β^{4j} = 1 erzwingt 1/√3.
- Turm der Hilbert-Shifts (r59): Stufen reell, Ellipse (U(1)), Hopf (SU(2)), Oktonionen (G₂, su(3)); bei 𝕊 neu nur S₃; Lesart.
  Vorzeichen des Oktantschritts = τε (Zeitrichtung × Umlaufsinn), über ℂ eine Konvention (r58).
- Familiensymmetrie (r60–r65): in der Albert-Algebra Familien-SO(3), von der Ladung zu A₄ gebrochen (H127). Drei G₂-stabile
  Kopien = drei Lesarten einer Generation, keine Massen (H138–H147). K = 1/(3 cos²θ) mit θ = π/4 als Fixpunkt von J (H148–H156);
  δ = 2/9 angepasst. Ladungsachse CT-003 Platzhalter; H162: zwei Ladungstypen (Links-/Rechtsmultiplikation).
- Leptonphase (r73, r74, r76): Versatz ist Drehwinkel φ (H221), beide Minima verschieben sich exakt um φ; Skala erklärt ihn nicht.
  det Y/μ³ = −½ + cos 3δ/√2 (H222); Zweig aus Z₆ = Z₃ × Z₂ mit √m ≥ 0 und N̂ reell (H245, eine von 128 Regeln, blind).
  H273: freie Sektoren driften zu π/12 und π/6, Mittel π/8; Atomuhren: |φ̇_Im| < 1,9·10⁻¹⁸ pro Jahr. H279 (Qiskit) w; H299 w.
- θ₁₂-Strang (r77, r78, r81): G_anti = Kantenströme ohne Umlauf (H254); Z01 eindeutig (H263); Stärke in führender Ordnung (H261,
  drei von drei blinden Varianten); SÂ: (X₀X₁)X₂ = −τ κ(ψ), 16 von 128 Vorzeichenmustern Symmetrien, Spektrum blind für s (H272);
  andere Orientierung verfehlt θ₁₃ um etwa 22σ. Spannung zu H242 (Â = −1) bleibt offen.
- OP2 (r79, r81): J = −L(e₈)R(e₈) = −G² − 5/4, Kompression D₋ mit D₋² = |k|² − K, Versatz ½ (Spinor-Holonomie); β_sym − ½ = 0,0494 =
  Rest von OP1. OP5 (r56, r57): additive Konstante fällt heraus, Λ = 3(1 − β²)H² zu einer Epoche; Kaskaden-Attraktor εβ²/3.
- OP5-Vermittler (r33–r54): massiver Spin-2-Vermittler, Kopplung und verlangsamte Ausbreitung gesetzt; Laborgrenze g_m² ≲ 10⁻²⁶.

### K11 — Heute zum Vergleich (ohne Testwert)
JUNO 2026 sin²θ₁₂ = 0,3036 ± 0,0064; DESI DR2 + CMB Σm_ν < 64,2 meV (95 %); PDG 2026 m_W = 80,3625 ± 0,0077 GeV,
m_τ = 1776,93 ± 0,09 MeV; DESI DR2 Ω_m = 0,2975 ± 0,0086. Keine dieser Messungen entscheidet eine Registerzeile.

---

## 8. Änderungsprotokoll dieser Karte
- 2.12.2026: Neufassung auf Stand v5.9.0 (Register v5-r05, Runden bis v5-r04, Tests bis H354). Die frühere Fassung (Kopfzeile „v5.8“,
  Inhalt v4.8.0 mit K1–K44 vom 20./21.10.2026) liegt in der Git-Historie; der Abschnitt zur Riemann-Arbeit entfällt.

## 9. Bewusst nicht enthalten
Riemann-Arbeit, Zeta-Nullstellen, GUE und Primon-Gas (kein Thema des Companion); historische Runden einzeln (siehe Companion);
Werte ohne Skript oder Runde als Quelle.
