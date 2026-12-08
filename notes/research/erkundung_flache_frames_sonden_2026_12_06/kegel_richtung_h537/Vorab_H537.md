# Vorab-Notiz H537: Sagen Startphase und Bahn die Richtung des zweiten Takts voraus?

**08.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Kegel-Regel mit beiden Quellen“ nach Punkt 88. Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k769_kegel_richtung_h537.py` (Python), Gegenprobe `k769b_gegenprobe.wl` (Wolfram). Nummern gegen `origin/main` und alle offenen Zweige geprüft: H537, k769, Punkt 89 frei (Tunnel-Thread informiert).

## Anlass
Punkte 85–88 (Erkundungen, Saaten 534–536): Am zweiten Takt entscheidet über die Richtung (W_B oder W_B⁻¹) nur der Kreuzterm X = 4 Re⟨P, C̄Q⟩ (exakt). X hat zwei Quellen:
die Startphase in der Kern-Spalte (Startauswahl H > 0 ⇔ cos φ < 0, Kopplung e₀–e₈, C̄ = −7/60) und die Spalte e_A (Bahn der Startpaare und Takt-Zeiten).
Daraus abgelesen (nachträglich): Treffer mit H > 0 in den Bahnen S[A, B] = ±1 kommen mit W_B⁻¹ am zweiten Takt in den Kegel m > 0 (154/155, 171/173), CD-Paare nicht (0/49);
mit gespiegelter Phase nimmt die Regel aus H534 einen anderen Weg und liegt nach zwei Takten in 76 % im Kegel, W⁻¹ nur 8–19 %.
**Grad der Blindheit:** Die Regel ist aus den Saaten 534–539 abgelesen; blind ist nur die neue Saat 541. Kein unabhängiger Beleg für den Mechanismus, nur für die Übertragbarkeit.

## Vorwissen geprüft
Punkte 85 (`hin_rueck/`), 86 (`kreuzterm_x/`), 87 (`gegenprobe_phase/`), 88 (`rest_x/`), 83 (`familie_sab/`, drei Bahnen), 81 (`wahl_muster/`), 75 (`j_haelt/`, Kegel exakt);
H534 (`wahl_bei_null_h534/`, Regel R*), H535/H536 (Tunnel-Thread, R_m′ trifft den Kegel im Median 1–2 Takte, mit Vorausschau auf m). `op5-vergleichsmodell-rechnen.md`
„Bereits beantwortet“: J beschränkt, Expansion bis t → ∞ ausgeschlossen, Λ Eingabe. Zurückgestellte Ideen I1–I8: kein Auslöser.

## Aufbau
OP5-Sonden-Lauf wie H534 (Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, Takt nur an Nullstellen von J). **Neue Ziehungen, Saat 541** (49 Paare × 400, Code `hitsC`).
- **Menge T:** Treffer der Startauswahl (J, H, ä > 0 bei T₀).
- **Menge G:** dieselben Starts mit gespiegelter Kern-Phase u₈ → −conj(u₈) (cos φ → −cos φ), ohne Auswahl.
- **Regel R_dir (gesetzt, ohne Vorausschau auf m):** an jeder Nullstelle von J das k der Regel aus H534 (größtes J danach). **Nur am zweiten Takt:** gilt
  (i) Start mit Re(u_B* u₈) < 0 (⇔ H > 0-Seite, aus dem Startzustand ablesbar), (ii) Startpaar keine CD-Paar-Bahn (A ⊕ B ≠ 8), (iii) k am zweiten Takt = k am ersten,
  dann wird W_k⁻¹ statt W_k ausgeführt. Sonst W_k. Ab dem dritten Takt wieder die Regel aus H534.
- **Vergleich:** Regel aus H534 allein (R*) auf denselben Mengen.

## Kriterien (blind für Saat 541)
- **K1 (Kegel):** R_dir: Anteil m > 0 direkt nach dem zweiten Takt in T ∪ G ≥ 75 %.
- **K2 (hält):** R_dir: J > 0 bis t = 32 in ≥ 95 % von T ∪ G.
- **K3 (Richtung):** In T ∩ {S[A, B] = ±1}: m nach W⁻¹ > m nach W am zweiten Takt (gleiches k) in ≥ 90 %. In G: m nach dem Takt der Regel > m nach dessen Umkehrung in ≥ 70 %.

## Urteil (Regel)
- **trägt:** K1, K2 und K3. **trägt teilweise:** ein oder zwei Kriterien. **widerlegt:** keines.
Tritt ein Fall auf, den die Regel nicht vorsieht (z. B. kein zweiter Takt), zählt der Lauf in K1 als „nicht im Kegel“ und wird offen genannt.

## Nebenbefunde (vorab genannt, nicht im Urteil)
Je Bahn getrennt; Takte bis zum Kegel (Median); Anteil der Fälle (iii) nicht erfüllt; φ → φ + π statt Spiegelung; zweite frische Saat 542; Vorzeichen von X je Menge.

## Frame und Versatz
- Werkzeug: kein Lehrbuchgesetz; Kriterium m aus Punkt 75 (exakt unter S allein), Kreuzterm X aus Punkt 85 (exakt); Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (Status offen).
- Rechen-Frame M (Sonden-Lauf), kein Transport: Anteile im selben Lauf invariant, OP5-Zeit ohne Skala. Kein Datenvergleich.

## Kontrollen
R* auf Saat 534 reproduziert (Median 5 Takte, m > 0 nach Takt 2 0 %); Treffer T ohne Takt Median t₀ ≈ 2,4; Wolfram: ein Treffer der Saat 541, erste zwei Takte mit NDSolve,
m nach W und nach W⁻¹.

## Was auch bei „trägt“ nicht folgt
R_dir bleibt gesetzt (Bedingungen aus Saaten 534–539 abgelesen); das Vorzeichen von X ist über die Takt-Zeiten nur numerisch erklärt; „die Natur wählt so“ bleibt Lesart;
J beschränkt; OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
