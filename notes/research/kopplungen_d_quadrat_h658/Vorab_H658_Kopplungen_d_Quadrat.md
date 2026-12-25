# Vorab-Notiz H658 (k933): Ist der Zahlentreffer α_em : α₂ : α_s ≈ 1 : 4 : 16 mehr als ein Zufall an einer Skala?

**Stand:** 25.12.2026, vor der Rechnung festgelegt. **Großteils nicht blind:** Der Treffer selbst stammt aus H657 (nachträglich
gesehen). Beim Entwurf dieser Notiz habe ich im Kopf überschlagen, dass α₂/α_em = 1/sin²θ_W bei M_Z etwa 4,32 ist und α_s/α₂ etwa
3,49, dass das erste Verhältnis mit der Skala fällt und bei wenigen TeV die 4 kreuzt und das zweite oberhalb von M_Z nur weiter
fällt; die Erwartung „keine gemeinsame Skala“ steht also vorher fest. Blind sind die genauen Skalen, die Fehlerbänder, der Abstand
in σ und die Bestandssuche. Wahl des Autors vom 25.12.2026, 05:32 UTC (Karte nach H657: „Zahlentreffer 1 : 4 : 16 testen“).
Hypothese, Kriterien und Urteil: Claude Fable 5.2. Vergeben: H658, k933 (geprüft gegen `origin/main` und die offenen Zweige).

## Vorwissen geprüft

- **H657 (k932):** bei M_Z liegen α_em, α₂, α_s auf 7 % bei 0,00197·d² (d = 2, 4, 8); Ein-Schleifen-Lauf: 24 % bei 1 TeV, Faktor 3
  bei 10¹⁶ GeV; Zufall etwa 0,2 % bis 1 %.
- **H302 (k519):** Zahlentreffer m_H = √γ_L·m_Z, maßstabsabhängig, „kein Maßstab des Modells“, widerlegt. Lehre: Baumrelationen
  sind unbestimmt, solange der Maßstab nicht aus dem Modell folgt.
- **H15 / Seed-Liste P7:** cot θ_W = γ_L als gesetzte, nachträglich gefundene Relation; sie trägt die m_W-Zeile des Registers
  (rückwärts aus m_W +0,13σ). Der Bestand hat also schon eine eigene Aussage zum Weinberg-Winkel. 1 : 4 heißt sin²θ_W = ¼, also
  cot θ_W = √3; das ist eine andere Zahl als γ_L = 1,8647.
- **H219, H220:** Endzahlen-Suchen mit den Dimensionen 1, 2, 4, 8, 16 treffen sin²θ_W und α_em⁻¹ nicht besser als der Zufall.
- **`op1_hc_spur_rekonstruktion/spinleiter_vereinheitlichungsskala.md`:** Ein-Schleifen-Lauf des Standardmodells schon einmal
  benutzt (kein gemeinsamer Schnitt der drei Kopplungen). **T10:** laufende oder frame-verschobene Konstanten nicht gestützt.
- **Seed-Liste, Zeile zu m_Z:** m_Z wird als Einheit der Masse gelesen; keine Skala des Modells ist hergeleitet.

## Aufbau (k933, `k933_kopplungen_d_quadrat.py`; Gegenprobe `k933b_gegenprobe.wl`)

Eingaben (PDG, Review „Electroweak Model“ 2026, abgerufen 25.12.2026; α̂⁻¹ aus Vorwissen, PDG 2024): M_Z = 91,1879 GeV,
M_W = 80,3625 ± 0,0077 GeV, ŝ²_Z = 0,23122 ± 0,00006 (MS-bar), s²_W = 0,22342 ± 0,00009 (on-shell), α_s(M_Z) = 0,1177 ± 0,0009,
α̂⁽⁵⁾(M_Z)⁻¹ = 127,930 ± 0,008. Daraus α₂ = α̂/ŝ², α_Y = α̂/(1 − ŝ²).
Lauf oberhalb von M_Z im Standardmodell: eine Schleife (b_Y = 41/6, b₂ = −19/6, b₃ = −7) und zwei Schleifen nur mit
Eichbeiträgen (b_ij in GUT-Normierung: (199/50, 27/10, 44/5; 9/10, 35/6, 12; 11/10, 9/2, −26)), ohne Yukawa-Terme und ohne
Schwellen. Der Unterschied zwischen beiden gilt als Theorieband. Unterhalb von M_Z ist α₂ nicht definiert; Werte dort werden
nur formal fortgesetzt und als „außerhalb der Gültigkeit“ geführt.

- **Teil A (bei M_Z):** r₁ = α₂/α_em = 1/ŝ², r₂ = α_s/α₂, r₃ = α_s/α_em mit Fehlern; Abstand von 4, 4, 16 in σ.
- **Teil B (Skalen):** μ₁ mit r₁ = 4, μ₂ mit r₂ = 4, μ₃ mit r₃ = 16, je mit Band (Messfehler, eine gegen zwei Schleifen).
  Dazu der kleinste Wert von max(|ln(r₁/4)|, |ln(r₂/4)|) über μ ∈ [M_Z, 10¹⁹ GeV] und seine Lage.
- **Teil C (gegen P7):** 1 : 4 als On-shell-Aussage gibt m_W = m_Z·√3/2; Abstand zur Messung in σ; Abstand von cot θ_W = √3 zu
  γ_L. Als MS-bar-Aussage: ŝ² = ¼ gegen 0,23122.
- **Teil D (Bestandssuche, blind):** feste Begriffe „Renormierung“, „renormal“, „Maßstab“, „Skala μ“, „laufende Kopplung“,
  „running coupling“, „μ =“ zusammen mit „Kopplung“/„coupling“ in `notes/`, `wiki/`, `sources/research/parts/`. Jede Fundstelle
  wird eingeordnet: (i) der Bestand leitet eine Skala her, an der Kopplungen zu lesen sind, (ii) Lesart oder Setzung,
  (iii) anderes Thema. Skript `k933a_bestandssuche.py`.
- **Teil E (andere Wahl der dritten Kopplung, berichtet):** Rest von d² mit α_Y bzw. GUT-normiertem α₁ statt α_em bei M_Z.

## Frame und Versatz

- Werkzeug `kopplungen` (Matrixzeile, Status Lesart (Z1), OP1 offen): Messwerte im M-Frame, als Zahlen verglichen, keine
  Übersetzung. Werkzeug `ruhemassen` (belegt) für m_W, m_Z. γ_L steht unter dem Zählpostulat (Z1).
- Offene Wahl: Renormierungsschema (MS-bar gegen on-shell); beide werden berichtet.

## Hypothesen und Kriterien

- **H658a (gemeinsame Skala):** Es gibt μ* ≥ M_Z mit r₁ = r₂ = 4 innerhalb des Bandes, das heißt |ln(μ₁/μ₂)| ≤ Band (Messfehler
  2σ plus Unterschied eine gegen zwei Schleifen), mit μ₁, μ₂ ≥ M_Z.
- **H658b (Skala im Bestand):** Die Bestandssuche findet mindestens eine Fundstelle der Klasse (i), und deren Skala liegt im Band
  von μ₁ oder μ₂ oder ist M_Z.
- **H658c (verträglich mit P7, berichtet):** m_Z·√3/2 liegt innerhalb 2σ bei M_W.
- **Kontrollen:** α̂⁻¹ = α_Y⁻¹ + α₂⁻¹ bei M_Z auf 10⁻¹²; Ein-Schleifen-Lauf reproduziert die H657-Zahlen bei 1 TeV auf 2 % (andere
  Eingaben); Zwei-Schleifen-Integration mit halber Schrittweite ändert μ₁ um weniger als 10⁻⁶ relativ.

**Urteil, vorab festgelegt:**
- **trägt:** a und b.
- **trägt teilweise:** genau eines von a, b.
- **widerlegt:** weder a noch b. Ist zusätzlich c verletzt, widerspricht die Lesart „1 : 4 als Struktur“ der m_W-Zeile des Bestands;
  das wird dann ausdrücklich gesagt.

## Seed-Liste

Trüge der Treffer, könnte er höchstens eine neue Setzung nötig machen (Skala) und P7 berühren. Fallen kann kein Eintrag.
Erwartung: Zahl gleich.

## Folge, vorab festgelegt

Widerlegt: Der Treffer bleibt ein Zufall an einer nicht ausgezeichneten Skala und wird nicht weiter verfolgt; kein Register
ändert sich. Trägt (teilweise): Vorschlag an den Autor mit eigener Vorab-Notiz, keine Vorhersage. Kein offenes Problem wird
geschlossen.
