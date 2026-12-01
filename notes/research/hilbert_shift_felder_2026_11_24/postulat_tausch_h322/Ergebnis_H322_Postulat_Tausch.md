# Ergebnis H322 (k550): Als Symmetrie des ganzen Feldes gibt „t = it“ den Baum (φ = 0, m_e = 0) und keine lichtartige Mode; haltbar ist nur die eingeschränkte Fassung

**Datum:** 2026-12-01. **Vorab:** `Vorab_H322_Postulat_Tausch.md` (Commit 290e9c3, vor der Rechnung).
**Urteil: widerlegt als Symmetrie des ganzen Feldes** (K1 erfüllt, K2 und K3 nicht; so erwartet). **Überwiegend nicht blind:** Die Wirkung
des Tauschs und die festen Lagen standen auf Papier. **Blind** waren die Reste in 𝕊, die vollständige Liste der Tausche, die Zahlen an den
festen Punkten und das Bruchmuster außer G. OP1 bleibt offen, das Register bleibt beim Zählpostulat. Für φ wurde kein Wert gesucht.

## Werkzeuge und Prüfungen
- `k550_test_h322.py` → `k550_out.txt` (Python: numpy, scipy `expm`, mpmath; 𝕊 mit dem Produkt aus k253/k464). Keine Warnungen.
- `k550b_gegenprobe.wl` → `k550b_out.txt` (Wolfram Language, exakt, S(t) = MatrixExp[tG] symbolisch). Alle gemeinsamen Aussagen und Zahlen
  stimmen. Meldungen (Symbol::undefined2, General::messages) stehen in der Ausgabedatei; kein Wert ist betroffen.
- Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen: Fortsetzungen des Tauschs nur aus S(θ), C und der Phase ψ = e^(2πi/3) (die Automorphismen und der Spin-Lift des Bestands);
  Felder der Form F = z + u_δ(p); Ablesung a_k = Re z + cos(δ + 2πk/3) wie H247.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | X_T = S(π/3)∘C ist eine Involution von 𝕊 (kein Automorphismus), vertauscht im Kern 1 und e₈ (bis aufs Vorzeichen) und erfüllt X(θ₀)·D_θ·X(θ₀)⁻¹ = D_(θ₀−θ) mit x₈ ↦ −x₈ (symbolisch exakt). Fest ist die Gleichung D_(π/6), also die Lage mit Kern bei 45° (H247). | K1 | **erfüllt** |
| B | Alle Tausche S(θ₀)C·ψ^k: Kern-Spiegelung an ±45° genau für θ₀ = π/3, π, 5π/3 (modulo 2π). Feste Richtungsphasen dann **δ = π/12 + nπ/6**, sonst keine. Das ist die Menge aus H293. Am festen Punkt δ = π/12 (Im-Baum): Wurzeln (0; 0,4483; 1,6730), K = ⅔, **m_e = 0, m_μ/m_τ = 7 − 4√3 = 0,0718 (+20,7 %)**. Der Datenpunkt δ = π/12 − φ liegt 2,27° daneben und ist unter keinem Tausch fest. | K2 | **nicht erfüllt** |
| C | Für die feste Gleichung D_(π/6) gilt X_T·M(a, b)·X_T⁻¹ = −M(a, b) für **alle** (a, b). Mit x₈ ↦ −x₈ ist jede Mode symmetrisch; die Symmetrie erzwingt |a| = |b| nicht. | K3 | **nicht erfüllt** |
| D | Unter X_T fest: Kern bei 45°, das Feld am Baum, J, der Kompensator ½(1 + J), g = ½ + J. Umgekehrt: G und L(e₈). Weder noch: Datenfeld der geladenen Leptonen (Überlapp 0,9984), Datenfeld der Neutrinos (0,9514), Feld am Re-Baum (0,4330). | Bericht | blind |
| E | Eingeschränkte Fassung: K = ⅔ (Messwert 0,43σ daneben); β = ½ ln 3 ⇒ m_W = 80,3572 GeV (−0,69σ), Ω_m = 0,301737. Register (Zählpostulat): 80,3615 GeV, 0,301847. | Bericht | – |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Den Tausch gibt es als Abbildung des Bestands: Konjugation mal Spin-Lift um π/3.
- **K2 nicht erfüllt.** Ein Feld, das unter dem Tausch fest ist, steht am Baum: Elektron masselos, m_μ/m_τ um 21 % daneben. Die Daten liegen
  um den Versatz φ daneben.
- **K3 nicht erfüllt.** Der Tausch ist eine Spiegelung; er kehrt den Tiefen-Erzeuger um und lässt M² fest. Die lichtartige Mode folgt nicht.
- **Widerlegt als Symmetrie des ganzen Feldes.**

## Was die Rechnung zeigt
1. **„t = it“ ist im Bestand eine Spiegelung, kein Faktor i.** Der Tausch 1 ↔ e₈ im Kern setzt sich eindeutig fort zu S(π/3)∘C. Das ist die
   halbe Kopien-Drehung zusammen mit der Konjugation. Als Spiegelung wirkt sie auf die Wand wie die Zeitumkehr in H317 (A1): Sie lässt u² frei.
   Der Faktor i aus H318 (Polarisation 1 ∓ i·e₈ gegen Kern 1 ± e₈) ist etwas anderes und kommt in keiner Abbildung des Bestands vor.
2. **Der feste Punkt des Tauschs ist der Baum.** Kern bei 45° und δ = π/12 + nπ/6 sind zusammen genau die Lage, an der die starre Familie
   K = ⅔ gibt (H247), an der die Kantenströme eine Darstellung bilden (H293) und an der die kleinste Wurzel null ist (H245). Diese drei
   Befunde haben damit einen gemeinsamen Namen: fest unter dem Tausch.
3. **Die Daten brechen den Tausch in den Richtungen, nicht im Kern.** Der Kern der Daten ist fest (K = ⅔ auf 0,43σ), die Richtung ist um φ
   verschoben. Der Versatz φ ist also das Maß, um das die Richtungen den Tausch brechen. Das ist eine Umformulierung von H273 (gemeinsamer
   Versatz gesetzt); ein Wert für φ folgt nicht, und es wurde keiner gesucht.
4. **Die Neutrinos sind nicht einmal nahe am festen Punkt.** Mit Kern bei 45° und δ = π/6 − φ liegt das Feld 12,7° von der festen Phase weg.
   Der Re-Baum (Kern 90°, δ = π/6) ist unter einer anderen Abbildung fest, einem Automorphismus mit θ₀ = 2π/3, nicht unter dem Tausch.
5. **Die Eingabe ½ ist tauschfest, G nicht.** g = ½ + J bleibt fest, G = −L(e₈)·g kehrt sich um (wie unter der Konjugation allein). Der
   Tausch unterscheidet also nicht zwischen g und dem Kompensator; die Tiefe ½ ln 3 legt er nicht fest.

## Die eingeschränkte Fassung, festgehalten für die Alternativlesart
Als Symmetrie des ganzen Feldes ist das Postulat mit den Daten unverträglich. Haltbar ist nur:
- **(T1) Der Kern des Feldes ist fest unter dem Tausch 1 ↔ e₈.** Folge: K = ⅔ (Koide), geprüft auf 0,43σ.
- **(T2) Die Mode an der Wand zu M ist lichtartig** (in der Feldgleichung mit Minkowski-Zeit; H318). Folge: u² = 0.
- Mit den unverändert gesetzten Stücken (x₈ ist die Wand zu M; sie trägt die Rapidität ½ ln 3 von G, H288; Anschluss 1, H275) folgt
  β = ½ ln 3, m_W = 80,3572 GeV.
(T1) und (T2) sind zwei Aussagen. Dass sie „derselbe Tausch“ sind, gilt nur in der Lesart „Richtung mal Kern“ aus H317; die Feldgleichung
verbindet sie nicht (H318), und die Fortsetzung auf das ganze Feld trennt sie (hier: (T1) folgt, (T2) nicht). Die Alternativlesart hat damit
gegenüber dem Stand vor H317 dieselbe Zahl gesetzter Stücke, aber in klarerer Form: u² = 0 heißt „lichtartige Mode“, und die Spiegel-Lesart
ist die Minkowski-Zeit. **Das Register bleibt beim Zählpostulat.**

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| X_T = S(π/3)∘C: Involution, Kern-Tausch, D_θ ↦ D_(π/3−θ) mit x₈ ↦ −x₈ | **hergeleitet** (exakt) |
| Feste Lagen: Kern ±45° mit δ = π/12 + nπ/6; fester Punkt = Im-Baum | **hergeleitet** (Liste blind) |
| Tausch erzwingt keine lichtartige Mode | **hergeleitet** |
| Bruchmuster (Teil D) | gerechnet (blind) |
| (T1) Kern tauschfest; (T2) Mode lichtartig | **gesetzt** (eingeschränkte Fassung; zwei Stücke) |
| φ als Maß der Brechung in den Richtungen | Umformulierung von H273, kein Wert |
| Gemeinsamer Name „tauschfest“ für H245, H247, H293 | **nachträglich** |
| ½ ln 3 im Fenster von m_W | **nachträglich** (H271) |

## Bilanz der Setzungen H317, H318, H322
- **H317 (trägt teilweise):** Tausch am Kern und am Erzeuger je eine scharfe Bedingung; Kopplung über „Richtung mal Kern“ gesetzt.
- **H318 (trägt teilweise):** Produktform und Spiegel-Lesart aus der Feldgleichung; lichtartige Mode und Faktor i gesetzt.
- **H322 (widerlegt):** Der Tausch als Symmetrie des ganzen Feldes gibt den Baum und keine lichtartige Mode.
- **Wohin die offene Wahl gewandert ist:** von „warum u² = 0“ zu „warum ist die Mode an der Wand zu M lichtartig“. Die Koide-Seite ist
  abgetrennt: (T1) erklärt K = ⅔ als Tauschfestigkeit des Kerns, aber nicht, warum nur der Kern und nicht die Richtungen fest sind.
- **Ist das Ziel selbst gesetzt?** Ja (½ ln 3 nachträglich; x₈ als Wand zu M ist Lesart).
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Die Trennung Kern/Richtung ist durch G gegeben (Ladungen 3/2 und ½), nicht gewählt.
- **Empfehlung:** Strang anhalten. Was die Idee hergab, ist ausgeschöpft: drei Tests, kein Grund für u² = 0, aber zwei frühere Setzungen
  weniger (Spiegel-Lesart, Produktform) und ein gemeinsamer Name für drei Befunde am Baum.

## Festschreibung (unverändert)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart, mit (T1), (T2)).

## Nummern
H322, k550, k550b. Nächste freie Nummern nach Stand dieses Threads: H323, k551 (H320, H321 und k544 bis k549 liegen beim parallelen Thread;
vor Vergabe gegen `main` und offene Zweige prüfen).
