# Vorab-Notiz H564 (k833): Trägt der Bestand ein Weil–Deligne-Paar mit q = Primzahlpotenz?

**11.12.2026, vor der Rechnung festgeschrieben.** Anlass: Marcs Auftrag im Thread „Material über Shtukas sammeln“
(„mach das mal und schaue ob das mit der Anbindung funktioniert, ansonsten prüfe ob der HC oder die Sphäre oder ein anderer
Teil des Companion die Definitionen trifft“). Vorlage: `/mnt/project-files/shtuka-material/Shtukas_Anknuepfpunkte_Companion.md`,
Punkt B (Weil–Deligne gegen Wandalgebra). Nummern: H563/k832 sind im Zweig `claude/project-thread-2k7i0q` vergeben, daher H564, k833.

## Definitionen (aus der Langlands-Literatur, hier fest)
- **D1 Weil–Deligne-Paar:** F invertierbar, N ≠ 0 nilpotent auf einem endlichdimensionalen Raum, F N F⁻¹ = q⁻¹ N mit q = p^f
  (p prim, f ≥ 1).
- **D2 zahme Relation:** σ endlicher Ordnung teilerfremd zu p, F σ F⁻¹ = σ^q.
- **D3 elementare Modifikation (Shtuka-Bein, minuskulär):** Änderung vom Rang 1 an einem Punkt.
- **D4 Isokristall-Slope:** Slope d/h rational.

## Vorwissen geprüft
- Companion: Drinfeld, Shtuka, Langlands, Hecke, Isokristall nirgends; „Frobenius“ nur als Norm (v5-r23, v5-r31).
- H276 (k493): Fluss ψ = cosh s + j sinh s, Anteile auf e_∓ im Verhältnis e^{−2s}.
- H288 (k505): G = −L(e₈)(½ + J), J = L(e₈)⁻¹R(e₈), Portgewichte 3/2 (Kern, J = +1) und −½ (Richtungen); k505-Ausgabe nennt
  „Betragsverhältnis 3 : 1 = e^(2 p0)“, p0 = ½ ln 3. **Daher ist q = 3 für w = ½ analytisch bekannt: Teil a ist nicht blind.**
- H271/H491: ½ ln 3 ist Alternativlesart zu Z1 (Zählpostulat β_sym = 0,5494056), nur m_W trennt.
- H287/H289 (k506): 336 Leck-Scherungen M = L_x L_y, nilpotent, ruhender Rest span{1, e₈}.
- H559 (k828): Stelle D = (S/2)·1 + u, u = (Δ/2) j + ε i, Deckel u² = 0 (Rang 1, Jordan-Block); „die Tiefe ½ ln 3 kommt in der
  Stelle nicht vor“.
- HC (v4.8.0-r04.1): C = ½(1 + J), A = ½(1 − J). Sphaera-Kaskade (r04.2): geschachtelte Projektionen.
- k793: τ₀/2π irrational (Niven).

## Frame-Werkzeug-Matrix
Werkzeug „F N F⁻¹ = q⁻¹ N“: q ist ein Eigenwertverhältnis, invariant unter Ähnlichkeit, also frame-invariant. Rechen-Frame: keiner
(Wandalgebra bzw. HC auf beliebigem Raum). Übersetzt wird nur die Lesart von β_sym in Teil b (als Geschwindigkeit w in M oder als
Rapidität wie in H271); beide Lesarten werden ausgewiesen.

## Teile und Kriterien
- **H564a (HC + Gewicht, exakt, nicht blind).** Für jede lineare Involution J und Gewicht w ∈ (0,1): mit F_w = 1 + wJ und
  N = A X C (X beliebig) gilt N² = 0, J N J = −N und F_w N F_w⁻¹ = q(w)⁻¹ N mit q(w) = (1+w)/(1−w) = e^{2 artanh w}; außerdem
  ½ + J = J·(1 + ½J). *Erfüllt*, wenn alles symbolisch exakt gilt (Python/sympy, Wolfram-Gegenprobe).
- **H564b (Register, das eigentliche „Anbindung funktioniert“).** q für die vorab feste Liste: w = ½ (H288), β_sym als w (q = (1+β)/(1−β)),
  β_sym als Rapidität (q = e^{2β}), K = ⅔, λ = ⅔, 1/γ_L. *Erfüllt* nur, wenn der Registerwert Z1 in einer der zwei Lesarten
  **exakt** eine ganze Primzahlpotenz gibt. Erwartung: nicht erfüllt (≈ 3,4386 bzw. ≈ 3,0003).
- **H564c (Stelle, Achse blind).** Für u_D = j + i (Deckel) alle Einheiten m ∈ span{i, j, k} mit [m, u_D] = λ u_D bestimmen; dann q = e^{2η}
  an den dokumentierten Stellenpunkten (Ziel η_t mit cosh 2η_t = γ_L; c1 cosh 2η = √3; c2 cosh² 2η = 5 + 4√2). *Erfüllt*, wenn ein
  dokumentierter Punkt exakt eine Primzahlpotenz gibt. Erwartung: nicht erfüllt.
- **H564d (Sedenionen, blind).** Für alle 336 Leck-Scherungen M = L_x L_y (Bau wie k506): Anteil J-ungerade (M − JMJ)/2 und Zahl der
  rein J-ungeraden M (JMJ = −M). *Erfüllt*, wenn mindestens ein M rein J-ungerade ist; dann ist (1 + ½J, M) ein Bestandspaar mit q = 3
  ohne neue Wahl.
- **Bericht ohne Kriterium:** Sphaera-Kaskade als Filtration (jede Graduierung gibt D1 für jedes q, keine Auswahl); D3 (Rang 1 am Deckel,
  H559); D4 (τ₀ irrational, k793); D2 für σ = J bzw. Ad(k) (Ordnung 2, q ungerade).

## Urteilsregel
- **trägt:** b erfüllt.
- **trägt teilweise:** a erfüllt und (c oder d) erfüllt.
- **nur umbenannt:** nur a erfüllt (q = 3 ⇔ Gewicht ½ ⇔ Tiefe ½ ln 3; kein Grund im Bestand für „q Primzahlpotenz“).
- **widerlegt:** a nicht erfüllt.

## Seed-Liste
Berührt: Z1 (β_sym) und die Restannahme „Tiefe ½ ln 3 mit u² = 0“. Senken könnte der Test Z1 nur mit Urteil „trägt“ (Teil b) und einem
Bestandsgrund für Primzahlpotenzen; den gibt es nicht. Erwartung: Zahl der Einträge gleich.

## Werkzeuge
Python (sympy exakt für a–c, numpy wie k506 für d), Wolfram-Gegenprobe für a–c (`k833b_gegenprobe.wl`). Qiskit nicht geeignet (keine
Schaltung). Ausgaben in `k833_out.txt`, `k833b_out.txt`.
