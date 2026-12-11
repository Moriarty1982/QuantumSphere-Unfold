# Vorab-Notiz H561 (k830): Trägt die Feldgleichung D_θ die Wandkette, wenn der Winkel über die Tiefe ein Profil hat (nicht linear)?

Stand 11.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Wahl des Autors auf der Karte nach Runde v5-r81
(„Wandprofil rechnen (H561)“). Bezug: OP1, Wandkette, H318, H554, H556, H558, Bilanz in Ergebnis_H558. Nummern H561, k830 gegen `main`
und die Zweige auf GitHub geprüft (frei).

## Frage
H554, H556 und H558 hatten den Winkel θ(x) linear gesetzt (ebene Welle). Ergebnis dort: D_θ kennt von den Querraten nur die
Quadratsumme, eine reelle Tiefenrate K_ρ ≠ 0 lässt nie einen Jordan-Block zu, die Wandkette ist mit linearem Winkel kein Lösungstyp.
Offen blieb die einzige nicht geprüfte Variante: ein **Wandprofil**, θ(x) = Θ(ρ) + K·ℓ + K_perp·m mit Θ, das nur über eine endliche
Tiefe dreht (gesamter Drehwinkel Δ, Breite w oder Tiefe d). Gibt ein solches Profil der Feldgleichung eine ausgezeichnete Lösung
(„Wand“), und trägt deren Bedingung die Zahlen der Kette (Tiefenrate 2, Tiefe ½ ln 3, Ringrate 2 mit Meridianrate 1 oder 2)?

## Vorwissen geprüft
- **H554 (k823):** mitgedrehter Rahmen f = S(θ)φ, Tiefen-Erzeuger M = L₈·[iω + (K·L(n_ℓ) + K_perp·L(n_m) + K_ρ·L₈)·G] (V1);
  det M = ((2ω + iK_ρ)² − κ²)⁶·(…)²/2¹⁶, κ² = K² + K_perp²; Jordan-Block nur bei K_ρ = 0 und κ = 2ω.
- **H556 (k825):** auf einem 12-dimensionalen Unterraum U (ganz in den Richtungen) M = ω·J_m + (κ/2)·I_w, Wandalgebra sechsfach;
  Gewicht ½ von G auf den Richtungen. **H558 (k827):** Tiefe als dritte Querrichtung, nur Dispersionsbeziehung.
- **H318 (k542):** j ↔ i·L(e₈), u² = 0 ist der Lichtkegel. **H280, H288, H552:** Kette: u_eff = j + (K_ρ/2)·i, Rang 1 bei K_ρ = 2,
  Tiefe ½ ln 3. **k787, k793:** τ₀ = −2·arctan(3/√2), β₄ = 0,549417509, Fenster (0,54907; 0,54978).
- Suche nach „Profil“, „Knick“, „kink“, „Rampe“, „tanh“ zusammen mit D_θ oder Feldgleichung unter `notes/research/`: nur der Hinweis in
  Ergebnis_H558 („nicht gerechnet“) und die Kandidatenliste in Ergebnis_H560. Kein Vorbefund.

## Aufbau
𝕊 und Operatoren wie k823/k825 (Kopf kopieren). Mit ρ-abhängigem Winkel wird die Gleichung im mitgedrehten Rahmen
∂_ρ φ = M(ρ) φ, M(ρ) = L₈·[iω + (K·L(n_ℓ) + K_perp·L(n_m) + Θ′(ρ)·L₈)·G] (V1, x₀ = it, Moden konstant in ℓ und m).
Das Feld selbst ist f = S(θ)φ; verglichen wird immer die Übertragung im Feld f, also S(Θ(ρ₂))·T_φ(ρ₁ → ρ₂)·S(Θ(ρ₁))⁻¹.
- **Teil a (Reduktion).** Ist U unabhängig von Θ′ (P_U vertauscht mit dem Θ′-Term), und gilt auf U exakt
  M(ρ) = (ω + iΘ′(ρ)/2)·J_m + (κ/2)·I_w (oder die Form mit anderem Vorzeichen, die die Rechnung ergibt)? Wie wirkt der Θ′-Term auf dem
  4-dimensionalen Rest und auf dem Kern (Bericht)?
- **Teil b (Profile).** Vier vorab festgelegte Profile: P1 scharfer Knick (Sprung um Δ), P2 Rampe (Θ′ = K_ρ auf [0, d], Δ = K_ρ·d; das
  ist das Bild der Kette: Drehung mit fester Rate über eine endliche Tiefe), P3 Θ = (Δ/2)(1 + tanh(ρ/w)), P4 Θ = (Δ/2)(1 + erf(ρ/w)).
  Zwei vorab festgelegte Wand-Bedingungen im Sektor U:
  - **W1 (einseitig):** Für ω < κ/2 (außen schwingende Lösungen e^{±iμρ}, μ² = κ²/4 − ω²) ist der Reflexionskoeffizient r null bei
    Δ ≢ 0 (mod 2π). Für ω > κ/2 (außen e^{±λρ}) gibt es eine beidseitig abklingende Lösung.
  - **W2 (Rang 1):** Die Übertragung im Feld f über das Profil ist parabolisch (doppelter Eigenwert, nicht diagonalisierbar, genau ein
    ruhender Strahl), das Abbild von u² = 0.
  Gesucht sind die Lösungsmengen von W1 und W2 in (ω, κ, Profilparameter), numerisch (Integration, Schranken 10⁻⁹) und wo möglich
  geschlossen (P1, P2).
- **Teil c (Zahlen der Kette).** Bei ω = 1 (Wandeinheit) und κ² ∈ {5, 8} (K = 2 mit K_perp = 1 oder 2):
  c1: Rampe mit K_ρ = 2 und d = ½ ln 3: gilt W1 oder W2 (|r| bzw. relative Diskriminante < 10⁻⁶)?
  c2: Rampe mit K_ρ = 2, d frei in (0, 4π]: liegt eine Lösung von W1 oder W2 bei d ∈ {½ ln 3, π, 2π} (relativ 10⁻³)?
  c3: P3 und P4 mit w ∈ {1, ½ ln 3}, Δ frei in (0, 2π): liegt eine Lösung bei Δ ∈ {ln 3, |τ₀|, 2π − |τ₀|, π} (relativ 10⁻³)?
  Zu c2 und c3 die Zufallserwartung (Zahl der Lösungen im abgesuchten Bereich mal Trefferbreite durch Bereich, summiert).
- **Teil d (Bericht, kein Kriterium).** ω frei bei κ² ∈ {5, 8}; elliptische Lesart (reelle Rate a statt iω); Verhalten am Null-Punkt
  κ = 2ω; der 4-dimensionale Rest.

## Entscheidungskriterien (fest)
- **H561a:** Teil a gilt exakt (Reste ≤ 10⁻¹², Gegenprobe Wolfram), U hängt nicht vom Profil ab.
- **H561b:** Für mindestens zwei der Profile P2 bis P4 hat W1 oder W2 eine nichtleere Lösungsmenge mit Δ ≢ 0 (mod 2π), die eine echte
  Bedingung ist (Kodimension 1 oder höher im Raum der Parameter, nicht überall erfüllt) und nicht mit der Null-Bedingung κ = 2ω
  zusammenfällt.
- **H561c:** Mindestens ein Treffer in c1, c2 oder c3, **und** die summierte Zufallserwartung von c2 und c3 ist höchstens 0,05.
- **Urteil:** *trägt*, wenn a, b und c gelten. *Trägt teilweise*, wenn a und b gelten und c nicht (dann gibt ein Profil der Feldgleichung
  eine Wand-Bedingung, aber nicht die Zahlen der Kette). *Nur umbenannt* (zählt als widerlegt), wenn a gilt und die Lösungsmengen in b
  leer sind oder nur κ = 2ω bzw. Δ ≡ 0 enthalten. *Widerlegt*, wenn a nicht gilt.
- **Was nicht zählt:** weitere Profile, Breiten, Winkel oder Bedingungen, die nach der Rechnung dazukommen; P1 (siehe unten); ein
  Treffer bei ω ≠ 1; Abgleich mit dem m_W-Fenster.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind (von Hand vor dieser Notiz gerechnet, unter der in Teil a erwarteten Form): Der Θ′-Term lässt sich auf U durch Phasen
  e^{±iΘ/2} wegdrehen und steht dann als Phase e^{∓iΘ} an der Kopplung κ/2. Für den scharfen Knick P1 folgt aus der Stetigkeit
  e^{iΔ} = (ω + λ)/(ω − λ) mit λ² = ω² − κ²/4. Für ω > κ/2 ist die rechte Seite reell und größer als 1, also keine beidseitig
  abklingende Lösung außer am Null-Punkt. Für ω < κ/2 ist r = 0 bei Δ = 2·arctan(μ/ω): bei ω = 1 ist das 2·arctan(½) = 0,9273 für
  κ² = 5 und π/2 für κ² = 8. Die Winkel-Liste in c3 wurde **nach** Kenntnis dieser zwei Zahlen aufgestellt; sie enthält sie nicht, und
  P1 zählt deshalb in keinem Kriterium. Die Form 2·arctan(·) ist dieselbe wie bei τ₀ = −2·arctan(3/√2); μ/ω = 3/√2 hieße κ² = 22ω², das
  ist kein Punkt der Kette. Das wird als Bericht geführt, nicht als Treffer.
- Blind: Teil a im vollen 16-dimensionalen Raum (ob U wirklich profilunabhängig ist, Rest und Kern), die Rampe endlicher Tiefe, die
  glatten Profile, W2 überhaupt, alle Zahlen in Teil c.
- Erwartetes Urteil: trägt teilweise (a und b ja, c nein). Unsicher bei W2 (eine komplexe Gleichung, vielleicht nur Kodimension 2).

## Seed-Liste
Kein Eintrag kann direkt fallen (die Kette steht nicht in der Seed-Liste, Z1 wird nicht ersetzt). Bei „trägt“ fiele eine Restannahme der
Kette (Tiefe ½ ln 3 oder Meridianrate) auf die Feldgleichung zurück. Ohne „trägt“ bleibt die Liste gleich (6 Zahlen, 1 Bit,
8 Setzungen).

## Frame und Versatz
Rahmenfrei in 𝕊 und in der Wandalgebra, Wandeinheiten (ω = 1), x₀ = it als Lesart aus H318. Werkzeug D_θ: invariant sind Spektrum,
Jordan-Struktur und der Reflexionskoeffizient im Sektor U; nichts wird in M übersetzt. Kein Vergleich mit Messwerten, das Fenster geht
in kein Kriterium ein.

## Grenzen
Nur V1; Moden konstant in ℓ und m; vier Profile, zwei Breiten; Θ hängt nur von der Tiefe ab; W1 und W2 sind gesetzte Abbilder von
„Wand“ (einseitig, Rang 1), der Bestand nennt für ein Profil keine eigene Bedingung.
