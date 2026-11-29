# Vorab-Notiz H297 (k514): Die Frames auf der Achse „elektrisch/magnetisch“. Was wird aus dem Kompensator ½(1 + σ_x)?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 2 aus H296, vom Autor freigegeben („mach das“, 29.11.2026, 22:17 MEZ): Die Achse
„Frames elektrisch bzw. magnetisch dominant“ wird als Konvention festgelegt. Bezug: Kernkarte K2.1, v4.8.0-r07, v4.9.0-r02, r04, r22
(Konvention F), r27, r28, v4.10.0-r69, r70, H296. Nummern H297 und k514 gegen `main` und den offenen Zweig `claude/project-thread-4kxema`
geprüft: frei.

**Nicht blind.** Alle Aussagen sind lineare Algebra auf dem Dublett und standen vor der Rechnung auf Papier. Es ist eine Verträglichkeits-
prüfung mit festem Urteil, kein Test gegen Daten.

## Frage
Der Bestand enthält zwei Aussagen, die nicht zur selben Achse der Zustandsscheibe gehören:
- r04.2(a), r07, K2.1: Materie und Tachyon sind die beiden Enden der Achse b₁ = Re s/2u = b_S (elektrisch gegen magnetisch), Licht ist die
  Mitte.
- r22 (Konvention F, „compensator port holding p₊“), r24, r27, r70: Die Frames liegen auf der Achse des Kompensators
  C_HC = ½(1 + σ_x), also auf b₂ = Im s/2u = b_C.
r70 hat das offen gelassen. Die Konvention des Autors wählt b_S. Was muss dann am Kompensator und an den Abbildungen J_B, T, D anders
gelesen werden, und widerspricht das einem hergeleiteten Ergebnis?

## Vorwissen geprüft
- **r02.3 bis r02.5:** J_B z = i z̄ (E ↔ B) tauscht Materie und Tachyon und erhält die Seite sign Im s. Feste Punkte E = B. Das Bild von
  C_HC = ½(1 + J_B) liegt bei Re s = 0. Die Konjugierten R_α⁻¹ J_B R_α = R_(−2α) J_B bilden die Familie J_χ z = e^(iχ) z̄; χ = 0 ist die
  Abbildung T: z ↦ z̄ („Zeitumkehr“ in r02).
- **r04.1:** auf F = [E | B] ist J_B ↔ σ_x, T ↔ σ_z, Dualitätsdrehung ↔ R_α. **r04.3:** Das Interferometer misst die Komponente von b längs
  einer Richtung, die die Referenzphase φ setzt; der Kompensator ist die Messung längs σ_x.
- **r22:** Portgewichte p₊ = 1/(1 + x), p₋ = x/(1 + x), „compensator port holding p₊“. **r27.1:** selektive Schritte geben cos² α,
  ein nicht selektiver Schritt bei π/6 führt R in den Hopf-Zustand. **r28:** J_B lässt die Ports des Kompensators fest; die
  Tachyon-Abbildung ist D: z ↦ iz. r28.1(a): Ein Tachyon im Bezugszustand misst ideal über T (D = 0), nicht über J_B.
- **r70.1(d):** Auf dem Meridian der Frames tauschen D und ϑ (b_C ↦ −b_C) M und T; J_B lässt alle vier fest.
- **H296:** Auf der Achse b_S sind die Portgewichte 1 : x die Energieanteile von E und B.
- Nicht gefunden: eine Runde, die den Kompensator längs σ_z setzt oder die Frames gegen beide Achsen prüft.

## Zwei Wege, die Konvention umzusetzen
- **V1 (Port wechselt):** Der Port aus Konvention F ist der von C_T = ½(1 + T) = ½(1 + σ_z), also der zeitumkehr-gerade (elektrische)
  Anteil. Das ist das Interferometer aus r04.3 mit der anderen Referenzphase. C_HC = ½(1 + J_B) bleibt als Abbildung bestehen, ist aber
  nicht mehr der Port der Frames.
- **V2 (Port bleibt):** C_HC bleibt der Kompensator der Frames. Dann sind die Gewichte 1 : x keine Gewichte seiner Ports.

## Aufbau
Skript `k514_test_h297.py` (Python: numpy, sympy), Ausgabe `k514_out.txt`. Gegenprobe `k514b_gegenprobe.wl` (Wolfram Language, exakt),
Ausgabe `k514b_out.txt`. Qiskit: Die Messung aus r28.1 (gesteuertes W auf einem Messgerät-Qubit) ist eine explizite Schaltung mit zwei
Qubits; sie wird zusätzlich als Dichtematrix-Rechnung nachgestellt, wenn Qiskit im Container installierbar ist, sonst mit numpy
(vermerken). HDL-Vergleich nicht einschlägig.

- **A (erzwungen):** Für die Frames auf b_S (R, M, P, T aus H296 A3): Gewichte auf den Ports von ½(1 ± σ_z) und von ½(1 ± σ_x); Wirkung
  von J_B, T, D auf b und auf die vier Frames.
- **B (V1, Kovarianz):** Die Sätze r04.3, r27.1(a) bis (c), r28.1(a) und (c), r70.1(b) bis (d), r70.2(a) bis (d) mit C_T statt C_HC und
  mit σ_x ↔ σ_z vertauschten Rollen. Geprüft wird jede Formel an den Frames.
- **C (V2):** dieselben Sätze mit C_HC bei Frames auf b_S: welche gelten, welche nicht.
- **D (Liste der Umdeutungen):** für V1 je Aussage des Bestands: unverändert, umbenannt (mit neuem Wortlaut) oder Widerspruch.

## Kriterien und Urteil, vorab festgelegt
- **K1:** Teil A gilt exakt (Rest 0 symbolisch, ≤ 10⁻¹² numerisch).
- **K2:** Unter V1 gelten alle Sätze aus Teil B mit denselben Zahlen wie im Bestand.
- **K3:** Kein hergeleitetes Ergebnis des Bestands widerspricht V1; es gibt nur Umbenennungen.
- **trägt:** K1 bis K3 erfüllt. Dann kann die Konvention mit V1 als Arbeitsumsetzung festgehalten werden.
- **trägt teilweise:** K1 erfüllt, K2 oder K3 nur mit einer Änderung an einem Satz.
- **widerlegt:** K1 nicht erfüllt, oder ein hergeleitetes Ergebnis widerspricht beiden Wegen.

## Erwartung (vor der Rechnung)
A: Die Gewichte 1 : x liegen auf den Ports von ½(1 ± σ_z); auf den Ports von C_HC stehen alle vier Frames ½ : ½. J_B tauscht M und T
wieder (wie im Hauptkorpus gedacht) und führt R in den Gegenpol; T lässt die vier Frames fest; D tauscht M und T.
B: V1 trägt ohne Zahlenänderung. r28.1(a) dreht sich um: Das Tachyon misst ideal über J_B, nicht über T.
C: Unter V2 gehen r27.1 und r70.2 verloren (jeder selektive Schritt hätte die Überlebenswahrscheinlichkeit ½ statt cos² α).

## Folge, vorab festgelegt
- Bei „trägt“ oder „trägt teilweise“: Companion-Runde v4.10.0-r83 hält die Entscheidung des Autors fest, mit V1 als Arbeitsumsetzung
  (umkehrbar, wie die Arbeitszuordnung in r07), der Liste der Umdeutungen und den Sätzen aus H296. Kein Wert des Registers ändert sich.
  Die Wahl zwischen V1 und V2 wird dem Autor vorgelegt.
- Bei „widerlegt“: keine Runde; Befund an den Autor.
- Keine Veröffentlichung, kein Zenodo-Schritt. Bestehende Runden werden nicht umgeschrieben.
