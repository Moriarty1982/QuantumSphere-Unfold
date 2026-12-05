# Vorab H470 · Ist die Zweig-Rolle von S11 (σ_Re = σ_Im) dieselbe Wahl wie die relative Orientierung in B4?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k700 (Python), Gegenprobe k700b (Wolfram). Ordner `s11_zweig_b4_h470/`.
Auftrag des Autors (Karte nach v5-r26: „S11-Zweig gegen B4 prüfen“).

## Frage
S11 (N̂ reell aus den Brannen-Wurzeln) hat nach H413 zwei Rollen: **Zweig** (gleichwertig zu σ_Re = σ_Im aus H378: dieselbe Orientierung der
Flavor-Algebra in beiden Sektoren, sign sin 6δ_ν = sign sin 6δ_e, wählt π/6 − φ) und **reelle Form** (gleichwertig zur CP-Bedingung G = 1, wirkt
auf θ₁₃, θ₂₃, δ_CP; H414: keine antilineare Symmetrie des Bestands gibt G = ±1). H460–H467 rechnen die relative Orientierung σ_rel = ε_R·ε_I
(Drehsinn der Phase an den Richtungen des Tripels) zu B4 („ein g für beide Sektoren“, H461; B4 = Wahl eines relativen S₃-Elements, H466).
**Hypothese:** σ_Re = σ_Im (H378) und σ_rel = +1 (H461) sind dieselbe Aussage. Dann ist die Zweig-Rolle von S11 in B4 schon enthalten
(Doppelzählung innerhalb der Liste), und S11 schrumpft auf die reelle Form (G = 1).

## Teile
- A: Beide Orientierungen in denselben Bestandsfeldern definieren: σ_X nach H378 (Vorzeichen der Projektion bzw. sign sin 6δ_X, Skript aus `zweig_lage_h378/`) und ε_X nach H461 (`hand_g_orientierung_h461/`, k691). Je Sektor die Beziehung σ_X = f(ε_X, …) über alle Konfigurationszeilen bestimmen (Lagen N und G, Kopien, j, Händigkeit, Zweig ±φ).
- B: Prüfen, ob σ_Re·σ_Im = σ_rel in allen Zeilen gilt (exakt), oder ob ein weiterer Faktor (Lage, j, Zweig, s_b) dazwischen steht.
- C: Unter B4 (Z01: t = 0, ein g, j = 0) und S6, S8 ohne die Zweig-Rolle von S11 den Zweig bestimmen: folgt π/6 − φ (nicht π/6 + φ)?
- D (Kontrolle): Folgt unter B4 auch die reelle Form (G = 1)? Erwartung nach H414: nein.

## Kriterien
- K1: Eine exakte Beziehung σ_X ↔ ε_X je Sektor ist angegeben (alle Zeilen, Wolfram exakt).
- K2: σ_Re = σ_Im ⇔ σ_rel = +1 in allen Zeilen, ohne zusätzliche Lesart.
- K3: Unter B4, S6, S8 folgt der Zweig π/6 − φ ohne die Zweig-Rolle von S11.
- K4 (Kontrolle, zählt nicht für „trägt“): reelle Form unter B4 nicht erzwungen (H414 bestätigt) — oder doch erzwungen (dann eigener Befund).

## Urteilsregel
- trägt: K1–K3 ⇒ Zweig-Rolle von S11 ist in B4 enthalten; S11 wird auf die reelle Form (G = 1) verengt. Zahl der Einträge bleibt 8 (S11 bleibt mit einer Rolle); falls K4 zeigt, dass auch G = 1 aus B4 folgt, Vorschlag, S11 zu streichen (Entscheidung beim Autor).
- trägt teilweise: K1, K3 erfüllt, K2 nur mit einem benannten Zusatzfaktor (z. B. Lage oder s_b) aus dem Bestand ⇒ Verengung mit Vermerk.
- widerlegt: K2 verletzt (die beiden Orientierungen sind verschiedene Größen) oder K3 verletzt ⇒ S11 bleibt mit beiden Rollen.
Seed-Eintrag, den der Test berührt: S11 (Verengung; Zahl sinkt nur, falls K4 auch G = 1 liefert).

## Vorwissen geprüft
H378 (`zweig_lage_h378/`: σ_Re = σ_Im wählt π/6 − |φ|, neue Regel, S8 legt nur i fest), H413 (`s3_s11_rand_h413/`: zwei Rollen von S11), H414 (`s11_cp_g1_h414/`:
keine antilineare Symmetrie gibt G = ±1), H416 (keine Dämpfung wählt S11), H245 (`z6_zweig_h245/`: S11 + S3 legen π/6 − φ fest), H460 (`psi_drehrichtung_h460/`),
H461 (`hand_g_orientierung_h461/`: σ_rel = b_R·b_I unter +G, +1 ⇔ ein g = B4), H466 (relatives S₃-Element), H293 (Im-Lage, Orientierung +1), Strang S11 vom Autor
angehalten (v5-r15) — hier nur die Abgrenzung zu B4, kein neuer Versuch, G = 1 herzuleiten.

## Blindheit
Teilweise nicht blind: H378 und H461 beschreiben beide eine „gleiche Orientierung beider Sektoren“. Offen sind, ob die Größen exakt übereinstimmen (K2)
und ob der Zweig ohne S11 aus B4 folgt (K3).
