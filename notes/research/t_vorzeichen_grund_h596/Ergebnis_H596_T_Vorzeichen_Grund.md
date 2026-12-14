# Ergebnis H596 (k869): J_B gibt das Vorzeichen der Wirkung, nicht der Energie — nur umbenannt

Vorab-Notiz `Vorab_H596_T_Vorzeichen_Grund.md`, Commit cc603a03 (vor der Rechnung, nicht blind). Skript `k869_test_h596.py`
(Ausgabe `k869_out.txt`, 22 PASS, 0 FAIL), Gegenprobe `k869b_gegenprobe.wl` (Ausgabe `k869b_out.txt`, W1–W11 gleich),
Belege `k869_belege_teil_b.md`. Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread), 14.12.2026.

## Urteil: nur umbenannt (nach der Vorab-Regel: a und c erfüllt, b und d nicht)

Das negative Energie-Vorzeichen der T-Mode (H77 Lesart B) folgt **nicht** aus dem Frame-Tausch J_B. J_B kehrt die Wirkung um
(L_T = −L_M), lässt aber die Energie jedes Feldzustands fest. Negative Energie entsteht erst, wenn T als **eigener Freiheitsgrad**
mit der gedrehten Wirkung geführt wird (Variante 1 aus H78), und das legt keine Bestandsaussage fest. Das T-Vorzeichen heißt jetzt genauer:
„T ist ein eigener Freiheitsgrad mit der J_B-gedrehten Wirkung“. Gesetzt bleibt es wie vorher.

## Teile

- **a erfüllt (exakt, zwei Werkzeuge).** Unter der Dualitätsdrehung D(θ) bleibt u = ½(E² + B²) für jedes θ fest, s + 2i E·B dreht mit
  e^(−2iθ). Bei J_B = D(π/2): s ↦ −s, E·B ↦ −E·B, u und E × B fest; in Spinorform f = ½(E + iB)·σ gilt f ↦ −i f, f² = (s + 2i E·B)/4,
  f² ↦ −f². Die Lagrange-Dichte ½s wechselt das Vorzeichen (r81), die Energiedichte nicht.
- **b nicht erfüllt.** Rechnung: Das J_B-Bild einer Kastenmode löst wieder die Maxwell-Gleichungen und hat dieselbe positive Energie
  π E₀²/(4k); die Wirkung ist punktweise in t umgekehrt. Ein Freiheitsgrad mit L_T = −L_M hat p = −q̇ und H_T = −H_M. Belege: 0 von 13
  Fundstellen legen „T eigener Freiheitsgrad“ fest; H78 und H79 zeigen die zweite Lesart ohne T-Quanten, H296 nennt die Dualitätsdrehung
  „anderer Zustand“, H69, H559, H560 führen das Vorzeichen als Eingabe bzw. gesetzt.
- **c erfüllt (exakt, zwei Werkzeuge).** Für ein massives Vektorfeld ist D(π/2) keine Symmetrie: an der statischen Proca-Lösung
  (Yukawa) gilt div E = −m²φ ≠ 0, das Bild hätte div B′ = m²φ ≠ 0. Dreht man nur die Feldstärken-Kinetik und lässt die Masse
  (Lesart B), folgt ν² = k² − m² (tachyonisch, K1 aus H77) und eine laufende Mode hat die konstante Energie −A²(k² − m²)/2 < 0.
  Lesart B ist also „J_B wirkt auf die Ableitungs-Invariante“; das Energie-Vorzeichen kommt wieder nur über einen eigenen Freiheitsgrad.
- **d nicht erfüllt.** In der zweiten Lesart (H78/H79: (a − b)·½ȧ² − (a + b)·½ω²a²) gibt es je Impuls einen Oszillator mit
  ν² = ω²(a + b)/(a − b), also kein Paar entgegengesetzter Krein-Signatur und keinen Deckel. Zum Vergleich Variante 1 (Signaturen +, −,
  Kopplung g q_M q_T): Diskriminante (ω_M² − ω_T²)² − 4g², Jordan-Punkt bei g = |ω_M² − ω_T²|/2; Kontrolle (+, +): (ω_M² − ω_T²)² + 4g² > 0,
  nie eine Kollision. Die Stelle (H559/H562) braucht also genau Variante 1.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt):** die Identitäten von Teil a, die Energiegleichheit des J_B-Bilds, H_T = −H_M für L_T = −L_M, Proca-Bruch von
  D(π/2), Dispersion und Energie unter Lesart B, die Krein-Bilanz beider Varianten.
- **Gesetzt bleibt:** T als eigener Freiheitsgrad (Variante 1) mit gedrehter Wirkung, damit das negative Energie-Vorzeichen der T-Mode
  (H74/H77 Lesart B); weiter u² = 0 und die übrigen Restannahmen der Wandkette.
- **Nur umbenannt:** „T-Vorzeichen“ → „T eigener Freiheitsgrad mit J_B-gedrehter Wirkung“.
- **Nachträglich gefunden (Vorwissen übersehen):** H436 (T4) hatte schon gezeigt, dass jede J_B-gerade Energie E_M = E_T gibt und nur eine
  J_B-ungerade Größe (Lagrange-Dichte) eine Lücke, die S1 bricht. Teil a ist damit eine zweite Fassung dieses Befunds, kein neuer Satz.
- **Nichts rückwärts bestimmt.**

## Offenlegung

Lauf 1 hatte im Testfeld der Kastenmode das falsche Vorzeichen von B_y (b1/b2 FAIL, Testfeld löste Maxwell nicht); korrigiert im Skript
mit Kommentar, Lauf 2: 22 PASS, 0 FAIL. Die Aussage war nicht betroffen (die Energie hängt nicht vom Vorzeichen ab).

## Seed-Liste und offene Probleme

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); das T-Vorzeichen ist keine eigene Zeile. Register v5.13.0 unverändert. OP1 offen.

## Möglicher Folgetest

Variante 1 als Feldtheorie: Gibt es im Bestand einen Grund, T als eigenes Feld zu führen (etwa die zwei Kopien des Spin-Lifts oder die
zwei Hälften aus H593), statt als zweite Lesart? Das wäre die eine Frage, an der das T-Vorzeichen jetzt hängt.

## Frame

Feld-Lesart der Frames (H296), M → T = J_B als Dualitätsdrehung; invariant Energiedichte und freie Gleichungen; übersetzt das Vorzeichen
der Wirkungsinvariante s. Keine Wick-Rotation, keine Zeitumkehr. Werkzeuge: Python/sympy (Hauptrechnung), Wolfram-MCP (Gegenprobe);
Qiskit nicht geeignet.
