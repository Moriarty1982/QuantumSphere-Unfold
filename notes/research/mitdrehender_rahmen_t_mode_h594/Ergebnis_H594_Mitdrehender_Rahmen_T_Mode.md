# Ergebnis H594 (k867): Die Mode negativer Energie im mitdrehenden Rahmen ist nicht die T-Mode der Stelle

**14.12.2026. Vorab-Notiz `Vorab_H594_Mitdrehender_Rahmen_T_Mode.md` (Commit 1f21ed1c, vor der Rechnung; Teil a exakt und nicht blind, Teil b im Kern
nicht blind, Teil c blind im Raster und in M2, Teil d Wortlaut). Skript `k867_test_h594.py`, Ausgabe `k867_out.txt` (20 PASS, 0 FAIL). Ein fehlerhafter Lauf
ist behalten: `k867_out_lauf1_fehlerhaft.txt` (Fehler im Prüfcode: falsches Vorzeichen im Ansatz der Testlösungen a3, Normierung M = 2 in c7 nicht berücksichtigt,
in c5 nur eine der zwei Wurzeln geprüft; die Rechnung selbst unverändert). Gegenprobe `k867b_gegenprobe.wl`, Ausgabe `k867b_out.txt` (Wolfram, lief, W1–W9).**

**Urteil: widerlegt.** H594a erfüllt (exakt, zwei Werkzeuge, nicht blind); H594b nicht erfüllt; H594c nicht erfüllt (blind); H594d nicht erfüllt. Für OP1 negativ:
das negative Energie-Vorzeichen der T-Mode bleibt gesetzt (H77 Lesart B), u² = 0 bleibt gesetzt.

## Befunde
**Teil a (exakt, nicht blind).** Ein freies komplexes Feld mit Ω = √(k² + m²) hat im mitdrehenden Rahmen ψ = e^{iωt}φ je Impulsmode die Energie
E_rot = E_lab − ωQ = (Ω − ω)N₊ + (Ω + ω)N₋ (Eigenfrequenzen ±(Ω − ω), ±(Ω + ω); Jacobi-Integral = E_lab − ωQ exakt). Die mitlaufende Mode N₊ hat
E_rot = 2c²Ω(Ω − ω), negativ genau für Ω < ω; numerisch genau eine Mode negativer Krein-Signatur genau dort (Raster ohne entartete Punkte). Als zweidimensionales
lineares Hamiltonsystem ist sie durch (Frequenz ν = ω − Ω, Krein-Zeichen −1) bestimmt und damit symplektisch gleich dem Lesart-B-Oszillator L = −½(q̇² − ν²q²).
Bis hierher ist „ein Oszillator negativer Energie“ ohne Setzung da, aber nur relativ zur frei gewählten Rate ω; im Laborrahmen ist dieselbe Mode positiv (wie H592).

**Teil b (Dispersion, nicht erfüllt).** ν(k) = ω − √(k² + m²): d(ν² − k²)/dk = −2ωk/Ω ≠ 0, also keine Identität ν² = k² − m_T². ν fällt mit k (dν/dk = −k/Ω),
die T-Mode aus H77 steigt (dω_T/dk = k/ω_T). Das negative Band ist kompakt (0 ≤ k < √(ω² − m²), es endet an der Bandkante ν = 0), die laufenden T-Moden sind nach
oben offen (k > m_T). Gleichheit bei gleichem m nur an einem isolierten Punkt Ω_iso = (ω² + 2m²)/(2ω), also k² = (ω⁴ + 4m⁴)/(4ω²), der an der frei gewählten Rate
ω hängt (kein Strukturtreffer).

**Teil c (Deckel, blind, nicht erfüllt).**
- *M1g* (M1 plus ruhende Rang-1-Kopplung g(Re φ)², Form wie V₂ aus H592): Dispersion (A + g − ν²)(A − ν²) − 4ω²ν² = 0 mit A = Ω² − ω². Diskriminante in ν²
  exakt g² + 8gω² + 16ω²Ω² (Wolfram gleich), für g > 0 strikt positiv: kein doppeltes ν² ≠ 0, also kein Krein-Zusammenstoß bei ν ≠ 0 (Raster 1200 Punkte,
  kleinster Abstand der ν²-Wurzeln 0,24). Jordan-Blöcke nur bei ν = 0, an der Bandkante Ω = ω (bzw. A = −g): Nullmode mit linearem Wachstum (Jordan-Form exakt,
  beide Werkzeuge). Zwischen ω² − g < Ω² < ω² ist ein ν² < 0: exponentielles Wachstum (H74-artige Instabilität, kein Deckel; 170 von 1200 Rasterpunkten).
- *Kontrolle g < 0 (Vorzeichen gegen η > 0):* nur dort ein Krein-Zusammenstoß bei reellem ν ≠ 0, genau bei g = 4ω(√(ω² − Ω²) − ω), also nur im negativen Band
  und an der frei gewählten Rate ω (Beispiel k = 0, m = ½, ω = 1: g = −4 + 2√3, ν² = 0,98205). Die andere Wurzel g = −4ω(ω + √(ω² − Ω²)) gibt ein doppeltes
  ν² < 0 (Rand zweier imaginärer Paare).
- *M2* (selbstkonsistent, V = m²|ψ|² + λ|ψ|⁴, Hintergrund ω² = m² + 2λf² exakt Lösung): die Fluktuationen sind M1g mit A = k² (Goldstone) und g = 4λf² > 0;
  E_rot = ẋ² + ẏ² + (k² + 4λf²)x² + k²y² ≥ 0. Keine Mode negativer Energie: der Hintergrund minimiert E − ωQ. Jordan nur bei k = 0, ν = 0 (Goldstone).
- *M3* (HC am Lichtpunkt, H592): dort gibt es Moden negativer E_rot, sie laufen nie in einen V₂-gekoppelten Jordan-Block (H592 Teil b); kein Nachtrag gerechnet.
- *Kontrolle H562:* derselbe Rechenweg gibt mit Lesart-B-T-Mode zwei 2×2-Jordan-Blöcke bei Ω = ±k (k = 2, m = 1; beide Werkzeuge).

**Teil d (Wortlaut, nicht erfüllt).** Keine Stelle des Bestands führt die T-Mode oder Lesart B als Bild in einem mitdrehenden Rahmen. H77 bildet das T-Bild durch
X ↦ −X bei festem Potential (Lorentz-invariant, im Laborrahmen negativ); r07.2/Konvention F nennen die Dualitätsdrehung z ↦ iz, eine feste Phase π/2, keine Drehung
mit Rate ω; „eigener Rahmen“ in H77 meint den Rahmen eines Geist-Kondensats; „mitbewegter Rahmen“ kommt nur als konforme Zeit (r70/H70) vor. H74, H559, H560
setzen das Vorzeichen; H592 nennt die Gleichsetzung nur als möglichen Folgetest.

| Fundstelle | Wortlaut (verkürzt) | Bezug |
|---|---|---|
| `predictions/Ergebnis_H77_Lesart_Tachyonbild.md` Tabelle | „B: X ↦ −X, Potential bleibt“, ω² = k² − m² | Vorzeichen im Laborrahmen, tachyonische Dispersion |
| `predictions/Vorab_Notiz_H77_Lesart_Tachyonbild.md`:7 | „Dualitätsdrehung z ↦ iz, s ↦ −s“ | feste Phase, keine Rate |
| `predictions/Ergebnis_H77_Lesart_Tachyonbild.md`:22 | Geist-Kondensation „mit … eigenem Rahmen“ | Rahmen des Kondensats |
| `predictions/Vorab_Notiz_H76_Vakuumzerfall.md`:9 | „r70/H70 (Versatz in konformer Zeit fest, also ein mitbewegter Rahmen)“ | konforme Zeit |
| `hc_potential_stelle_h592/Ergebnis_H592_HC_Potential_Stelle.md`:50 | „ob … H77 Lesart B das mitdrehende Bild ist“ | nur Frage |

## Lesart
- **Hergeleitet (exakt):** Teil a (Normalform), die Dispersion und ihre Monotonie, die Diskriminante von M1g, die Lage aller Jordan-Blöcke, M2 als M1g mit
  A = k² und g = 4λf².
- **Gesetzt:** in M1/M1g die Rate ω (frei) und die im mitdrehenden Rahmen ruhende Kopplung g(Re φ)²; in M2 die Potentialform m²|ψ|² + λ|ψ|⁴ (Vergleichsmodell, nicht
  Bestand).
- **Ergebnis in Worten:** Die Mode negativer Energie im mitdrehenden Rahmen ist ein Rahmeneffekt (im Labor positiv), ihre Dispersion fällt mit k und lebt in einem
  kompakten Band, die T-Mode steigt und ist im Labor negativ. Mit einer Rang-1-Kopplung des Bestandsvorzeichens (g > 0) gibt sie keinen Deckel bei ν ≠ 0, sondern
  Instabilität im Band und Jordan nur an der Bandkante ν = 0; den Deckel bei ν ≠ 0 gibt es nur für g < 0 und an einer frei gewählten Rate. Ein selbstkonsistent
  drehender Hintergrund hat gar keine Mode negativer Energie. H77 Lesart B ist nicht das mitdrehende Bild.
- **Nachträglich bemerkt (kein Befund der Vorab-Regel):** Die Kontrolle g < 0 zeigt, wo ein Deckel im mitdrehenden Bild sitzen würde (g = 4ω(√(ω² − Ω²) − ω));
  er bräuchte das entgegengesetzte Vorzeichen des HC-Potentials und eine Rate ω, die der Bestand nicht liefert.
- **Nichts rückwärts bestimmt.** Die Erwartung der Vorab-Notiz (a erfüllt, b, c, d nicht) ist eingetroffen.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); kein Eintrag berührt. Register v5.13.0 unverändert.
- **Restannahmen der Wandkette** unverändert (u² = 0 bleibt gesetzt, Vorzeichen der T-Mode bleibt H77 Lesart B). **H543** offen. OP1 bis OP5 offen. Artikel nicht nachgezogen.
- Nächste freie Nummern voraussichtlich H595, k868 (vor Vergabe gegen main und offene Zweige prüfen).

## Kontrollen und Grenzen
Nur eine Impulsmode je Rechnung (stehende Welle als komplexe Amplitude), keine Kopplung zwischen k und −k über inhomogene Hintergründe (die masselose Welle aus
H592 ist dort behandelt, M3 nur zitiert). Krein-Zeichen numerisch (Raster), exakt nur an den Normalformen. Nur zweite Ordnung. M2 ist ein Vergleichsmodell, nicht
das HC-Potential (das ohne Massenterm keine ruhende Drehung trägt, H592). Teil d nur per Suche nach „dreh“, „rotier“, „Rahmen“ in H74, H77, H559, H560 und den
Stellen zu z ↦ iz; eine vollständige Lektüre von r81 könnte weitere Treffer liefern.

## Werkzeuge
Hauptrechnung Python/sympy exakt (numpy für Raster und Krein-Zeichen), Gegenprobe Wolfram Language über den Wolfram-MCP (W1–W9 stimmen überein). Qiskit nicht
geeignet (klassische Feldfluktuationen), kein HDL/MMA-Vergleich, kein Zufallscheck (kein Zahlentreffer). Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread),
Hypothese bis Einbau; Denktiefe nicht dokumentiert.
