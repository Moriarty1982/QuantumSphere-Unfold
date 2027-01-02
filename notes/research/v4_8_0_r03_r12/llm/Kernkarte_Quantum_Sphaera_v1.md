# Kernkarte Quantum Sphaera — Stand v5.18.0 (veröffentlicht 31.12.2026)

**Zuletzt veröffentlicht am 31.12.2026** · [Quantum Sphaera Companion v5.18.0](https://doi.org/10.5281/zenodo.25817907) · [Deutscher Preprint 0.17.0](https://doi.org/10.5281/zenodo.25823299) · [One Object, Three Frames 1.14.0](https://doi.org/10.5281/zenodo.25823243) · [What a Conclusion Rests On 1.11.0](https://doi.org/10.5281/zenodo.25823242)

Runde v5-r213 (H699) zeigt: Die Lorentz-Invarianz von m_tau wählt 6 phi als den einzigen skalar-kodierten Gamma-Kanal; PDG 2026 und die Koide-exakte Masse m_tau* wählen den 6-phi-Kanal gemeinsam eindeutig (v5-r224, H710). Die Spaltung zwischen Zählkanal (gamma_Z) und Massenkanal (6 phi) ist erzwungen und robust (H700–H702); die Restkette von OP1 bleibt offen: 7 lastentragende Setzungen, 0/7 herleitbar (v5-r208, H693), 4 weitere auf der Massenseite (v5-r228, H714). Die Beimischung rho* ist rein derivat (v5-r234, H720). Die sechs Zahlen, ein Bit und acht Setzungen bleiben unverändert. OP1 bis OP5, C5 und C6/T2 bleiben offen.

Grundlage sind die Companion-Quellen bis v5-r236 und die Tests bis H722. Register v5.16.0 unverändert. Siehe `notes/research/Seed_Liste.md` und `sources/research/parts/`.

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
[S] Zählregel S2 seit v5-r06/v5-r27 enger gefasst, bleibt Postulat: Leiter und Casimir-Fläche = Laplace-Moden der Hopf-Sphäre S³
(H362–H364); Fläche² = (j+½)² − ((1−w)/2)² mit Gewicht w der Kern-Moden (H471, Darstellung; Herleitung widerlegt); die Zahl 2 ist
hergeleitet (harmonische Moden des 2-dimensionalen Kerns, S6 und J_B, H474); gesetzt bleiben „M zählt nur den Kern“ (H475) und die
Seite (1 + J)/2 des lichtartigen Randes (H476). β = η bleibt gesetzt (v5-r07, v5-r08).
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
Seit v5-r10 folgt K = ⅔ exakt aus S1 und einem gesetzten Vorzeichen (β > 0 im Kernpotential, H386), der Wert ist nicht mehr angepasst;
Kompensator-Weggabel vom Bestand nicht entschieden (H388–H392), Strang Z2 angehalten. Darstellung K = ⅔ − N/(3a²), lichtartig in der
Ebene (1, J) (H471, Umschreibung). **Normale Ordnung** folgt aus K = ⅔, φ, S3 und N̂ reell (H357, trägt; Bit B3 gestrichen).
[S] Leptonwinkel **φ = 0,0395773** ist **gemessene Eingabe** (aus den Polmassen der geladenen Leptonen); kein Weg legt ihn fest
(H224–H236, H290–H294); φ ist ein fester Drehwinkel, keine Streuung. Zweigvorzeichen (größeres cos 3δ) folgt aus √m ≥ 0 und N̂ reell
(H245); N̂ reell bleibt gesetzt (H173, S11), mit zwei Rollen: Zweig und reelle Form (H413); keine Symmetrie gibt sie (H414);
die Zweig-Rolle ist nicht die relative Orientierung aus B4 (H470).
[M] H227 (festgeschrieben): normale Ordnung, m₁,₂,₃ = 0,379 / 8,808 / 50,11 meV, Σm_ν = 59,30 ± 0,24 meV, m_β = 8,87 meV,
m_ββ 1,29–4,00 meV; m_τ (Koide) = 1776,969 MeV (+0,43σ, nicht blind). Eingaben: φ, μ_e, μ_ν.

## 4. Neutrinomischung

[M] Baum TM1 (|U_e1|² = ⅔, sin²θ₁₂ = ⅓) plus Störung in der Ebene G_anti (gesetzt). Volles Modell (H261, H263, nachträglich):
sin²θ₁₂ = 0,30405, sin²θ₁₃ = 0,02180, sin²θ₂₃ = 0,49449, |δ_CP| = 101,5° (Register bis v5.14.0, Anteil λ = ⅔; der in v5-r83.3 erwogene Tausch Z4 auf 1/√2 mit 0,30288 / 0,02236 / 0,49410 / 102,0° ist nach Entscheidung des Autors vom 15.12.2026 nicht angewandt, nur aufgezeichnet), Vorzeichen offen. Lage a = −30° − φ/2, Stärke
κ = 2√(2/3)φ. Gesetzt: Störebene, Wörterbuch Kopie ↔ gegenüberliegende Kante („Kopie = Generation“), Kopien-Anteil ⅔ und
**SÂ** (Â = +1), gleichwertig mit der **Lage N** der Generationen (auf keiner Fano-Geraden; H293, H295). Für die Lage fand sich
kein Grund (H298–H300, Strang angehalten); die vierte Komplement-Richtung ist nur ein Etikett für S4 (H418). Messbare Form von SÂ:
|U_e1|² = 0,68078. Seit v5-r22/v5-r23: Die Störebene folgt aus der Zuordnung, Z4 und S3 (H450, H451; Bit B1 gestrichen); die Lage
a₀ = 30° ist keine Zahl mehr, sondern das Bit **B4** (Zuordnung Generation → Kopie, t ∈ ℤ₃, nur t = 0 im rückwärts bestimmten
Datenfenster, H454); B4 umfasst auch die relative Orientierung Re gegen Im (H460, H461); kein Mechanismus des Bestands wählt (H466, H467).
[S] Vorzeichen von δ_CP: H125 (Dixon-Wörterbuch, Setzung S1) sagt sin δ < 0; H325 gab relativ zur Zeitrichtung des eigenen Zweigs
sin δ < 0 (258,49°) unter drei Setzungen. Seit v5-r21/v5-r26 folgt im vollen Modell sin δ_CP = −0,97989 (258,49°) aus S6, S8 und B4
ohne S9 (H449, H468); Folgerung von Setzungen, rückwärts geprüft, nicht blind, nicht registriert. Bit B2 und S9 gestrichen (Entscheidungen
des Autors 5.12.2026); S1 aus H125 bleibt als Brückenaussage zur Quarkseite. Die Ein-Feld-Zeile H176 ist keine Stellung des vollen
Modells, sondern ein abgelöster Fit-Kandidat (k373, Quadrant 257,71°; ihr Vorzeichen ohne S9 offen, H469). Copy- und Dixon-Wörterbuch
haben in 𝕊 nicht zugleich Platz (H342).

## 5. Register v5.15.0 (Runde v5-r135, Stand 16.12.2026, in Vorbereitung)

**v5.15.0 (v5-r135): alle 27 Zeilen und alle Abhängigkeitszeilen von v5.14.0 unverändert, keine Berichtigung.** Z4 bleibt ⅔, Seed-Liste unverändert 6 / 1 / 8. Die Runden v5-r114 bis v5-r134 berühren keine Vorhersage. Frühere Register bleiben eingefroren und zählen als Test.

### Register v5.14.0 (Runde v5-r113, veröffentlicht 15.12.2026)

**v5.14.0 (v5-r113): alle 27 Zeilen und alle Abhängigkeitszeilen von v5.13.0 unverändert.** Der in v5-r83.3 angekündigte
Setzungstausch Z4 (λ = 1/√2) ist nach Entscheidung des Autors vom 15.12.2026 nicht angewandt (kein zwingender Grund: H569, weder ⅔ noch 1/√2
hergeleitet, 1/√2 nicht blind); Z4 bleibt ⅔. Die Werte mit 1/√2 (0,30288 / 0,02236 / 0,49410 / 102,0°) sind aufgezeichnet, nicht registriert. Seed-Liste unverändert 6 / 1 / 8. Frühere Register bleiben eingefroren und zählen als Test.

### Register v5.13.0 (Runde v5-r78, veröffentlicht 11.12.2026)

**v5.13.0 (v5-r78): alle 27 Zeilen und alle Abhängigkeitszeilen von v5.12.0 unverändert; keine neu, keine entfallen, keine Berichtigung;**
keine Eingaben-Beschreibung nachgezogen; Seed-Liste unverändert 6 / 1 / 8. Neu festgehalten, nicht registriert: das dreibeinige ε* = 0.240736559995722
ohne dokumentierte Skala (k811) und die Stelle-/Bomben-/Zielfüllungs-Erkundungen (k771–k813, OP1 offen). Die Maschinenkonstanten sind unabhängig
verifiziert: SymPy 23/23 PASS (k807, k808), Wolfram 10/10 PASS (check1–check5); zwei Dokumentations-Berichtigungen (v5-r70) berühren keine Registerzeile.
Für Messungen vor der Veröffentlichung von v5.13.0 gilt das Register v5.12.0, dessen Beschreibung unten steht (Tabelle der Zeilen unverändert).

### Register v5.12.0 (Runde v5-r43, Stand 7.12.2026, in Vorbereitung)

**v5.12.0 (v5-r43): alle 27 Zeilen und alle Abhängigkeitszeilen von v5.11.0 unverändert; keine neu, keine entfallen, keine Berichtigung;**
nur Beschreibungen der Eingaben nachgezogen (Z1 = γ_M/γ_T mit eingefrorenem Zustand derselben Leiter, H519, H528; ½ ln 3 bleibt
Alternativlesart; „nur Ströme“ bleibt Wahl; OP5-Erkundung ohne Wert). Seed-Liste unverändert 6 / 1 / 8. Für Messungen vor der
Veröffentlichung von v5.12.0 gilt das Register v5.11.0, dessen Beschreibung unten steht (Tabelle der Zeilen unverändert).

### Register v5.11.0 (Runde v5-r28, Stand 5.12.2026)

26 von 27 Zeilen von v5.10.0 unverändert, ebenso alle Abhängigkeitszeilen; keine neu, keine entfallen. **Eine Zeile im Wortlaut
berichtigt** (Grund: Fehler, v5-r26.2, H469): Quadrant von δ_CP aus H176 mit H125 „≈ 282°“ → „≈ 258°“ (282° war der Arkussinus-Quadrant
360° − 77,7°; Wert der Ein-Feld-Form 257,71°). Ältere Register (r75, r80 + r81.8, r85 + r86.14, v5-r05, v5-r18) bleiben sichtbar; als
Test zählt die vor der Messung festgeschriebene Version (für Messungen vor v5.11.0 das Register v5.10.0).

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
| δ_CP | ±77,7° (H176) mit sin δ < 0 (H125) ≈ 258° (berichtigt, vorher 282°); volles Modell 101,5°, mit H125 ≈ 258,5° | Betrag angepasst/hergeleitet, Vorzeichen gesetzt (Zeilenwortlaut); im vollen Modell Folgerung aus S6, S8, B4 (nicht registriert) |
| Ω_m | β_sym² = 0,30185 (nur heute, Ausweg a) | gesetzt (H96) |
| sin²θ₁₂ cos²θ₁₃ = Ω_m | Gleichheit beider Stellen | gesetzt (H112) |
| m_W | 80,3615 ± 0,0018 GeV (Zählpostulat) | gesetzt, nachträglich (H15) |
| m_τ | 1777,134 MeV (H102) gegen Koide 1776,969 MeV | nachträglich / hergeleitet |
| Flächenschritte | ΔA = 4 ln 2 ℓ_P² (unter V1), Frist 31.12.2028 | gesetzt (H105) |

Geänderte Beschreibungen in v5.9.0 (v5-r05, kein Wert): γ_L als M gegen M̄ (Fehler der Benennung, v5-r01); Vorzeichen δ_CP weiter nicht festgelegt
(H324–H326); Ω_M = β² nur heute (H319, H323); K = ⅔ als Lesart fest unter X (H311, H317, H322); drei Generationen, vierte widerlegt,
kein steriles Singulett (H339, H340).
Geänderte Beschreibungen in v5.10.0 (v5-r18, kein Wert): Massenordnung folgt aus K = ⅔, φ, S3 und N̂ reell (H357); Seed-Liste als
Buchführung (damals 7 Zahlen, 2 Bits, 9 Setzungen); S2 enger gefasst; K = ⅔ aus S1 und einem Vorzeichen; N̂ reell mit zwei Rollen;
vierte Richtung als Etikett für S4; Vorzeichen δ_CP als Bit B2 getrennt von S4 (H419); Ladungsachse e₈ hergeleitet, CT-003 ein Bit.
Geänderte Beschreibungen in v5.11.0 (v5-r28): Vorzeichen von sin δ_CP folgt aus S6, S8, B4 (B2 gestrichen); Seed-Liste 6 / 1 / 8
(Entscheidungen des Autors); S2 als Gewicht w; K = ⅔ in der Ebene (1, J); S11 gegen B4 (H470); B4 = Zuordnung und relative Orientierung.
Neu festgehalten, nicht registriert: H347 und H358 (rückwärts bestimmt), Seed-Landschaft H417 (ohne Maß keine Vorhersage), Graviton
H412, Vorzeichen δ_CP im vollen Modell ohne S9 (H468), H176 als abgelöster Fit-Kandidat (H469), Energie-Leck M↔T (H436–H445, keine Skala).
**Außerhalb des Registers (Regel des Autors):** Vermutung H333 vom 1.12.2026: K_Down = ¾, K_Up = 8/9 bei μ = M_Z; gemessen
K_Down = 0,74889 ± 0,00046 (−2,4σ), K_Up = 0,88743 ± 0,00096 (−1,5σ), p = 0,017 (in Spannung); nachträglich, kein Mechanismus;
entschieden, wenn eine Unsicherheit halbiert ist, spätestens 31.12.2030; Brüche und Maßstab werden nicht nachgestellt.
Ebenfalls nicht registriert: m_W 80,3572 GeV (½ ln 3), sin δ < 0 nach H325, |U_e1|² = 0,68078.

## 6. Stand der offenen Probleme und Setzungen

- **OP1** Herkunft von β_sym (Zählpostulat herleiten). **OP2** selbstadjungierter Dirac-Operator auf dem antisymmetrischen Sektor;
  H270/H274: existiert ohne frühere Arbeit, Spektralversatz ½, nicht β_sym. **OP3** zulässige Übergänge, drei Generationen, Phase
  und Vorzeichen der Leptonphase. **OP4** Mischungswinkel von Neutrinos und Quarks. **OP5** Vakuumbilanz, Λ, Materiequelle der
  Geometrie; Λ ist im Bestand eine Eingabe (r56). Alle offen; C5 und C6/T2 offen.
- **Seed-Liste** (Maßstab seit H347, Stand 5.12.2026; gilt für Leptonen, Bosonmassen und Ω_m, ohne Quarks): **6 Zahlen** Z1 β_sym
  (über S2 gesetzt), Z2 K = ⅔ (gesetzt), Z3 φ (Messzahl), Z4 λ = ⅔ (gesetzt; Tausch auf 1/√2 aus v5-r83.3 nicht angewandt, Entscheidung des Autors 15.12.2026), Z6 m_τ und Z7 Δm²₃₁ (Messzahlen); **1 Bit** B4
  (Zuordnung Generation → Kopie, t ∈ ℤ₃, mit relativer Orientierung; gesetzt); **8 Setzungen** S1 Frame-Gleichberechtigung (Postulat),
  S2 Zählregel (Postulat), S3 Bäume π/6 und π/12 mit gemeinsamem Versatz, S4 SÂ ⇔ Lage N, S6 c ≠ 0 mit Zeit = Fluss von c·G und
  positiver Frequenz, S8 ℂ-lineares Wörterbuch, S10 Strom beim Spalten im Mittel erhalten, S11 N̂ reell.
- **Weggefallen:** B3 (hergeleitet, H357), S7 (folgt aus S6, H404), S5 (H405, H406); durch Entscheidung des Autors am 5.12.2026
  nach den Tests gestrichen: B2 (nach H449), B1 (nach H450/H451, Doppelzählung), S9 = S1 aus H125 (nach H468/H469, Brückenaussage
  zur Quarkseite); Z5 (a₀ = 30°) als Bit B4 geführt (nach H454, Umordnung, keine Herleitung).
- **Weitere benannte Setzungen der Registerzeilen:** Brannen-Form/H99, G_anti, Wörterbuch Z01, Anteil ⅔, V1 (H105), Ω_M = β² (heute),
  CT-004. **Gemessene Eingaben:** φ, μ_e, μ_ν, Polmassen, Δm², m_Z, Mischungsdaten. **Konvention:** Achse b_S (r83).
- **Angehaltene Stränge** (Autor): Grund für die Lage der Generationen (30.11.), Higgs-Bild H301–H303 (1.12.), β_sym läuft (H323,
  1.12.), Quark-Koide H335–H338 (2.12.), Grund für β aus dem Ring (2.12.), Drei-Kopf-Maschine H309/H310, Grund für (k+1)² und die
  Tiefe (v5-r07), Strang Z2 (3.12., v5-r10), Strang W (3.12., v5-r11), Strang S11 (H414, v5-r15), Selbststabilisierung (4.12., H416).
  Ruhend: φ, Wandbild für β_sym (v5-r08), Graviton über Licht (4.12., H412).
- **Keine Herleitung** von β, einer Masse, eines Mischungswinkels oder Λ in den Runden v4.10.0-r60 bis v5-r05. In v5-r06 bis v5-r27
  ist keiner der Zahleneinträge der Seed-Liste hergeleitet worden; v5.10.0, v5.11.0 und v5.12.0 bringen keine neue Vorhersage. Hergeleitet
  wurden Struktur und Vorzeichen (Massenordnung H357; Vorzeichen von δ_CP als Folgerung von Setzungen, nicht blind, H468). Keine
  Messung hat bisher eine Registerzeile entschieden.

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
H351 tt (negativ) · H352, H353 tt · H354 w · H347 tt · H355, H356 tt · H357 t · H358 w · H359–H364 tt · H365, H366 w · H367–H372 tt ·
H373 w · H374–H376 tt · H377 w · H378–H380 tt · H381 w · H382–H384 tt · H385 w · H386–H389 tt · H390 w · H391 tt · H392 E · H393 w ·
H394–H397 tt · H398, H399 w · H400, H401 tt · H402 w · H403 tt · H404 t · H405 tt · H406 t · H407 w · H408 E · H409, H410 tt ·
H411–H416 w · H417, H418 tt · H419 w · H420–H423 tt · H424 w · H425, H426 tt · H427, H428 w · H429 tt · H430 t · H431–H433 w ·
H434, H435 tt · H436–H438 w · H439–H441 tt · H442 w · H443–H447 tt · H448 w · H449, H450 tt · H451 t · H452, H453 w · H454 tt ·
H455–H457 w · H458, H459 tt · H460 w · H461 tt · H462–H467 w · H468 tt · H469, H470 w · H471 w (Herleitung; Darstellung trägt) ·
H472 tt · H473 w · H474 tt · H475, H476 w · H477 tt.

---

## 7. Einzelheiten nach Strängen

### K1 — Versionen und Runden
- Releases: v5.6.0 (28.11., erstes datiertes Register r75), v5.7.0 (29.11., r76–r81, Register r80 + r81.8), v5.8.0 (30.11., r82–r86,
  Register r85 + r86.14), v5.9.0 (2.12., v5-r01–v5-r05), v5.10.0 (4.12., v5-r06–v5-r18), v5.11.0 (5.12., v5-r19–v5-r28), v5.12.0 (7.12., v5-r29–v5-r43), v5.13.0 (11.12., v5-r44–v5-r78), v5.14.0 (in Vorbereitung, v5-r79–v5-r113). Begleitend Preprint (de), „One Object, Three Frames“ (en),
  QAM-Paper; je Version gegenseitig verlinkt, mit Register und Anhang „Änderungen je Version“.
- Rundenzählung: v4.9.0-r01–r86, v4.10.0-r01–r86 (`v4100-post-release-layers.tex`), ab 30.11.2026 v5-rNN in
  `v5-research-layers.tex` (Label `sec:v5-rNN-…`, Ordner `notes/research/v5_rNN_<thema>/`).
- **Post-v5.18.0, 02.01.2027 (Arbeitsvermerk, vor dem nächsten Release vollständig nachzuziehen):** H724/v5-r238 (OP2-D1-Audit und Active-Core-Korrektur) sowie H725/v5-r239 (OP1-Z1-Tensor- und M-Punkt-Audit; widerlegt nur für die geprüfte Herleitungsroute) sind nach der Veröffentlichung dokumentiert. PR #1193 Merge `8f11fd07fd8d521692322ca9b624d540a3dc90bd`, Issue-Sync-Fix PR #1194 `766b77c58232eeea8000b33c50be1e70dcc86025`, Artikel-Nachzug PR #1195 `0aca490b603795475e6028ec17c3b55bdcaffe65`. QAM H725 `continue` (`f49162e8608ef5f9`/`ED459197`), unabhängige mpmath-Gegenprobe erfolgreich, vollständige Wolfram-Gegenprobe offen. Seed 6/1/8 und Register v5.16.0 unverändert; OP1–OP5, C5 und C6/T2 bleiben offen. Nächste freie Nummern: H726, k1001, v5-r240. Keine neue öffentliche Version und keine neuen DOIs; nichts veröffentlicht.
- v5-r01: Korrektur des Chiralitätsbeweises (Rang 4 auf ℂ⊗𝕆, Ladungen 0, ⅓, ⅔, 1 mit Farbdimensionen 1, 3, 3, 1; Tr Y³ = 8 Tr y³;
  Vorzeichen-Permutations-Argument gehört zu r60), γ_L als M gegen M̄, äußere Konjugation ϑ (J ↦ −J, Q ↦ 1 − Q, T₃ ↦ −T₃),
  Einheiten der Wirkung und der OP5-Auslesen, Lean `QSFormal.Ladungen` (trY3 = ±324 in Einheiten 6³ ist Tr y³ = ±3/2).
- v5-r02: H335–H338 (Frame-Tausch auf dem farbigen Block). v5-r03: H341–H346, H348–H354 (Wörterbücher, Zeit, HC als Schritt in die
  Tiefe, Zwei-Sonden-Bild, Ring, Hopf-Schicht). v5-r04: H311–H334, H339, H340. v5-r05: Register v5.9.0.
- v5-r06 (H347, H355–H367): Seed-Liste als Maßstab; normale Ordnung hergeleitet (H357, B3 gestrichen); HC-Gewichte aus Stromerhaltung
  (S10, H359); Zählregel auf der Hopf-Sphäre S³ (H360–H367).
- v5-r07 (H368–H376): Tiefe = ln r, Wand zu M und Kern; Massenwand von G (Raten 3/2, ½); β = η bleibt gesetzt.
- v5-r08 (H377, H378): Wandfluss längs x₈ widerlegt; S11 und S4 sind zwei Setzungen.
- v5-r09 (H379–H381): K = ⅔ als faire Hälfte des Kerns (K = λ ⇔ 45°); Viertelphase W, Sonden-Koframe (Erkundungen).
- v5-r10 (H382–H392): W-Vermittler, Kompensator-Familie (Klein-Gruppe), K = ⅔ aus S1 und einem Vorzeichen (H386); Berichtigung zu
  H390; Strang Z2 angehalten. v5-r11 (H393–H403): Lesarten (I)/(II) von W unverträglich; Strang W angehalten.
- v5-r12 (H404–H406): Seed-Liste von 11 auf 9 Setzungen (S7 folgt aus S6, S5 entfällt). v5-r13 (H407–H411): Ladungsachse e₈ aus der
  Uhr, CT-003 auf ein Bit verkleinert; Berichtigungen zu H406, H409, H410.
- v5-r14 (H412, H413): Graviton über Licht ausgeschlossen (ruht); S11 mit zwei Rollen. v5-r15 (H414, H415): S11 = Wahl des Trägers s,
  Strang angehalten; S10 und S2 nur bei m = 0 verträglich. v5-r16 (H416, H417): Selbststabilisierung widerlegt; Seed-Landschaft
  (85 Welten, ohne Maß keine Vorhersage). v5-r17 (H418–H420): vierte Richtung = Etikett für S4; Lage und δ getrennte Bits.
- v5-r18: Register v5.10.0 (alle 27 Zeilen unverändert).
- v5-r19 (H421–H440): vierter Bereich, Bit B2 = R∘K, Klasse des geladenen Sektors hergeleitet (H430, trägt); Energie-Leck M↔T
  (Dualitätsdrehung unsichtbar, keine Skala). v5-r20 (H441–H445): Leck auf Spinor-Ebene (chirale Drehung = Dualitätsdrehung,
  Masse = Sprungamplitude, Ladung sieht den Sprung nicht, Dipol-Bindung abstoßend).
- v5-r21 (H446–H449): Reihenfolge der Re-Phasen aus S6, S8, H263 mit Prüfgleichung und Lesart C1, Spannung κ aufgelöst; B2 gestrichen.
- v5-r22 (H450, H451): Ebene = S₃-Dublett von G_anti, Versatz-Lesart aus Z4 und S3; B1 gestrichen.
- v5-r23 (H452–H454): Lesart C1 und Klasse j ohne Z5 nicht festgelegt (widerlegt); Z5 als Bit B4, t ∈ ℤ₃.
- v5-r24 (H455–H459): kein Sektor-Transport legt t fest; Feld-Lesart t = 2 ausgeschlossen, t = 0 rückwärts bestimmt; B4 echte Setzung.
- v5-r25 (H460–H467): relative Orientierung hinter B4; nur H461 trägt teilweise; B4 = Wahl eines relativen S₃-Elements.
- v5-r26 (H468, H469): Vorzeichen δ_CP ohne S9; S9 gestrichen (Brückenaussage zur Quarkseite); Berichtigungen zu H458 und zum
  Quadranten des Registers v5.10.0.
- v5-r27 (H470–H477): S11-Zweig ≠ B4; S2 als konformes Gewicht w, Zahl 2 hergeleitet (H474), „nur der Kern“ gesetzt; Zeit sperrt nur
  den Abstieg in HS(0) (H473); zwei Stufen mit gemeinsamer Zeit, drei Kopien ab ℍ (H477).
- v5-r28: Register v5.11.0 (26 von 27 Zeilen unverändert, Quadrant berichtigt).
- v5-r29–v5-r32 (H478–H511): Wand zu M und Einbahn, zwei Lesarten von β (½ ln 3), volle Massenmatrix, „nur Ströme“ (Wahl, nicht hergeleitet).
- v5-r33–v5-r41 (H512–H517, H524–H527, H529, Punkte 39–66): Erkundung „Frames im flachen Vier-Sektoren-Bild“, OP5-Sonden-Lauf, Nullteiler-Wörter, Takt W_k; zweite Zählung hinter γ_L (H518–H522 widerlegt), μ ≈ ¾ (H523, H525 widerlegt); OP5 bleibt offen.
- v5-r42 (H528, trägt teilweise): Auftauen der S2-Leiter; Wortlaut Z1, nur umbenannt.
- v5-r43: Register v5.12.0 (alle 27 Zeilen unverändert, keine Berichtigung).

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
- 7.12.2026: Nachgezogen auf Stand v5.12.0 (in Vorbereitung): Register v5-r43 (unverändert), Runden bis v5-r42, Tests bis H529, Seed-Liste 6 / 1 / 8. Der Frage-Antwort-Datensatz steht noch auf v5.9.0.
- 5.12.2026: Nachgezogen auf Stand v5.11.0 (bei v5.10.0 versäumt): Register v5-r28, Runden bis v5-r27, Tests bis H477, Seed-Liste
  6 Zahlen, 1 Bit, 8 Setzungen; Abschnitte 2–7 ergänzt, Abschnitt 5 umgestellt. Der Frage-Antwort-Datensatz steht noch auf v5.9.0.
- 2.12.2026: Neufassung auf Stand v5.9.0 (Register v5-r05, Runden bis v5-r04, Tests bis H354). Die frühere Fassung (Kopfzeile „v5.8“,
  Inhalt v4.8.0 mit K1–K44 vom 20./21.10.2026) liegt in der Git-Historie; der Abschnitt zur Riemann-Arbeit entfällt.

## 9. Bewusst nicht enthalten
Riemann-Arbeit, Zeta-Nullstellen, GUE und Primon-Gas (kein Thema des Companion); historische Runden einzeln (siehe Companion);
Werte ohne Skript oder Runde als Quelle.
