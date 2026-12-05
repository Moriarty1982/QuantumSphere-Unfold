# Vorab H469 · Folgt das Vorzeichen von sin δ_CP in der Ein-Feld-Zeile H176 ohne S9 aus dem Bestand?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k699 (Python), Gegenprobe k699b (Wolfram). Ordner `h176_vorzeichen_h469/`.
Auftrag des Autors (Karte nach H468: „Erst Ein-Feld-Zeile H176 prüfen“).

## Frage
H468 (trägt teilweise): Im vollen Modell folgt sin δ_CP < 0 ohne S9 aus S6, S8 und B4. Vorbehalt: Die ältere Register-Zeile „δ_CP ±77,7° (H176) /
sin δ < 0 (H125)“ ist die Ein-Feld-Form aus k373/H176 (Störung κ = tan x in Richtung (K₁+K₂)/√2, x = 0,04478); ihr Vorzeichen folgt ohne S9
nur, wenn man die S8-Ablesung der Kette (s, sign δ_e) = (−1, −1) auf diese Form überträgt, für die sie nicht hergeleitet ist.
**Hypothese:** Die Ein-Feld-Form ist eine Stellung des vollen Modells (H261–H268: Lage a = −30° − x/2, Stärke κ = 2√(2/3)·x, Kopie ↔ Kante);
es gibt eine explizite Abbildung (x, Richtung, Vorzeichen) ↦ (a, κ, t, ε, s_b), unter der das Vorzeichen von x und damit von sin δ durch B4, S6 und S8
festgelegt ist. Dann braucht auch die Ein-Feld-Zeile S9 nicht.

## Teile
- A: Die Störung der Ein-Feld-Form (Matrix iκ·(K₁+K₂)/√2 bzw. Bauform aus k373/H176) und die Störung des vollen Modells in Z01 (H261/H263, Lage a(φ)) in derselben Basis schreiben; prüfen, ob die Richtung (K₁+K₂)/√2 einer Lage a des vollen Modells entspricht (welches a, welche Kopie).
- B: Abbildung der Parameter: x (H176) gegen φ und κ (voll); Vorzeichen von x gegen (t, ε, s_b). Vergleich der PMNS-Matrizen (|U|, J) beider Formen bei der zugeordneten Stellung, führende Ordnung und exakt.
- C: Unter B4 (t = 0), S6, S8 das Vorzeichen von x bestimmen, ohne S9; Wert von sin δ und δ (Quadrant, vgl. „≈ 282°“ gegen 257,71°).
- D: Kontrolle: Gegenvorzeichen von x entspricht dem B2-Partner (s_b = −1) oder −G; im Bestand unter S6, S8, H263 nicht erreichbar (H449)?

## Kriterien
- K1: Es gibt eine explizite Abbildung Ein-Feld-Form → Stellung des vollen Modells, unter der die Störrichtungen übereinstimmen (Rest < 1e-12 in der Richtung, Wolfram exakt).
- K2: Unter dieser Abbildung legen B4, S6, S8 das Vorzeichen von x fest, ohne S9 und ohne Übertragung der S8-Ablesung als neue Lesart.
- K3: Das so bestimmte Vorzeichen gibt sin δ < 0 (wie die Registerzeile mit H125).
- K4 (Kontrolle, zählt nicht): Die PMNS-Größen beider Formen stimmen in führender Ordnung in x überein (gleiche Größenordnung der Abweichung wie zwischen H176 und Register-Zeile full model).

## Urteilsregel
- trägt: K1–K3 ⇒ Vorbehalt aus H468 entfällt; Vorschlag, S9 ohne Vermerk zu streichen (6 Zahlen, 1 Bit, 8 Setzungen); Entscheidung beim Autor.
- trägt teilweise: K1 nur in führender Ordnung (Richtung gleich, Beträge nicht exakt) und K2, K3 erfüllt ⇒ Streichung mit kleinem Vermerk („Ein-Feld-Form = führende Ordnung des vollen Modells“).
- widerlegt: keine Abbildung (K1 verletzt) oder Vorzeichen von x frei bzw. sin δ > 0 (K2/K3 verletzt) ⇒ die Ein-Feld-Zeile bleibt vorzeichenoffen; S9 bleibt bis zur Entscheidung des Autors, Vermerk „Ein-Feld-Zeile durch das volle Modell abgelöst“ für die nächste Runde.
Seed-Eintrag, den der Test senken könnte: S9 (über den Vorbehalt aus H468).

## Vorwissen geprüft
H468 (`s9_doppelzaehlung_h468/`, Vorbehalt (a), Quadrant „≈ 282°“ = 360° − 77,7°), H176 (`mischung_h176/`, Vorab 06f0743, x = 0,04478, δ = ±77,7°), k373 (Richtung (K₁+K₂)/√2,
45° zwischen den Baum-Eigenrichtungen, senkrecht zur TM1-Spalte), H175 (K₁, K₂), H261 (κ = 2√(2/3)x, Lage a = −30° − x/2), H263 (Kopie ↔ Kante), H265/H268
(volles Modell), H449 (Partner nur mit −G oder anderer Zuordnung), H325 (Vorzeichen relativ zur Zeitrichtung), Register v5.10.0 Zeilen 39/40.

## Blindheit
Teilweise nicht blind: H261 ist aus der Ein-Feld-Form entstanden, eine Zuordnung der Richtungen ist zu erwarten. Offen sind, ob sie exakt ist (K1) und ob
das Vorzeichen von x unter der Zuordnung ohne neue Lesart festliegt (K2).
