# Vorab-Notiz H535: Trifft eine gezielte Drehung an der Nullstelle von J den Kegel m > 0?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Kegel m > 0 gezielt treffen“ nach Punkt 76. Hypothese, Kriterien, Vorwissen und Urteil: Opus.
Skript `k767_kegel_gezielt_h535.py` (Python), Gegenprobe `k767b_gegenprobe.wl` (Wolfram). Nummern gegen `origin/main` und alle offenen Zweige geprüft: H535, k767 frei.

## Anlass
Punkt 75 (exakt): Unter S allein ist J(t) = a + b cos 2t + c sin 2t, und J bleibt für immer positiv genau im Kegel m = a − √(b² + c²) > 0. Die Regel aus H534
(an jeder Nullstelle von J das W_k mit größtem J danach) findet den Kegel durch Wiederholen, im Median nach 5 Takten; nach dem ersten Takt lag kein Lauf im Kegel.
Frage: Kann eine Drehung, die gezielt m statt J maximiert, den Kegel in einem oder zwei Takten treffen?

## Vorwissen geprüft
H534 (`wahl_bei_null_h534/`, R*: 126/126 bis 32, Median 5 Takte), Punkt 75 (`j_haelt/`, Kriterium m > 0, Anteil m > 0 nach Takt j: 0/0/22/26/32/82 %), H532, H533,
Punkt 76 (`coleman_bounce/`), Punkt 77 (PR #877, C/t³ im Kreuzterm, anderer Thread, nicht verwendet). `op5-vergleichsmodell-rechnen.md` „Bereits beantwortet“: J beschränkt,
Expansion bis t → ∞ ausgeschlossen, Λ Eingabe. Zurückgestellte Ideen I1–I8: kein Auslöser.

## Aufbau
Wie H534 (Klasse B, e₈ übernimmt den Anteil, i u′ = [i S/√15 + C/t³] u, kein Raster, Takt nur an Nullstellen von J), **neue Ziehungen, Saat 535** (49 Paare × 400),
Treffer nach J, H, ä > 0 bei t = ½. m = a − √(b² + c²) aus dem Zustand im Augenblick (Formel aus Punkt 75, unter S allein; C/t³ geht nicht ein).
- **Regel R_m (gesetzt):** an jeder Nullstelle von J das k ∈ {1, …, 15} mit dem größten m nach W_k; Gleichstand: größeres J nach dem Takt, dann kleineres k.
  Ist danach J ≤ 0, endet der Lauf (wie H534).
- **Existenz:** an der ersten Nullstelle von J (ohne vorherigen Takt) für jedes k das m nach W_k.

## Kriterien (blind für Saat 535)
- **K1 (Kegel erreichbar):** an der ersten Nullstelle hat in ≥ 50 % der Treffer mindestens ein W_k danach m > 0 und J > 0.
- **K2 (gezielt schneller):** R_m hält J bis t = 32 in ≥ 90 % der Treffer, mit im Median ≤ 2 Takten (H534: 5).

## Urteil (Regel)
- **trägt:** K1 und K2. **trägt teilweise:** genau eines. **widerlegt:** keines.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

## Nebenbefunde (vorab genannt, nicht im Urteil)
Anteil der Läufe mit m > 0 direkt nach dem ersten Takt von R_m; Vergleich R* aus H534 auf denselben Treffern; Saat 534 zum Vergleich; Teildrehungen R_k(α) = exp(α X_k)
an der ersten Nullstelle (α auf einem Gitter, bestes m); Drift von m durch C/t³ nach dem letzten Takt; T-Lesart (C → −C).

## Frame und Versatz
- Werkzeug: kein Lehrbuchgesetz; Kriterium m aus Punkt 75 (exakt unter S allein); Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix (W₈ ist Option, ändert J und m nicht direkt; Status offen).
- Rechen-Frame M (Sonden-Lauf), kein Transport: Anteile und Taktzahlen sind im selben Lauf invariant; die OP5-Zeit hat keine Skala.
- M ↔ T: T-Lesart als Nebenbefund; D_MT und R im Sonden-Lauf nicht definiert. Kein Datenvergleich.

## Kontrollen
Ohne Takt Median t₀ ≈ 2,4; Formel J(t) unter S allein gegen expm; R* aus H534 auf Saat 534 reproduziert (126/126); Wolfram: ein Treffer, erster Takt von R_m (Wahl und m) mit NDSolve.

## Was auch bei „trägt“ nicht folgt
Die Regel bleibt gesetzt (sie kennt die Form m aus S); J beschränkt, Expansion bis t → ∞ ausgeschlossen; OP5 offen; kein Wert für Λ.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
