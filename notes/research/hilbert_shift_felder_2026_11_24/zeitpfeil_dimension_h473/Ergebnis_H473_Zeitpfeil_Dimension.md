# Ergebnis H473 (k703): Die Zeit sperrt im Turm nur den Abstieg unter 1 + 1, nicht unter 3 + 1

**05.12.2026. Vorab-Notiz `Vorab_H473_Zeitpfeil_Dimension.md` (Commit e52b107, vor der Rechnung). Skript `k703_test_h473.py`,
Ausgabe `k703_out.txt`; Gegenprobe `k703b_gegenprobe.wl`, Ausgabe `k703b_out.txt`; Nachtrag `k703c_berry_konvergenz.py`, Ausgabe
`k703c_out.txt`. Urteil: widerlegt.** K1 nicht erfüllt, kein Kriterium des Bestands erfüllt K2 und K3 zusammen. Teil A und die
Boltzmann-Entropie waren nicht blind (vorab auf Papier), die Blockformel des Abstiegs auch; blind waren die Reste und Entropie-Mittel für
n = 3, 4 und die Gegenprobe-Tabelle als Ganzes. Sie fiel wie vorab überschlagen aus. **Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).**

Frage des Autors: Ist die Zeit selbst (Entropie) dafür verantwortlich, dass das Universum nicht unter drei Raumdimensionen plus Zeit kollabieren kann?

## Werkzeuge und Kontrollen
- Python (numpy), Turm A_n mit dem Produkt aus k253, n = 0 … 4. Wolfram Language exakt für die Blöcke des Abstiegs (n = 2, 3, 4),
  L_u² = −1, Orthogonalität, Berry-Phase (n = 2, 3, symbolisch integriert), Erhaltung und T-Ungeradheit des Zeitstroms und den HC-Schritt
  bei z = 0. Alle gemeinsamen Aussagen stimmen. Qiskit nicht eingesetzt: der HC als Schaltung ist in H324/H356 geprüft, hier gibt es
  keinen neuen Messablauf. HDL-Vergleich nicht einschlägig.
- L_u² + 1 = 0 und L_u orthogonal für u = e₁ auf allen Stufen bis n = 4 (auch in den Sedenionen für Basis-Einheiten; der Rest 0,85 aus
  k253c gilt für allgemeine u). Erhaltung des Stroms längs der exakten Lösung: Drift ≤ 3,6·10⁻¹⁵.
- **Eine Kontrolle verfehlt und nachgeholt:** Berry-Phase gegen −Ω/2 = −π/4 lag mit 4000 Stützstellen bei 2,1·10⁻⁷, über der Schranke
  10⁻⁸ (Diskretisierung). Nachtrag k703c: mit 4·10⁵ Stützstellen 2,1·10⁻¹¹, Fehler fällt wie 1/K²; Wolfram gibt exakt −π/4. Das
  Indikator-Ergebnis ändert sich nicht.

## Ergebnis

**Teil A, wo die Zeitrichtung im Turm zuerst auftaucht**

| Stufe | Raum + Zeit | A1 Zeitstrom (erhalten, T-ungerade) | A2 HC-Pfeil (Entropie fällt im Mittel) | A3 Holonomie |
|---|---|---|---|---|
| HS(0) | 0 + 1 | 0 | 0 (z ≡ 0) | 0 |
| HS(1) | 1 + 1 | **1** | **1** (min ΔH = −0,605 bei z = 0) | 0 (Zustandsraum ein Punkt) |
| HS(2) | 3 + 1 | 1 | 1 | **1** (γ = −π/4 = −Ω/2) |
| HS(3) | 7 + 1 | 1 | 1 | 1 |
| HS(4) | 15 + 1 | 1 | 1 | 1 |

K1 („der Pfeil braucht Holonomie“) ist nicht erfüllt: Strom und HC-Pfeil bestehen schon bei 1 + 1. Die Holonomie kommt erst bei 3 + 1,
aber der Pfeil des Bestands (H343) braucht sie nicht, nur z ≠ 0.

**Teil B, Abstieg n → n − 1 (u = e₁)**

| Schritt | S6a (Fluss bleibt) | b-Block von L_u | S6b / S10 Rest | ΔE_B | ΔE_H (Mittel) | ΔE_D (Mittel) |
|---|---|---|---|---|---|---|
| 1 → 0 | **gesperrt** (kein Fluss in ℝ) | u ist die neue Einheit | gesperrt | −1 Bit | +0,273 | +0,725 |
| 2 → 1 | frei | L_u = R_u (ℂ kommutativ) | 0 / 2·10⁻¹⁶ | −1 Bit | −0,114 | +0,838 |
| 3 → 2 | frei | R_u ≠ L_u; (II) gibt −L_u | 2,0 / 1,36 | −1 Bit | −0,069 | +0,915 |
| 4 → 3 | frei | R_u ≠ L_u; (II) gibt −L_u | 2,0 / 1,19 | −1 Bit | −0,038 | +0,954 |

Exakt (Wolfram): Bei u im alten Teil zerfällt L_u in zwei Blöcke, der a-Block ist L_u der unteren Stufe, der b-Block ist R_u der unteren
Stufe. Mit Identifikation (II) b ↦ b̄ wird er −L_u: Die Zeit läuft im b-Zweig rückwärts.

**Teil C, Gegenprobe**

| Kriterium | gesperrte Abstiege | gesperrte Aufstiege | K2 | K3 |
|---|---|---|---|---|
| S6a | 1 → 0 | 0 → 1 | nein | nein |
| S6b | 1 → 0, 3 → 2, 4 → 3 | 0 → 1, 2 → 3, 3 → 4 | nein | nein |
| S10 | 1 → 0, 3 → 2, 4 → 3 | 0 → 1, 2 → 3, 3 → 4 | nein | nein |
| E_B, Pfeil „fällt“ (H343) | keine | alle | nein | nein |
| E_B, zweiter Hauptsatz „steigt“ | alle | keine | ja | nein |
| E_H, Pfeil „fällt“ (H343) | 1 → 0 | 1 → 2, 2 → 3, 3 → 4 | nein | nein |
| E_H, „steigt“ | 2 → 1, 3 → 2, 4 → 3 | 0 → 1 | ja | nein |
| E_D, „fällt“ | alle | keine | ja | nein |
| E_D, „steigt“ | keine | alle | nein | nein |

Kein Kriterium sperrt genau den Schritt 3 + 1 → 1 + 1 und lässt 7 + 1 → 3 + 1 und das Entfalten nach oben frei.

## Warum es scheitert
- Die Zeitrichtung des Modells ist der Strom c·z, und den gibt es, sobald es eine imaginäre Einheit gibt (HS(1)). Was die Zeit sperrt, ist
  der Schritt in das reelle Feld HS(0), in dem keine Zeit fließt (S6: c ≠ 0). Das ist die Grenze 1 + 1, nicht 3 + 1.
- Jede Entropie, die mit der Zahl der Zustände geht (E_B, E_D), ändert sich bei jedem Schritt gleich. Sie sperrt entweder alle Abstiege
  oder keinen, nie genau einen.
- Die Entropie des HC (E_H) sinkt beim Abstieg ab 3 + 1 im Mittel. Mit dem Pfeil des Bestands (Entropie fällt längs der Zeit, H343) läuft
  der Abstieg also mit der Zeit, nicht gegen sie; gesperrt bleibt wieder nur 1 → 0. Nur mit dem umgekehrten Vorzeichen (zweiter Hauptsatz
  im üblichen Sinn) sperrt E_H den Schritt 2 → 1, aber ebenso 3 → 2 und 4 → 3, und das Universum bliebe auf der obersten Stufe stehen.
- Die Holonomie beginnt genau bei 3 + 1. Sie wäre der einzige Kandidat für eine Schwelle dort, aber nur mit der neuen Setzung „Pfeil =
  Holonomie“. Der Bestand liefert diese Verbindung nicht.

## Lesart
- **Was die Zeit im Turm leistet:** Sie verbietet den Rückfall in HS(0) (0 + 1, „keine Zeit“). Dieser Teil der Frage des Autors trägt in
  abgeschwächter Form: Zeit und Entropiefluss halten das Universum über 0 + 1, nicht über 1 + 1.
- **Nachträglich, nicht im Kriterium:** S6b und S10 in der strengen Fassung (eine Linkseinheit für beide Zweige) sperren den Schritt
  zwischen 3 + 1 und 7 + 1 in beide Richtungen. 3 + 1 ist also die **höchste** Stufe, auf der eine einzige Linkseinheit die verdoppelte
  Hälfte mit derselben Zeitrichtung führt; ab ℍ läuft die neue Hälfte mit der Rechtseinheit R_u (andere Chiralität) oder rückwärts. Das ist
  eine Obergrenze, keine Untergrenze, und sie hängt an der Fassung: Der Bestand nutzt selbst eine Rechtseinheit als Zeit (S6: i = sign(c)·R(e₈)),
  dann fällt die Sperre weg. Vorab überschlagen, also nicht blind.
- Die Untergrenze 3 + 1 bleibt im Modell dort, wo sie war: Holonomie, Chiralität (L ≠ R) und stetige Symmetrie (Der ≠ 0) beginnen bei HS(2)
  (k253), und d = 4 bleibt Teil der Kugel-Setzung in S2 (H369).

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag gestrichen; S2-Teil d = 4 bleibt ohne Grund aus der Zeit.

## Mögliche nächste Frage (nicht gerechnet)
Gibt die Holonomie selbst einen Pfeil, etwa als geometrische Dephasierung, die im HC-Bild Entropie erzeugt und erst ab 3 + 1 möglich ist?
Das bräuchte eine neue Vorab-Notiz mit einer Definition, die nicht schon „Pfeil = Holonomie“ setzt.
