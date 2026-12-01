# Vorab H255 (k472): Faktor 2/3 aus der Rahmenbasis der Kopien und Vorzeichenbit aus der Orientierung von H251

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Auftrag Marc („weiter“, 02:02 MEZ) über den Koordinator; Folgekandidat aus H254.
Nummern H255/k472 gegen `origin/main` (e4ca150) geprüft. **Einstufung:** Teil A überwiegend nicht blind (von Hand vorab), Teil B blind bis auf F3.

## Vorwissen geprüft
- **H254/k471:** W2Δ (Änderung des K₂-Kernanteils Vakuum minus Baum) hat Kantenwerte z_k = −i√2·(o_k^vac − o_k^Baum)·(Vorzeichen aus (d2), (d4)),
  Lage 150° − x/2 nach (d4), −31,13° nur mit gesetztem Vorzeichenbit; κ = 2√6 sin(x/2), κ/κ*(iv) = 1,5256, κ/κ_iii = 1,4817 (→ 3/2 für x → 0).
  Stromvariante W1: −32,27° mit Bit, Stärke √6 (verworfen). Gegenüber-Regel (d3) nötig.
- **H251/k468:** L(e₈) wählt das Fourier-Dual mit P₀₁P₁₂P₂₀ = e^{−3iδ}, also die zyklische Orientierung 0→1→2→0. R(e₈) gäbe das falsche
  θ₁₂-Vorzeichen. Auf dem Kern wirken L(e₈) und R(e₈) gleich.
- **H249/k466:** N̂₀₂ = √2·o₁, b² = −o₀o₂; am Baum (δ_ν = π/6) ist o₂ = 0, also b = 0 (TM1-Baum). Im Vakuum o₂ = −sin x.
- **H252/k469:** Regel (iv), κ*(−30°) = 0,063074; Regel (iii) κ = √2 tan x / cos a.
- **H253/k470:** G_anti = ℤ₃-geladen und T-ungerade.
- **k290:** Vorzeichen von c₂ frei; K₂ ≥ 0.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser trifft zu.
- **Bilanz-Regel:** H252 trägt teilweise, H253 widerlegt, H254 trägt teilweise. Trägt H255 wieder nur teilweise zur selben Voraussetzung
  (Vorzeichen/Stärke der θ₁₂-Störung), folgt vor dem nächsten Test eine Bilanz.

## Von Hand vor der Rechnung (nicht blind)
1. **Woher 3/2 kommt.** In erster Ordnung in x ist Δo = (Δo₀, Δo₁, Δo₂) ≈ (x/2, x/2, −x): Nur die Knotenkopie 2 (o₂ = 0 am Baum) ändert sich um −x,
   die beiden anderen gleichen sie aus (Summe null). Auf die Kanten gelegt ist W2Δ = (3/2)·(G_anti-Teil eines Stroms allein auf der Kante (0,1) mit
   Betrag √2·|Δo₂|). Regel (iii) ist genau dieser Einzelkantenstrom. Der Faktor 3/2 ist also „alle drei Kopien“ gegen „nur die Knotenkopie“.
2. **Rahmenmetrik.** g_kl = ⟨w_k, w_l⟩ = cos(2π(k−l)/3) hat Eigenwerte 3/2, 3/2, 0. Frame-Koeffizienten c = g⁺o = (2/3)·o (duale Basis),
   Überlappe o = g·c. Wird die Störung als Koeffizient gelesen, N̂ aber als Überlapp (√2 o_k, H249), entsteht 2/3, aber mit zwei verschiedenen
   Lesarten im selben Operator. Eine einheitliche Lesart gibt Faktor 1 (beide Überlappe) oder ändert N̂ um 2/3 (beide Koeffizienten).
3. **Knotenkopie-Regel F3.** z nur für Kopie 2: P₀₁ = ∓i√2 sin x, Lage ±30° bzw. ∓150°, κ = (2/√3)·√2·sin x = 0,06463, κ/κ*(−30°) = 1,0247
   (+2,5 %). Unter (d4) liegt F3 bei +150° (gegenüber dem Fenster), wie W2Δ.

## Ansatz
Alles wie k471 (Sedenionen, Felder, (d1)–(d3), Maschinerie k463/k466). Neu:

**Teil A: Kandidaten für die Stärke** (Richtung jeweils aus dem Kandidaten selbst):
- **F1 (duale Rahmenbasis):** Kantenwerte = Frame-Koeffizienten von W2Δ, z_k → (2/3)·z_k. Konsistenzprüfung: dieselbe Lesart auf N̂ angewandt
  (Nebendiagonale √2 o_k → (2/3)√2 o_k) – trägt das Spektrum noch die Leptonenmassen (Massenfit wie k466, Wurzeln, Δm²-Verhältnis)?
- **F2 (natürlicher Gradient):** Störung in Überlapp-Einheiten nach Hebung mit g⁺ und Senkung mit g: Faktor 1 (Bericht, W2Δ unverändert).
- **F3 (Knotenkopie):** nur die Kopie, deren Überlapp am Baum verschwindet, trägt ihre Änderung auf ihre Kante; Auswahl der Kopie per Rechnung
  (argmin |o_k^Baum|), nicht per Hand.

**Teil B: Vorzeichen aus der Orientierung.** (d4) wird ersetzt durch eine Orientierungsregel: Die Amplitude z_k steht im Eintrag der Kante in
Umlaufrichtung, die konjugierte im Gegeneintrag.
- **O+ (zyklisch, 0→1→2→0):** Einträge (0,1), (1,2), (2,0). Das ist die Orientierung, die H251 der Linksmultiplikation L(e₈) zuordnet.
- **O− (antizyklisch, 0→2→1→0):** Einträge (0,2), (2,1), (1,0); entspricht R(e₈).
- Für W1, W2Δ, F1 und F3 je O+ und O−: Lage nach Abzug des Umlaufs, Umlauf-Anteil, f_anti.

## Tests und Kriterien
- **A (Stärke):** |κ_F/κ*(a_F) − 1| < 5 % und die Lesart ist auf N̂ und Störung einheitlich (bei F1: N̂ mit Faktor 2/3 trägt die Massen mit
  |Δm²₂₁/Δm²₃₁ − Daten| < 3σ und dieselbe Zweigwahl; bei F3: als neue Setzung ausgewiesen, Konsistenz nicht anwendbar).
  Erwartung: F1 Stärke erfüllt (+1,7 % gegen (iv)), Konsistenz verletzt; F2 nicht erfüllt (1,53); F3 Stärke erfüllt (+2,5 %), aber neue Setzung.
- **B (Vorzeichen, blind außer F3):** Die Orientierung O+ (H251, L(e₈)) bringt den Kandidaten ins Fenster [−40°, −18°] und f_anti nach Abzug des
  Umlaufs ≥ 0,9.
  - Erwartung nur für F3 (von Hand): O+ setzt Kopie 2 auf (0,1) wie (d4), also +150° (nicht erfüllt); O− setzt sie auf (1,0), also −30°.
  - Bricht O+ das Fenster und O− nicht, ist das Vorzeichenbit **nicht** dieselbe Wahl wie L(e₈) aus H251, sondern die entgegengesetzte.
- **B2 (blind):** volles Modell mit Regel (iv) bei jeder Lage im Fenster: θ₁₂, θ₂₃, δ_CP, m_ββ; und mit der eigenen Stärke des Kandidaten:
  θ₁₃-Abweichung.

**Urteil (vorab):**
- **trägt:** ein Kandidat erfüllt A (einheitliche Lesart, ohne neue Setzung) und B mit O+.
- **trägt teilweise:** ein Kandidat erfüllt A oder B; oder A nur mit neuer Setzung (F3).
- **widerlegt:** kein Kandidat erfüllt A oder B.
- Teil A und Teil B bekommen je ein eigenes Urteil.

## Werkzeuge
Python `k472_test_h255.py` → `k472_out.txt` (Maschinerie k471/k466). Wolfram `k472b_gegenprobe.wl` → `k472b_out.txt` (exakt: Rahmenmetrik,
Δo in x, Kantenformen unter O±, Lagen symbolisch). Qiskit und HDL-Vergleich nicht einschlägig.

## Gesetzt
Alles aus H246–H254. Neu nur hier: Orientierungsregeln O± (statt (d4)), F1–F3 als Lesarten. OP4 bleibt offen, φ bleibt Messzahl, eingefrorene
Vorhersagen (Register v5.6.0) werden nicht geändert.
