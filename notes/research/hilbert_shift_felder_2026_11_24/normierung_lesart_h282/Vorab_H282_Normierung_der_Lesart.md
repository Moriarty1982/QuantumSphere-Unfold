# Vorab-Notiz H282 (k499): Welche Normierung der Lesart gilt für einen Erzeuger mit u² ≠ 0, und liegt Zuordnung 2 mit dem gemessenen φ im Fenster der W-Masse?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind:** Die Beziehung zwischen den beiden Lesarten und die
Größenordnung aller Zahlen sind auf Papier überschlagen (siehe „Schon überschlagen“). Blind sind die automatische Zulässigkeitsprüfung über
die feste Liste der Auslesen, die Zahlen auf sechs Stellen und die Fenster für φ. Anlass: Marc, 29.11.2026, 17:37 MEZ: „ja“ (zur Weggabel aus
H281). Nummern H282, k499 gegen `origin/main` (a9df201) geprüft; es gibt keine weiteren offenen Zweige.

## Frage
H281: In der Einbettung E2 (Im-Sektor = Verdrehungsebene, Re-Sektor = Spiegelebene) ist ψ_φ = −e^{−2iφ}(i + j). Die Lesart der Tiefe ½ ln 3
fiel mit „N1“ (H276/H280) außerhalb und mit „N2“ (H277) innerhalb des Korridors. Welche gilt?

## Vorwissen geprüft
- **H275/k492:** Setzung „Lage linear, Anschluss 1 in der Wandmitte“ (Steigung der Lesart gegen die Tiefe gleich 1 am Anfang).
- **H276/k493:** Feldregel ψ′ = u ψ, Start ψ₀ = 1; Lesart = j-Anteil zu 1-Anteil; Familie u = c_m j + c_t i mit Spiegelstärke 1; bei u² = 0
  Lesart = Tiefe; Spiegel tanh, Verdrehung tan.
- **H277/k494:** Start auf einer Seite (e₊ = R), Erzeuger ohne Diagonalanteil u = A n₊ + B n₋, Lesart β(s) = A tan(√(AB) s)/√(AB), Hinweg-Rate A = 1.
- **r70.2, r70.5** (Wiki Forschungsstand): β_sym ist das Amplitudenverhältnis b/a der beiden Ports; von R führen Schub (ε = artanh β_sym) und
  Dualitätsdrehung (tan α = β_sym) auf die Höhe von M.
- **H280/k497:** u_eff = j + (K/2) i (Spiegel fest, Verdrehung dazu). **H281/k498:** E2, Zahlen für N1 und N2.
- Suche nach „Normierung“ zusammen mit „Hinweg“ bzw. „Anschluss“ unter `notes/research/hilbert_shift_felder_2026_11_24/`: keine Stelle, die
  die Lesart für u² ≠ 0 festlegt. H276 und H277 brauchten nur u² = 0 und die beiden reinen Fälle.

## Suchrichtung (rückwärts)
Ziel ist eine Regel „Erzeuger ↦ Zahl“. Notwendig ist, dass die Regel ohne Blick auf φ feststeht. Deshalb werden nicht Normierungen verglichen,
sondern **Auslesen**: Startzustand und abgelesenes Amplitudenverhältnis. Die Normierung folgt dann aus dem Anschluss 1.

## Aufbau
Wandalgebra und E2 wie in k498. Feldregel ψ(s) = exp(s u) ψ₀ mit u = ψ_φ (der skalare Anteil fällt aus jedem Verhältnis heraus; geprüft).
**Feste Liste der Auslesen** (jede ein Verhältnis zweier linearer Koeffizienten):
- von P aus (ψ₀ = 1, beide Ports gleich): i-Anteil / 1-Anteil; j-Anteil / 1-Anteil; k-Anteil / 1-Anteil;
- von einer Seite aus (ψ₀ = Projektor, Lesart = Anteil der anderen Seite zum Anteil der eigenen): Start e₊, e₋ (Seiten der Einheit j) und
  f₊, f₋ (Seiten der Einheit k).
Das sind sieben Auslesen. Für jede wird die Tiefe so geeicht, dass die Steigung der Lesart am Anfang 1 ist (**Z1**, Setzung aus H275):
β(p) = Auslese(exp(p u/λ) ψ₀), λ = Anfangssteigung. Lesart bei p = ½ ln 3.

**Zulässigkeit (vor der Rechnung fest):**
- **Z1** Anfangssteigung λ ≠ 0 (sonst keine Eichung).
- **Z2** Bei φ = 0 (u² = 0 im Sinn von H281) ist die geeichte Lesart exakt gleich der Tiefe: |β(p) − p| ≤ 10⁻¹² für p ∈ {0,1; ½ ln 3; 1}.
- **Z3** Startzustand und abgelesene Anteile sind aus den festen Einheiten (1, i, j, k) gebildet und hängen nicht von φ ab.
- **Z4** Die Lesart ist ein Verhältnis zweier Amplituden (linear in ψ), wie b/a in r70.5.

Zum Vergleich, **außerhalb der Wertung**, weil sie Z3 oder Z4 verletzen: „N2“ aus H281 (Seiten senkrecht zum Spiegelanteil von ψ_φ gewählt,
also mit φ mitgedreht; verletzt Z3), „N1“ aus H281 (Betrag des Spiegelanteils; quadratisch, verletzt Z4 dem Buchstaben nach) und „N3“
(euklidischer Betrag des ganzen nicht-skalaren Anteils; verletzt Z4).

Korridor wie bisher: β ∈ [0,549074; 0,549784]; m_W und z wie k498.

## Schon überschlagen (nicht blind)
- Für einen Erzeuger ohne Diagonalanteil, u = t i + m k: von P aus ist der k-Anteil zum 1-Anteil m·tanh(q s)/q; von e₊ aus ist die Lesart
  A·tanh(q s)/q mit A = t − m, von e₋ aus −B·tanh(q s)/q mit B = t + m. Also ist die Lesart von P aus das **Mittel** aus Hinweg- und
  Rückweg-Lesart. H276 und H277 lesen verschiedene Größen ab; beide sind je für sich mit Anschluss 1 geeicht. Bei reinem Spiegel stimmen sie
  überein, bei u² = 0 unterscheiden sie sich um den Faktor 2 in der Eichung der Tiefe, daher der Faktor 4 in q².
- E2 von P aus: i-Anteil und j-Anteil haben beide die Steigung cos 2φ; geeicht q² = tan² 2φ, bei x etwa 0,0063, β etwa 0,54896 (außerhalb,
  etwa −2,6σ). k-Anteil: Steigung sin 2φ, geeicht tanh p = ½ (außerhalb; Z2 bei φ = 0 nicht prüfbar, weil λ = 0).
- E2 von den Seiten der Einheit j aus: ψ_0 hat dort einen Diagonalanteil; die Lesart ist bei φ = 0 nicht linear (Z2 verletzt).
- E2 von den Seiten der Einheit k aus: ψ_φ = −cos 2φ (i + j) − sin 2φ (1 + k). Der Hinweg ist rein, der Rest ist ein Vielfaches eines
  Seitenprojektors. Lesart p (1 − e^{−y})/y oder p (e^{y} − 1)/y mit y = ± p tan 2φ: Abweichung **erster** Ordnung, etwa ∓2 %, weit außerhalb.
  Von der Gegenseite aus fließt nichts (λ = 0).
- „N2“ braucht Seiten, die mit φ mitdrehen.

## Hypothese und Kriterien
- **H282:** Mit dem gemessenen φ liegt die Lesart von E2 für jede zulässige Auslese im Korridor.
- **K1:** Die Auslesen aus H276 und H277 sind verschiedene Größen mit der exakten Beziehung oben (Rest ≤ 10⁻¹² numerisch, 0 symbolisch).
- **K2:** Mindestens eine Auslese der Liste ist zulässig (Z1 bis Z4). Sonst ist die Frage in E2 nicht entscheidbar: Urteil „ungültig“.
- **Urteil:** **trägt**, wenn alle zulässigen Auslesen bei φ = x im Korridor liegen. **Widerlegt**, wenn alle zulässigen außerhalb liegen.
  **Trägt teilweise**, wenn sie sich teilen. Die Vergleichswerte N1, N2, N3 ändern das Urteil nicht.
- Berichtet wird zusätzlich je zulässiger Auslese das Fenster für φ, das der Korridor lässt, und der z-Wert. „Außerhalb“ heißt außerhalb des
  2σ-Korridors; ein Ausschluss bei 3σ wird getrennt ausgewiesen.

## Teile
- **A** Beziehung der beiden Lesarten für allgemeines (t, m); Kontrolle an reinem Spiegel, reiner Verdrehung, u² = 0.
- **B** Sieben Auslesen an E2: Steigung λ(φ), Zulässigkeit, geeichte Lesart bei x, m_W, z; geschlossene Form.
- **C** Vergleichswerte N1, N2, N3 mit der Angabe, welche Bedingung sie verletzen; für N2 der Drehwinkel der Seiten gegen die festen Einheiten.
- **D** (blind) Fenster für φ je zulässiger Auslese; dieselbe Liste an E1 und am Tauschpartner von E2 als Kontrolle.

Werkzeuge: Python (`k499_test_h282.py` → `k499_out.txt`; numpy, scipy, mpmath, sympy), Wolfram Language exakt und unabhängig
(`k499b_gegenprobe.wl` → `k499b_out.txt`). Qiskit und HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
- Register bleibt in jedem Fall beim Zählpostulat; φ wird nicht angepasst. OP1 und OP3 bleiben offen. Keine Companion-Runde aus diesem Thread.
- Bei „widerlegt“: Zuordnung 2 aus H281 bleibt als Struktur stehen (Sektorstruktur = Spiegel und Verdrehung gleich stark), aber mit dem
  gemessenen φ passt sie nicht in den 2σ-Korridor; der Kurztext zu H281 wird entsprechend berichtigt (in einer neuen Ergänzung, H281 bleibt stehen).
- Bei „trägt“: weiter nur „verträglich“, nicht bestätigt (Trennschärfe wie in H281 vorab gesagt).
- Die Einbettung E2 und die Lesart von ψ als Erzeuger bleiben gesetzt.
