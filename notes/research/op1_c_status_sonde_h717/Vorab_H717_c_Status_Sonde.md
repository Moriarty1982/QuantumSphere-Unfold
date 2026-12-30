# Vorab H717 (k992, v5-r231): c-Status-Sonde — Zerfall der c-Wahl (H716) nach H167–H170: r42-Lesart widerlegt, Paritätsklassen hergeleitet, Reste benannt

**Zeitpunkt:** vor der Rechnung, 30.12.2026 (Commit dieses Vorabs). **Autor:** „weiter“ (direkter Anschluss an H716: die neue offene Kante „c-Wahl" — warum der geladene Sektor bei c = 1 den Zweig π/12 nimmt — wird auf ihren Bestandszustand geprüft; H167–H170 haben den c-Thread bearbeitet, aber nie mit der Massenkanal-Provenienz (H716) verknüpft).
**Blindheit:** teilweise blind — H166–H170, k278/k282 und die wiki-Offene-Probleme-Zeilen wurden in der Vorbefund-Suche scharf gelesen; blind sind die vollständige Fundstellen-Bilanz, die numerischen Identitätsprüfungen und die konsolidierte Rest-Liste.

## Vorwissen geprüft

- **H167** (k362, `delta_h167/`): Mit c = 1 (gesetzt, Projektor-Lesart aus r42; nach k278 offen) gibt der Spin-1-Term allein den Oktanten δ = π/12 (det W = 0, masseloses Elektron); bis Ordnung 4 sind die zwei Zweige entartet, erst Ordnung 6 (die Skala) wählt; δ − π/12 = −½ arctan(α/α′), Exponent von m_e/m_τ in α/α′ = 2,0013; ρ* = ±tan(π/6 − 2δ*) = ±0,0793204104; 42 Kandidaten gegen 6 Zielverhältnisse: 0 Treffer (nächstes 1/(4π), relativ 3,2e-3). Offen (wiki): warum c = 1, und was das kleine Verhältnis festlegt.
- **H168** (k363, `delta_h168/`): c = 0: Minima gefaltet 0, π/6, π/3; c = 1: π/12, π/4; π/6 − π/12 = π/12 ist die Sektor-Verschiebung; beide Sektoren um denselben Versatz x = 0,0396; „warum c = 0 und 1" offener Punkt; alles steht unter H99.
- **H169** (k364, `delta_h169/`): **Der Chiralitätsprojektor ½(1 + iL_e₇) erzwingt c = 1 nicht** — er ist der komplexe Punkt c = i, dort verschwindet der Spin-1-Term; die Lesart „Projektor gibt a = 1" aus k278/H167 ist **zurückgenommen**. c = 0 und c = ±1 sind genau die Fälle fester σ-Parität des Spin-1-Terms (gerade bzw. ungerade); c = 1 ⟺ invariant unter Cσ (Tausch Spin 1 ↔ Spin 2); die H99-Verschiebung π/12 ist der Paritätstausch. H169e: Beimischung 0,0793204 (= tan 2x); **Vorzeichen nicht festgelegt** (Spiegelzweige). Offen (wiki): warum der Term des geladenen Sektors Cσ-symmetrisch ist, und die gemeinsame Beimischung tan 2x.
- **H170** (k365, `delta_h170/`): c ↦ −ic ersetzt e₇ durch i·e₇ (k² = +1): Signatur (1,1), Ladungsmischung als Schub (c′ = tanh ε), Chiralitätsprojektor = Lichtkegel; am Projektorpunkt ist die quadratische Form holomorph, Realteil = neutraler, Imaginärteil = geladener Term, **−i führt vom einen zum anderen**; Beinahe-Treffer β_sym 7e-4 als Gleichung ausgeschlossen. Offen (wiki): warum der geladene Sektor den Imaginärteil liest, und der Versatz x.
- **H166** (k361): δ ist der σ-ungerade Dipol. **k278**: a ∈ {0, ±√3} lässt den kubischen Term verschwinden; r42-Frage offen. **k282**: σ und C sind die Strukturabbildungen des Verdopplungsschritts.
- **H716** (v5-r230): π/12-Zweig doppelt gestützt (H168a symbolisch + H547 J_B-Invarianz); c-Wahl als neue offene Kante benannt; x = π/12 − δ_e gemessen (+0,445σ an H158d).
- Nummern: H717/k992 frei (main max H716/k991, keine offenen PRs).

## Aufbau (k992, Audit + leichte Numerik — kein Modelllauf)

- **K0 (Register + Numerik):** Register-Reproduktion (27/15/21; Klassen 14/3/3/1; 44 set-Items; 7 β-LB). Numerik (mpmath 50 im Skript): χ = arctan 1 = π/4; **tan(2φ)** mit φ = 0,0395773407 gegen ρ* = 0,0793204104 (H167d2/H169e) — Schranke ≤ 1e-7 (7-Dezimalen-Übereinstimmung mit H169e „0,0793204"); Identität −cos 2(δ − χ) = [(c² − 1) cos 2δ − 2c sin 2δ]/(1 + c²) — Stichproben ≤ 1e-30; **Paritäts-Reinheit** (H169d): für c = ±1 verschwindet der cos-Koeffizient (Term = ∓ sin 2δ, σ-ungerade), für c = 0 der sin-Koeffizient (Term = −cos 2δ, σ-gerade) — jeweils ≤ 1e-30; δ_e = π/12 − ½ arctan(ρ*) Rückwärts-Konsistenz.
- **H717a (Fundstellen, ≥ 11):** (1) H166 δ = σ-ungerader Dipol; (2) H167a Oktant aus c = 1; (3) H167b Ordnung 6 wählt; (4) H167c/d2 x = ½ arctan ρ, ρ* = ±tan(π/6 − 2δ*); (5) H168a c-Zweige π/6/π/12; (6) H168 offener Punkt „warum c = 0 und 1"; (7) H169a Projektor widerlegt/zurückgenommen; (8) H169d Paritätsklassen; (9) H169e tan 2x, Vorzeichen nicht festgelegt; (10) H170 −i-Schritt Real-/Imaginärteil; (11) k278 r42-Frage offen; (12) wiki-Offene-Probleme-Zeilen H167–H170 (Dokumentations-Lage der offenen Reste). Je Fundstelle: Datei + Muster + Zitat.
- **H717b (c-Kette, ≥ 10 Knoten klassifiziert):** r42-Projektor-Lesart (widerlegt, H169a); c-Werte {0, ±1} als Paritätsklassen (hergeleitet, H169d); −i-Schritt neutral→geladen (hergeleitet, H170); π/12-Sektorverschiebung = Paritätstausch (hergeleitet, H169); Realisierungswahl: geladen = Cσ-symmetrisch/Imaginärteil (**offen**, H169/H170); Oktant π/12 aus c = 1 + Spin-1-Term (hergeleitet, H167a); Zweigwahl π/12/π/4 durch Ordnung 6/Skala (hergeleitet, H167b); ρ-Verhältnis (offen — keine native Zahl, H167d1, 42 Kandidaten 0 Treffer); x = ½ arctan ρ (hergeleitet, H167c); ρ* = tan 2x (Identität, H167d2/H169e); H99-Überbau (set — Brannen-Form Neutrinos; „alles steht unter H99", H168).
- **H717c (Antwort):** (i) Die r42-Lesart ist **widerlegt und zurückgenommen** (H169a) — die k278-offene Frage ist durch Widerlegung erledigt. (ii) Die c-Wahl ist **keine bloße Setzung mehr**: c = 0/±1 sind die hergeleiteten Paritätsklassen des Spin-1-Terms, die Sektor-Verschiebung π/12 ist der Paritätstausch, −i der Schritt zwischen den Termen. (iii) Die verbleibenden Reste sind drei benannte: die Realisierungswahl (warum der geladene Sektor Cσ-symmetrisch ist bzw. den Imaginärteil liest), die ρ-Festlegung (keine native Zahl), der Versatz x (gemessen, H716-Kette). (iv) Die ganze Sektor-Analyse steht unter H99 (Brannen-Form für Neutrinos) — die tragende Setzung des Überbaus. (v) Dokumentations-Lage: die wiki-Offene-Probleme-Zeilen H167–H170 führen diese Reste bereits — kein Dokumentations-Gap; die Verknüpfung mit der Massenkanal-Provenienz (H716: x-Kette) ist neu.
- **H717d (negative Kontrolle):** (i) H167d1: 42 Kandidaten, 0 Treffer (ρ* nicht einfach); (ii) H169e: Vorzeichen nicht festgelegt (beide Sektoren, Spiegelzweige); (iii) H170: Beinahe-Treffer β_sym 7e-4 als Gleichung ausgeschlossen; (iv) Numerik (K0).

## Frame und Versatz

Audit mit leichter Numerik (Winkel, Identitäten) — keine Modell-Zahlenabbildung. δ, χ, x sind dimensionslose Winkel; die σ/C-Abbildungen sind Bestands-Strukturabbildungen (k282), keine Frame-Übersetzung im Werkzeug-Sinn; Ruhemassen invariant. Das Audit ändert kein Urteil der auditierten Runden.

## Hypothesen und Kriterien

- **K0:** Register exakt; |tan(2φ) − ρ*| ≤ 1e-7; Identität und Paritäts-Reinheit ≤ 1e-30; Rückwärts-Konsistenz δ_e ≤ 1e-9.
- **H717a:** ≥ 11 Fundstellen aufgelöst, je Zitat; 0 fehlende.
- **H717b:** ≥ 10 Knoten klassifiziert (widerlegt/hergeleitet/offen/Identität/set), 0 Lücken.
- **H717c:** Antwort (i)–(v) mit Zitaten; insbesondere: ist die r42-Lesart widerlegt (H169a-Zitat) und sind die Reste benannt (H169/H170/wiki-Zitate)?
- **H717d:** Kontrollen PASS (Zitate + Numerik).
- **Urteil:** **trägt**, wenn K0, H717a–d erfüllt. **Trägt nicht**, wenn eine Fundstelle fehlt, ein Kettenglied unklassifiziert bleibt oder die Numerik bricht (Unterschied benennen).
- **Erwartung vorab (nicht bindend):** trägt; die c-Wahl zerfällt in widerlegt (r42) + hergeleitet (Paritätsklassen, −i-Schritt) + offen (Realisierungswahl, ρ); H99 als tragende Setzung benannt.

## Folge, vorab festgelegt

- Trägt: Die H716-Kante „c-Wahl" ist aufgeklärt in ihrem Bestandszustand: keine nackte Setzung, sondern eine Realisierungsfrage zwischen zwei hergeleiteten Paritätsfällen, mit drei benannten Resten (Realisierungswahl, ρ-Festlegung, Versatz x) und der tragenden H99-Setzung. Die Angriffsfläche von Issue #10/#131 liegt damit auf: d3/P8 (Bindung), Realisierungswahl (Cσ/Imaginärteil), ρ-Festlegung — jeweils mit Quellen. OP1/OP3 bleiben offen — kein OP wird als geschlossen dargestellt.
- Trägt nicht: Lücken offen benennen; die c-Wahl bleibt bei H716-Stand (offene Kante ohne Zerfall).

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre). Audit-Familie, keine Modell-Änderung. Gegenprobe k992b (mpmath 50, umgekehrte Traversale, Substring-Zitate), `vergleich992.json`.
