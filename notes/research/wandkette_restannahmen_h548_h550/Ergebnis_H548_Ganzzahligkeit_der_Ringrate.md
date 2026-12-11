# Ergebnis H548 (k817): Die Ganzzahligkeit von K ist keine eigene Annahme; die Meridianrate bleibt gesetzt

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H548_Ganzzahligkeit_der_Ringrate.md` (Commit 5bdf069f, vor der Rechnung, unverändert).
Rechnung `k817_test_h548.py` → `k817_out.txt` (Python, sympy exakt, mpmath dps 30; 27 von 27 Kontrollen bestanden), Gegenprobe der Teile a und b
`k817b_k818b_gegenprobe.wl` → `k817b_k818b_out.txt` (Wolfram, ein Lauf, stimmt überein). Rechnung von Claude Sonnet (Subagent), Hypothese,
Kriterium, Gegenprobe und Urteil von Claude Fable 5.2. Freier Arbeitsspeicher vor dem Lauf 15 GB.

## Urteil: trägt teilweise
Nach der Regel der Vorab-Notiz: H548a erfüllt, H548c nicht erfüllt; H548b erfüllt (eigens ausgewiesen, **Berichtigung zu k795**).

## Ergebnis
| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| a | u_eff(K) = j + (K/2)i, u_eff² = (1 − K²/4)·1, det = K²/4 − 1; Rang 1 genau bei K = ±2, sonst Rang 2; bei K = 2 nilpotent, Kern (−1, 1); u_eff(2) ist ähnlich zum Rang-1-Fall von k776 P1 (S = [[2,1],[−2,1]]). ψ(s) = e^{−Ksi/2}·exp(s·u_eff) löst ψ′ = u(s)ψ symbolisch. | Rang 1 nur bei K = ±2, exakt, reelles K; Kette setzt Rang 1 voraus | erfüllt |
| b | Die Blattformel β = 4w/(n + τ₀/π) aus k782 enthält K = 2 fest (4π = K·2π, L = 2πw/β); k795 P1 setzt sie mit der K-freien Ringformel β = K·r/(k + c) (L = 2πr/β) gleich. K-allgemein (L = 2π·r·w/β in beiden): Basis β = K·r·w/(k + c), Blatt β = 2K·r·w/(n + 2c), bei n = 2k identisch, **keine Bedingung an K·r**. | K-allgemeine Gleichsetzung ohne Bedingung | erfüllt |
| c | Kein Satz des Bestands verlangt Rang 1 für die Meridianrate. k790 nennt K_perp = K ausdrücklich „gesetzt … ohne Bestands-Eingang“ (Zeilen 13, 22–23, 139). Rechnung: K_perp = 2 gibt z = 2, r = 1, Rang 1; K_perp = 1 gibt z = 1, r = 1, u_eff² = ¾, Rang 2; beide geben dasselbe β. | Fundstelle nötig | nicht erfüllt |
| V0 | β(2, 1, 1, 4) = 0,549417509080936108; u_eff(2)² = 0 exakt | Schranken | bestanden |

## Was daraus folgt
- **Hergeleitet (exakt):** Im Modell der Kette ist die Wand genau dann Rang-1-Entartung (Verzweigung), wenn K = ±2. Das ist eine Bedingung an eine
  reelle Zahl; Ganzzahligkeit kommt nicht vor. Blattwechsel und Monodromie (k781, k785, k786) setzen die Verzweigung voraus. Der K-Scan aus k793
  (K ≠ 2 ganzzahlig) verlässt damit die eigene Voraussetzung der Kette: Für K ≠ 2 ist u_eff² ≠ 0, die Wand keine Verzweigung, und die Schließungen
  mit Blattwechsel sind nicht definiert. „K ∈ ℤ“ ist keine eigene Restannahme; sie steckt in „die Wand ist die Verzweigung (u² = 0)“.
- **Berichtigung zu k795 (v5-r59):** „Rate K·r = 2w hergeleitet (Ring- × Blatt-Kopplung)“ entfällt. Die Identität w = K·r/2 entsteht nur, weil die
  Blattformel K = 2 und L ohne r enthält, die Ringformel K frei und L ohne w. Die Zahlen des Joint-Scans bleiben richtig; seine Lesart „H280s Rate 2
  ist die Invariante K·r = 2w“ ist zirkulär. Die Blatt-Bedingung ist für K = 2 mit der Basis-Bedingung bei n = 2k identisch und filtert nur über die
  ungeraden K, die es bei K = 2 nicht gibt.
- **Gesetzt bleibt:** (i) „Wand = Verzweigung einer Überlagerung“ (Lesart der Topologie-Spur; u² = 0 selbst ist seit H276/H277 Setzung, H284 bis H287
  ohne Grund); (ii) die Gleichsetzung der Ringrate mit der Rate aus H280 (dort längs der Tiefe; H354 (ii), k787 P1 tragen den Operator-Kern);
  (iii) die Meridianrate K_perp ∈ {1, 2} und damit r = 1 (über Ganzzahligkeit von K_perp und z-Minimalität; rationale Werte wie 51/37 bleiben nur
  „bestandsfremd“). Die Tiefe ½ ln 3 (H288) bleibt Eingabe.
- **Nachträglich:** Verlangte man Rang 1 auch am Meridian, wäre K_perp = 2 und die Alternative K_perp = 1 aus H542 ausgeschlossen. Der Bestand
  verlangt das nicht; als Lesart vermerkt, nicht geprüft.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra, keine Übersetzung; das Urteil hängt an keiner Frame-Abbildung. Das m_W-Fenster ging in kein Kriterium ein.
Grenzen: Teil c beruht auf den gelesenen Skripten und dem README der Topologie-Spur; H284 bis H287 wurden nicht erneut nach einem Meridian-Satz
durchsucht. Erster Lauf: eine Kontrolle (u(s) = cos(Ks)·j + sin(Ks)·k) scheiterte an der sympy-Vereinfachung und besteht mit expand_trig; Kriterien
unverändert.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); `Seed_Liste.md` nicht geändert. OP1 offen (η nicht gebaut, H543).
- Restannahmen der Kette neu gezählt: statt „Ganzzahligkeit, Minimalität, Bit“ jetzt „Verzweigungs-Lesart (enthält K = 2), Meridianrate/r = 1,
  Auswahl k = 4 (H549), Drehsinn (H550)“.
- Noch nicht in einer Companion-Runde (nächste Runde v5-r79).
