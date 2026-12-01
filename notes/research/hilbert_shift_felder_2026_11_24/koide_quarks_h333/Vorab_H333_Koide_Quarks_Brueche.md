# Vorab-Notiz H333 (k560): Festschreibung der Vermutung K_Down = ¾ und K_Up = 8/9, und Prüfung an den genauesten verfügbaren Massen

Stand 01.12.2026, vor der Rechnung. **Nachträglich motiviert und im Ergebnis nicht blind** (siehe unten). Anlass: Weggabel 2 aus H332; Autor,
01.12.2026, 22:29 MEZ: „festschreiben und prüfen“. Bezug: OP3 (Quarkmassen). Nummern H333 und k560 gegen `main` und offene Zweige geprüft
(frei).

## Die Vermutung (festgeschrieben am 01.12.2026)
Mit K = (m₁ + m₂ + m₃)/(√m₁ + √m₂ + √m₃)² für die drei Massen eines Sektors, alle im MS-bar-Schema **bei der gemeinsamen Skala μ = M_Z**:

> **K_Down = ¾ (d, s, b) und K_Up = 8/9 (u, c, t).** Zusammen mit K = ⅔ für die geladenen Leptonen.

**Status nach der Vorhersage-Regel (AGENTS.md):**
- **gesetzt:** die zwei Zahlen ¾ und 8/9. Sie sind an Daten abgelesen, nicht hergeleitet; der Bestand hat keinen Mechanismus dafür.
- **nachträglich motiviert:** gesehen in H329 (als T ≈ 4/5 und 3/5) und in H332 (K ≈ 0,7478 und 0,8876 bei M_Z, je 2,0 und 1,5
  Standardabweichungen unter ¾ und 8/9, mit den Daten aus k401).
- **gemessene Eingaben:** alle Massen und Massenverhältnisse.
- **hergeleitet:** nichts.
- Die Vermutung steht nicht im Register v5.8.0 und ändert es nicht. Ob sie in das Register der nächsten Version kommt, entscheidet der Autor
  beim nächsten Rundeneinbau; als Test zählt die Fassung dieser Notiz.

## Vorwissen geprüft
- **H332 (k559), H329 bis H331, k374, k401:** Herkunft der Zahlen; die Daten aus k401 bei M_Z geben K_Down = 0,74779 ± 0,00111 und
  K_Up = 0,88762 ± 0,00082. **H177 (k375):** K und δ laufen oberhalb von M_Z schwach, aber sie laufen.
- **Zur Skala:** Unter dem QCD-Laufen ändern sich alle Quarkmassen um denselben Faktor; K ist dann unabhängig von der Skala, solange alle
  drei Massen bei **derselben** Skala stehen. Verhältnisse aus der Gitter-QCD (m_s/m_ud, m_u/m_d, m_c/m_s, m_b/m_c) sind solche
  skalenunabhängigen Größen und viel genauer als einzelne Massen. Oberhalb der elektroschwachen Skala laufen die Verhältnisse mit dem
  Top-Yukawa (Huang und Zhou 2020: m_t/m_c steigt von 271 bei M_Z auf 301 bei 10¹² GeV, m_b/m_s fällt). **Deshalb nennt die Vermutung eine
  Skala.** Gewählt ist M_Z, weil die Stelle dort gesehen wurde.
- **Literatur:** Die Koide-Beziehung für Quarks ist vielfach untersucht (aus Vorwissen, hier nicht recherchiert): Für die leichten und die
  schweren Quarks einzeln passt K = ⅔ nicht; Werte um 0,75 (Down) und 0,89 (Up) bei M_Z sind bekannt. Ob ¾ und 8/9 als Paar schon
  vorgeschlagen wurden, habe ich nicht geprüft. Die Vermutung beansprucht keine Neuheit.

## Eingaben (vor der Rechnung fest; Quellen gelesen am 01.12.2026)
- **FLAG Review 2024** (arXiv:2411.04268v3), N_f = 2+1+1: m_s/m_ud = 27,227(81); m_u/m_d = 0,465(24); m_c/m_s = 11,766(30).
  N_f = 2+1 als Gegenrechnung: 27,42(12); 0,485(19); 11,82(16).
- **m_b/m_c** (FLAG gibt keinen Mittelwert; Einzelwerte aus der FLAG-Tabelle): 4,578(8) (FNAL/MILC/TUM 18; die Zuordnung in der aus dem PDF
  gezogenen Tabelle ist nicht eindeutig lesbar, der Wert stimmt mit meinem Vorwissen überein) und 4,586(12) (HPQCD 21, mit QED). Maßgeblich
  4,578(8); 4,586(12) als Gegenrechnung. Dazu 0,2 % Schemaunsicherheit auf m_b/m_s (Wechsel der Flavour-Zahl).
- **PDG 2025** (Summary Table): m_u/m_d = 0,462(20), m_s/m_ud = 27,33(+0,18/−0,14), m_c(m_c) = 1,2730(46) GeV, m_b(m_b) = 4,183(7) GeV,
  Top-Polmasse aus Wirkungsquerschnitten 172,4(7) GeV, direkt 172,56(31) GeV, MS-bar 162,5(+2,1/−1,5) GeV.
- **Huang und Zhou** (arXiv:2009.04851, Tabelle 2, volles Standardmodell): m_t(M_Z) = 168,26(75) GeV, m_c(M_Z) = 0,620(17) GeV aus
  M_t = 172,4(7), m_c(m_c) = 1,27(2), α_s(M_Z) = 0,1179(10); weitere Skalen M_t, 10⁵, 10⁸, 10¹² GeV. Das ist die Umrechnung auf M_Z; sie wird
  auf m_c(m_c) = 1,2730(46) nachgeführt (Exponent 1,3 für die Abhängigkeit von der Startmasse, aus dem Laufen bei m_c geschätzt). Die
  Unsicherheit von m_c(M_Z) aus α_s und Abbruch wird aus Huang und Zhou übernommen (1,8 %, nach Abzug des Anteils der Startmasse).
- **Rechenweg:** Down ganz aus Verhältnissen: m_s/m_d = (m_s/m_ud)(1 + m_u/m_d)/2, m_b/m_s = (m_b/m_c)(m_c/m_s). Up: m_c/m_u =
  (m_c/m_s)(m_s/m_ud)(1 + m_d/m_u)/2, m_t/m_c bei M_Z wie oben. Fehler durch 200 000 Ziehungen, unkorreliert.

## Entscheidungsregel (fest)
Für jeden Sektor z = (K_gemessen − K_Vermutung)/σ; dazu χ² = z_Down² + z_Up² mit zwei Freiheitsgraden.
- **Heute verträglich**, wenn |z| ≤ 2 in beiden Sektoren **und** p(χ²) ≥ 5 %.
- **Spannung**, wenn ein |z| zwischen 2 und 3 liegt oder p(χ²) zwischen 0,27 % und 5 %.
- **Widerlegt**, wenn ein |z| > 3 ist oder p(χ²) < 0,27 %.
- Maßgeblich sind die N_f = 2+1+1-Werte mit m_b/m_c = 4,578(8) bei μ = M_Z. Die Gegenrechnungen (N_f = 2+1, PDG-Verhältnisse, HPQCD 21,
  Skala M_t, höhere Skalen) werden berichtet; weichen sie im Urteil ab, steht das im Ergebnis, ändert das Urteil aber nicht.
- **Für später:** Die Vermutung ist gleichbedeutend mit zwei Zahlen, die aus ihr folgen und in der Ergebnis-Notiz ausgerechnet werden:
  (a) m_u/m_d, wenn K_Down = ¾ und die übrigen Verhältnisse wie gemessen sind; (b) m_t(M_Z)/m_c(M_Z), wenn K_Up = 8/9. Die Vermutung wird
  **neu entschieden**, sobald die Unsicherheit von K_Down oder K_Up gegenüber heute halbiert ist, spätestens zum 31.12.2030, mit derselben
  Regel. Kein Nachjustieren der Zahlen ¾ und 8/9 und der Skala M_Z.

## Was nicht blind ist
Alles Wesentliche. Vor dieser Notiz habe ich mit den FLAG-Werten aus dem Gedächtnis und danach mit den gelesenen Werten überschlagen:
K_Down ≈ 0,749 und K_Up ≈ 0,887 bis 0,888, beide knapp unter der Vermutung, je etwa 1,5 bis 2 Standardabweichungen. **Erwartung: heute
verträglich oder Spannung, nicht widerlegt.** Blind sind nur die genaue Fehlerrechnung, die Gegenrechnungen und die zwei Folgezahlen.
Die Entscheidungsregel benutzt die üblichen Grenzen (2 und 3 Standardabweichungen) und ist nicht an den Überschlag angepasst.

## Folge, vorab festgelegt
Register v5.8.0 bleibt unverändert. „Verträglich“ ist **keine Bestätigung**: Die Zahlen sind an denselben Größen abgelesen, an denen sie
jetzt geprüft werden (mit genaueren Eingaben), und die Zufallsquote aus H332 gilt weiter (3 % für diese eine Größe, 8 % für die ganze
Suche). Ein echter Test ist erst die spätere Entscheidung mit genaueren Daten. Keine Companion-Runde ohne Entscheidung des Autors.
