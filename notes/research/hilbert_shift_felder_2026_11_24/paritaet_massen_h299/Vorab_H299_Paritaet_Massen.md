# Vorab-Notiz H299 (k516): Paritäts-Forderung gegen Massen-Lesart (H247) und N̂ (H173)

Datum: 29.11.2026. Auftrag des Autors: „erst prüfen“ (Weggabel aus H298). Festgeschrieben vor der Rechnung.

## Frage
H298 hat gezeigt: Die Lage (N) „keine Gerade“ ist gleichwertig damit, dass die Paritäten der Generationsfelder (U_a → −U_a) Automorphismen
des Wandprodukts sind. Als möglicher Grund für (N) stand die Forderung im Raum, diese Paritäten seien Symmetrien. Hier wird geprüft, ob diese
Forderung mit den zwei Stellen verträglich ist, an denen der Bestand die Amplituden o_k = cos(δ + 2πk/3) **linear** benutzt:
die Massen-Lesart a_k = 1/√2 + o_k (H247, H245) und die Form N̂ des Re-Sektors (H173), dazu die Kopplung P = Σ Δo_c · j_ab (H258, H264).

## Vorwissen geprüft
- H247 (`spin_lift_kreis_h247`): Überlapp des Feldes mit Kopie k ist cos(δ + 2πk/3), Kern trägt cos 3δ; det der Wurzelmatrix −½ + cos 3δ/√2 (H222).
- H173 (`mischung_h173`), Skript `mischung_h174/k370_test_h174.py`: N̂(δ_ν, s_b) mit c = l₀ − 1 (l₀ = betragskleinster Eigenwert), b² = ((l₁ − l₂)² − c²)/8.
- H245: Zweigvorzeichen als Folge, Spiegelung r → 2 − r. H258/H264/H265: Kopplung der Kopien-Amplituden an die Kantenströme, Bijektion π.
- H268 (`bit_suche_h268`, k485): alle 24 Kombinationen (s, s_b, π, K). Wird hier als Vergleich benutzt.
- H290/H291: messbar im Kern; (N) zeigt 6δ ab Grad 6, (G) 3δ ab Grad 3 (H295). H293/H295: Prüfgleichung, Lage ⇔ SÂ.
- H298 (`lage_grund_h298`): Paritäts-Satz, F·J = 0 in (N).
- Das Register v5.7.0 bleibt unverändert; OP4 bleibt offen.

## Schon auf dem Papier (nicht blind)
- (P1) Auf der Matrix-Seite wirken die Vorzeichenwechsel D und −D gleich; es zählen nur die vier geraden Muster. Die geraden Muster sind in
  **jeder** orthonormalen Lage Automorphismen (auch auf der Geraden), ungerade Muster genau bei φ₃ = 0. Erwartung: Die Lesart aus H298
  „Umeichung der Mischungsmatrix verlangt Einzel-Paritäten“ ist zu stark und wird in der Ergebnis-Notiz berichtigt; (N) unterscheidet nur die
  **gemeinsame** Parität P.
- (P2) Σa_k² = 3 für jedes Vorzeichenmuster ε, Σa_k = 3/√2 + Σε_k o_k. Also K = ⅔ genau bei einheitlichem Muster. Die gemeinsame Parität
  entspricht δ → π/3 − δ (Spiegelbild des Spektrums); einzig ungerade symmetrische Funktion ist cos 3δ = 4·o₀o₁o₂.
- (P3) In N̂ ist c = √2·o_j und b² = −o_i o_k (aus Σo = 0). Unter P geht l → 2 − l.
- (P4) Die Kopplung P = Σ Δo_c j_ab ist linear in den Amplituden; unter P_ν wird s → −s.
- Überschlag vorab: Das Bild von N̂ unter P hat mit der Regel „c zum betragskleinsten Eigenwert“ b² < 0.

## Tests
- **T1 (nicht blind):** Für (N), (G) und eine Zwischenlage (χ = 45°) alle acht Vorzeichenmuster: Automorphismus ja/nein; Wirkung auf die Ströme.
- **T2 (Massen-Lesart; Zahlen blind, Vorzeichenregel nicht blind):** Spektrum a_k(ε) = 1/√2 + ε_k o_k(δ*) für alle acht Muster: Koide-Zahl,
  Massenverhältnisse gegen Messung. Dazu: Welche der acht Muster lassen alle Kernwörter der Felder bis Grad 6 fest ((N) und (G))? Das zählt,
  wie viele der drei Vorzeichen die Algebra selbst festlegt.
- **T3 (N̂; blind in den Zahlen):** P3 numerisch und symbolisch; Bild von N̂ unter P (Eigenvektoren, Eigenwerte, b²), Verhältnis
  R = Δm²₂₁/Δm²₃₁ des Bildes gegen die Messung (m_k ∝ l_k²).
- **T4 (blind):** volles Mischungsmodell (Maschinerie k485) unter P_ν (N̂ → 2 − N̂ mit Spalten nach |l| geordnet, s → −s), unter P_e
  (Zirkulant C − 1 → −(C − 1), Spalten nach |Eigenwert|) und unter beiden. Vergleich mit dem Register und mit den 24 Kombinationen aus H268.
- **T5 (blind im Ergebnis, Erwartung genannt):** Kernanteil von V_c · Y_ab (Re-Feld mal Kantenstrom der Im-Felder) für drei Platzierungen der
  Re-Felder: (i) auf den Richtungen der Im-Felder, (ii) auf der Strom-Geraden (Richtung von Y_ab gegenüber c), (iii) auf der vierten Richtung.
  Erwartung: nur (ii) gibt das Wörterbuch „Kopie c ↔ Kante gegenüber c“ (H265) als Kernzahl.
- **T6 (blind):** Starke Fassung von (ii): Re-Felder **sind** die Im-Ströme (gleiche Phase). Das legt den Versatz des Re-Sektors fest
  (aus der Stromphase; erwartet x_ν = 2φ). Prüfung gegen R und die Mischungswinkel.

## Entscheidungskriterium
- **trägt:** Massen-Lesart, N̂ und Mischung sind unter den Paritäten unverändert (alle Registerzahlen gleich), ohne neue Setzung.
- **trägt teilweise:** verträglich nur passiv (Paritäten als Umbenennung, die Ablesung dreht mit) oder mit genau einer benannten neuen Setzung
  (z. B. Platzierung des Re-Sektors), und T6 liefert keine Zahl im Fenster.
- **widerlegt:** Die Forderung „Paritäten sind Symmetrien“ widerspricht den Registerzahlen in jeder geprüften Fassung: Die Bilder unter P liegen
  außerhalb der Fenster (Massen > 3σ, Winkel > 3σ) **und** keine Platzierung in T5 trägt das Wörterbuch.
- T6 für sich: trägt, wenn R und alle drei Winkel innerhalb 2σ liegen; sonst ist die starke Fassung widerlegt.

## Werkzeuge
Python (numpy, scipy) für die Hauptrechnung `k516_test_h299.py`; Wolfram Language für die exakten Identitäten (P2, P3, Kernwörter, T5)
als unabhängige Gegenprobe `k516b_gegenprobe.wl`. Qiskit ist nicht geeignet (keine Schaltung, nicht assoziative Algebra). Ein HDL-Vergleich
entfällt (kein RUN_TAPE-Ablauf).
