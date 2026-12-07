# Vorab-Notiz H530: Wählt der OP5-Sonden-Lauf den Weg zu e₈ nur, wenn alle anderen Wege zu sind (Tunnelweg)?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc im Projekt-Chat (19:08 UTC, „könnte es sein, dass die Natur diese Punkte nur wählt, wenn alle
anderen Verbindungen zu sind?“; 19:09 „nach der Veröffentlichung“; v5.12.0 ist veröffentlicht). Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k762_tunnel_e8_h530.py` (Python), Gegenprobe `k762b_gegenprobe.wl` (Wolfram, wird nach dem Hauptlauf mit dessen Ziehung geschrieben).
Nummern gegen `origin/main` (a7a756c) und alle offenen Zweige geprüft: H530 und k762 frei (Übergabe nennt „ab H530, k762“; keine offenen PRs).

## Hypothese (Marc, Lesart Tunneln)
Die Drehung e₀ → e₈ ist die Drehung durch die Zeit in der Kernphase (imaginäre Zeit). Ihr Wort aus Nullteilern ist lang (Länge 16, Punkt 67; jede andere
Vierteldrehung W_k, k ≠ 8, hat Länge 6, H527/Punkt 60). Wie ein Instanton in der Quantenmechanik nimmt das System den langen Weg nur, wenn alle gewöhnlichen
Wege versperrt sind: teuer, selten, und nur, wenn nichts Billigeres offen ist.

## Vorwissen geprüft
- Punkt 41 (`k_op5_kern_takt.py`): Takt L(e₈) kehrt J um, Δ frei. H512–H515 (`kern_dritte_mode_h512/`, `kern_anteil_sonde_h513/`, `kern_e8_h514/`,
  `kern_kopplung_h515/`): Klasse B mit e₈ als übernehmender Kern-Sonde, 122 Treffer, Median t₀ 2,40; e₈ koppelt im τ-Muster, e₀ gleichförmig.
- Punkt 45 (`k_e8_zerlegung_out.txt`): ohne Kopplung einer Kern-Sonde an die untere Hälfte kein Treffer; Unterschied e₀/e₈ sitzt in der Kante e₀–e₈.
- H526 (`zeitdrehung_op5_h526/`): stetige Drehung ω X_k verkürzt. Punkte 57/58: Stufen von t₀.
- H527, Punkte 60–63, 67 (`w8_baustein/`, `wortsuche_w8/`, `tools/wortsuche/`): W_k Länge 6 (k ≠ 8), W₈ = c W₉ c⁻¹ mit Länge 16, kürzeste Länge 9–16.
- H529 (`takt_wk_op5_h529/`): W_k (k = 9–15) als Takt bei Δ = π/2 verlängert (Median 4,07–6,76), kein Lauf bis 8; ein Takt ändert J um (|u_k|² − |u₀|²)/4.
  Punkte 65/66 (`takt_regel/`): ℤ₃-Symmetrie von S um e_k, Klassen nach S[e_k, ·].
- Tunnelbegriff im Bestand: Punkte 11/12 (Tunnelpunkte T1–T4 aus r27.1/r59 als Lesart „Kopplungsereignis an der Schale“, nicht gerechnet); H480 (Tunnel-Bild
  in `thm:core` als Lesart). Ein Test „Weg nur bei gesperrten Wegen“ wurde noch nicht gerechnet.
- `notes/anleitungen/op5-vergleichsmodell-rechnen.md`, „Bereits beantwortet“: J beschränkt, Expansion bis t → ∞ ausgeschlossen, Λ Eingabe (r56). Gesamtbild: OP5, T-Thesen.
- Zurückgestellte Ideen I1–I8 gesichtet: kein Auslöser trifft.
- Vorüberlegung (exakt, vor der Rechnung): e₀ und e₈ haben τ = 0. Ein Takt W₈ ändert J daher am Takt selbst nicht; er wirkt nur über die verschiedenen Kopplungen
  von e₀ und e₈ im weiteren Lauf. Sperrt man im stetigen Lauf alle Kanten, ist J konstant (kein Abfluss); „J länger positiv“ ist im stetigen Bild beim
  vollständigen Sperren trivial. Darum wird der Weg für das Urteil als Takt (Wahl unter Drehungen) gefasst, die stetige Sperrung nur als Nebenbefund.

## Aufbau
Lauf wie H514/H529: Klasse B, e₈ übernimmt den Anteil, Saat 514, dieselben 122 Treffer (J, H, ä > 0 bei t = ½ unter vollem S), stetig i u′ = [i S/√15 + C/t³] u,
Fenster t = ½ … 8, t₀ = erstes t mit J ≤ 0 (stetig und direkt nach jedem Takt geprüft). Takte bei t_n = ½ + nΔ, **Δ = π/2** (wie H529, gesetzt).

**Wege.** An jedem Takt stehen zur Wahl: „kein Takt“ (immer offen), die gewöhnlichen Wege W_k = exp(π/2·X_k) für k ∈ {1, …, 7, 9, …, 15} (14 Wege, Wortlänge 6)
und der e₈-Weg W₈ = exp(π/2·X₈) (Wortlänge 16).

**Wahlregel der Natur (gesetzt):** An jedem Takt wird die offene Option gewählt, die J bis zum nächsten Takt (bzw. bis 8) positiv hält und dort J am größten
macht (kurzsichtig). Hält keine Option J positiv, die mit dem spätesten Nullpunkt. Gleichstand (|ΔJ| < 10⁻¹²): „kein Takt“ vor W_k vor W₈ (der teure Weg zuletzt).
In der Regel steckt **keine** Kostenbewertung nach Wortlänge; ob der lange Weg nur bei gesperrten Wegen gewählt wird, muss sich aus dem Lauf ergeben.
Nebenregel (Robustheit, nicht im Urteil): größtes Minimum von J über das Intervall statt J am Intervallende.

**Sperren.** n = 0, 7, 11, 13, 14 der 14 gewöhnlichen Wege gesperrt; für 0 < n < 14 zehn zufällige Reihenfolgen (Saat 530), je Treffer dieselben Reihenfolgen.
Für jede Stufe zwei Läufe je (Treffer, Reihenfolge): mit W₈ wählbar und ohne W₈.

**Messgrößen.** h₈(n) = Anteil der Läufe, in denen W₈ mindestens einmal gewählt wird. Gewinn g = t₀(mit W₈) − t₀(ohne W₈) je Lauf.

## Kriterien (blind)
- **K1 (springt an, wenn alles zu):** bei n = 14: h₈ ≥ 25 % **und** in den Läufen, die W₈ wählen, Median des Gewinns g ≥ 0,5.
- **K2 (nur dann):** bei n = 0 (alle Wege offen): h₈ ≤ 5 %.
- **K3 (wächst mit dem Sperren):** h₈(n) über n = 0, 7, 11, 13, 14 nicht fallend (Toleranz 0,02) **und** h₈(14) ≥ h₈(0) + 0,20.

## Urteil (Regel)
- **trägt:** K1 und K2.
- **trägt teilweise:** K1 und K3, K2 nicht (der Weg wird mit dem Sperren wichtiger, läuft aber auch offen mit).
- **widerlegt:** sonst (insbesondere: W₈ auch bei allem gesperrt selten oder ohne Gewinn = „nie“, oder gleich häufig ohne Anstieg = „immer mit“).
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

## WKB-Teil (Nebentest W, vorab festgelegt, nicht im Urteil)
Lehrbuch: Γ ∼ A·exp(−S_E). Bei allen gewöhnlichen Wegen gesperrt steht statt W₈ die Teildrehung R₈(α) = exp(α X₈) zur Wahl, α = jπ/16, j = 1 … 8 (j = 8: W₈).
h(α) = Anteil der Läufe, die R₈(α) mindestens einmal wählen. **WKB-Form vorhanden**, wenn h(α) mit α fällt und ln h linear in α **oder** in α² ist
(Bestimmtheitsmaß ≥ 0,9, Steigung < 0, mindestens 5 Punkte mit h > 0). Sonst: kein exponentielles Gesetz in dieser Form. Zur Wortlänge (nur zwei Werte, 6 und 16)
wird nur das Verhältnis der Wahlhäufigkeiten bei allen Wegen offen berichtet; ein Gesetz lässt sich aus zwei Punkten nicht prüfen.
Coleman-Bounce (Λ in OP5) wird hier nicht gerechnet, nur als möglicher nächster Schritt genannt.

## Frame und Versatz
- Werkzeuge: `kern_pfad_e8` (Status offen) und `wkb_gamow` (Standard) der Frame-Werkzeug-Matrix (`notes/anleitungen/frame-werkzeug-matrix.md`, PR #864).
- Rechen-Frame: M (der Sonden-Lauf ist im Bestand die M-Lesart, C = diag(τ)/4 mit τ = +1 oben). Transport keiner für das Urteil: alle Messgrößen sind
  Anteile oder Zeitdifferenzen innerhalb desselben Laufs; die OP5-Zeit hat keine Skala (Punkt 41).
- Invariant: Wahl der Wege, Anteile h₈, h(α); S_E (Skalar). Übersetzt würden nur Raten: R → M mit 1/cosh η = 0,8356 (gesetzt über Z1), γ_L nur als Lesart unter Z1.
  Kontrolle: die Schwelle 0,5 für den Gewinn auch mit 0,5·cosh η und 0,5·γ_L auswerten; Urteil gleich oder nicht wird berichtet.
- Kern und Dualität M ↔ T getrennt: der ganze Teil A wird zusätzlich in der T-Lesart gerechnet (Besetzungsumkehr C → −C, H522 K3, Weg über J_B; Rollen oben/unten
  getauscht: A unten, B oben, Kern-Anteil auf e₈, Treffer mit −C ausgewählt, Saat 514). Der Weg über D_MT hat im Sonden-Lauf keine Wirkung im Bestand (offen,
  nicht gerechnet). R: keine Abbildung in den Sonden-Lauf im Bestand (offen, nicht gerechnet).
- Kein Datenvergleich (OP5 ohne Messzahl); vor jedem späteren Vergleich Übertragung nach M (Regel 25.11.2026, Maske H45).

## Nebenbefunde (vorab genannt, nicht im Urteil)
- **Stetige Sperrung** (Wortlaut des Koordinators): Kanten von S stufenweise null gesetzt (S0 nichts; S1 die 49 Kanten oben–unten; S2 alle 91 Kanten zwischen Sonden;
  S3 zusätzlich die 14 Kanten e₀–Sonde), je mit offenem und gesperrtem e₈ (alle 15 Kanten von e₈). Gemessen: Median t₀ beider Läufe, Gewinn, Durchsatz
  Φ₈ = ∫ |d‖u_{e₈}‖²/dt| dt über ½ … 8. S3 mit gesperrtem e₈ ist trivial (J konstant).
- Δ = π/4 für Teil A; Nebenregel „größtes Minimum“.

## Kontrollen
- Ohne Takt: 122 Treffer, Median t₀ 2,40 (H514). Fester Takt W₉ ohne Wahl: Median ≈ 4,15 (H529).
- W_k orthogonal, W_k e₀ = e_k für alle k = 1 … 15; Propagator-Rechnung gegen direkte Integration (t₀ bis 10⁻⁶).
- Wolfram: ein Treffer mit Wahlregel bei n = 14 (Folge der Wahlen und t₀) mit NDSolve nachgerechnet.

## Was auch bei „trägt“ nicht folgt
Die Wahlregel und Δ sind gesetzt; Skala, Anfangsdaten und Zuordnung bleiben gesetzt; Expansion bis t → ∞ bleibt ausgeschlossen; OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann durch diesen Test fallen (er prüft eine Dynamik-Lesart, keine Zahl, kein Bit). Erwartet: Zahl gleich.
