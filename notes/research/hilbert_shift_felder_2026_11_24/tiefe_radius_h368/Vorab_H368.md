# H368 · Bindet die Feldgleichung den Tiefenimpuls p₈ an den Radius der Kugel?

02.12.2026, vor der Rechnung. Anlass: H367 (trägt teilweise). Dort empfängt der Feldkern C = span{1, e₈} über den Austausch exakt k(k+2), die Zahl (k+1)² aber nur bei p₈² = 1. Auftrag des Autors (2.12.2026, 22:12): „versuche es ruhig weiter, wir justieren gerade was was ist, da kann es schon mal zu den Umbenennungen kommen“. Die Bilanz-Regel ist damit kein Grund zum Anhalten. Festgehalten wird trotzdem, ob ein Seed-Eintrag wegfällt oder nur umbenannt wird. Nummern H368, k596 (Wolfram, Hauptrechnung), k596b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft.

## Idee

Die Tiefe e₈ und die drei Querrichtungen eines Tripels T spannen einen flachen Raum ℝ⁴ auf. Liest man die Tiefe als Logarithmus des Radius (r = e^τ), dann ist ℝ⁴ ∖ {0} der Zylinder ℝ × S³ und die Kugel aus H367 ist der Querschnitt bei festem τ. Die flache H270-Gleichung D = Σ_{μ∈T∪{8}} Γ_μ ∂_μ schreibt sich dann als

x̸ D = −(∂_τ + K), x̸ = Σ x_μ Γ_μ, K = −Σ_{μ<ν} Γ_μΓ_ν L_μν (Spin-Bahn-Operator, L_μν = x_μ∂_ν − x_ν∂_μ).

Der Übergang auf den Zylinder verlangt ein Gewicht w (ψ = r^{−w} χ), danach steht K − w an der Stelle, an der in H367 der Tiefenimpuls stand. Die Bindung „p₈ ∝ 1/Radius“ ist damit von vornherein da. Offen ist nur die Zahl w: Trägt sie nativ den Wert 1, dann ist p₈² = 1 hergeleitet.

## Teilweise nicht blind

Die Γ_μ erfüllen die Clifford-Relationen (H367 geprüft). Daraus ist analytisch absehbar: K² − 2K = −Δ_S³ (auf Grad n also n(n+2)), x̸ antikommutiert mit K − 3/2 (Spinor-Gewicht (d−1)/2 = 3/2 für d = 4), und C K C = 0, weil jedes Γ_μΓ_ν mit μ ≠ ν den Kern in die Richtungen abbildet. **Erwartung vor der Rechnung:** Die Gleichung erster Ordnung legt w = 3/2 fest, der Kern sieht dann n(n+2) + 9/4 = (n+1)² + 5/4, nicht (n+1)². Das Gewicht 1 gehört zur Gleichung zweiter Ordnung D² = −Δ (jede Komponente harmonisch, skalares Gewicht (d−2)/2 = 1). Blind sind: ob das für alle 35 Tripel und alle Grade gilt, ob irgendein Gewicht auf dem Kern nativ ausgezeichnet ist (etwa durch Symmetrie von C(K − w)C oder durch G), und wie die 14 Richtungen zerfallen.

## Vorwissen geprüft

H270 (Symbol, J = −G² − 5/4 gesetzt, Versatz ½), H288 (Gewicht ½ des Spin-Lifts, −G² = 2C + ¼), H318 (Tiefen-Erzeuger als Produkt, Lichtkegel), H362 (Laplace-Moden der Hopf-Sphäre), H365 (kubischer Dirac-Operator, (k+1)² ohne Herleitung), H366 (b frei), Erkundung Spinpartner (D_a = 2σ·J_R + a, gleiche Zweigquadrate nur bei a = 1), H367 (BB† = k(k+2) C, C H² C = (k(k+2) + p₈²) C). Ein Zylinder- oder Kegelbild der Tiefe ist im Repo nicht gerechnet (Suche nach „Zylinder“, „Kegel“, „konform“ in `notes/research/hilbert_shift_felder_2026_11_24/` und `notes/research/predictions/`: nur Wortnennungen ohne Rechnung). Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

Für alle 35 Tripel T, Grad n = 0…4 der harmonischen Polynome auf ℝ⁴ (Dimension (n+1)²), Faser ℂ¹⁶:

1. K als Matrix; Prüfung K² − 2K = n(n+2) und Spektrum von K.
2. Gewicht w*: Zahl c mit x̸ K_n + K_{n+1} x̸ = c x̸ (als Abbildung Grad n → n+1); w* = c/2.
3. Kern: C K C, C K² C, C (K − w)² C für w = w*, w = 1, w symbolisch; dazu der Austausch C K A K C.
4. Richtungen: Spektrum von A (K − w*)² A.
5. Kontrolle: x̸ D = −(E + K) mit Euler-Operator E auf Polynomen; D² = −Δ.
6. Kontrolle mit H367: Einschränkung auf die J_R-Hälfte gibt BB† = n(n+2) C zurück.

## Kriterien

- **Trägt:** Die Feldgleichung (erste Ordnung, H270) legt auf dem Kern ohne Wahl das Gewicht w mit w² = 1 fest, für alle Tripel und n. Dann ist p₈ = 1/R hergeleitet und (k+1)² folgt.
- **Trägt teilweise:** Die Bindung p₈ = w/R ist nativ, aber w ist 3/2 (Kern sieht (n+1)² + 5/4), oder w = 1 nur bei Lesart des Kerns als Feld zweiter Ordnung. Die offene Wahl ist dann „welche Ordnung trägt der Kern“.
- **Widerlegt:** Kein Gewicht ist nativ festgelegt, oder das Ergebnis hängt vom Tripel ab, oder C K C ≠ 0.

**Seed-Liste:** Bei „trägt“ würde der Teil von S2/C2, der (k+1)² gegen k(k+2) wählt, hergeleitet; Z1 hinge dann nur noch an C1 und der Lesart des Zählpostulats. Bei „trägt teilweise“ bleibt die Zahl gleich, und es wird festgehalten, ob die Wahl nur umbenannt ist (p₈² = 1 → „Kern ist Feld zweiter Ordnung“). Kein Parameter wird an β angepasst.
