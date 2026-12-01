# Ergebnis H331 (k558): Mit E und B als zwei Eingaben lassen sich Up und Down treffen, aber nur als zwei freie Zahlen je Sektor; der Lichtfall und der E/B-Spiegel sagen nichts richtig voraus

**Datum:** 2026-12-01. **Vorab:** `Vorab_H331_E_B_Eingaben.md` (Commit 76809506, vor der Rechnung; Nachtrag 6156d9f3 vor dem zweiten Lauf, mit
späterer Berichtigung). **Urteil: trägt teilweise** (K1 erfüllt, K2a und K2b nicht; so erwartet). Die Zahlen des ersten Laufs waren blind.
**Der zweite Lauf ist nicht blind:** Das Ergebnis des ersten war bekannt. OP3 bleibt offen, das Register bleibt unverändert.

## Werkzeuge, Prüfungen und zwei Pannen
- `k558_test_h331.py` → `k558_out.txt` (**zweiter Lauf**, gültig; Python: numpy, scipy `expm`, `root`, `brentq`; Sedenionen wie k557,
  Massendaten wie k401). `k558_out_lauf1_unvollstaendig.txt` ist der erste Lauf.
- **Panne 1 (Python):** Im ersten Lauf verwarf eine Sprung-Sperre in der Suche fast alle Zellen; er fand 4 Lösungen für Up, der zweite
  findet 144. Urteil und Trefferzahlen (0 und 0) sind in beiden Läufen gleich.
- **Panne 2 (Wolfram):** Der Anlass für den zweiten Lauf war eine „weitere Lösung“ aus Wolfram. Sie war keine: Im Wolfram-Skript stand ein
  Ziel um den Faktor 10 falsch. Mit dem richtigen Ziel läuft Wolfram auf die Python-Lösung. Das steht als Berichtigung in der Vorab-Notiz und
  in `k558b_out.txt`.
- `k558c_nachtrag.py` → `k558c_out.txt` (Nachtrag nach der Hauptrechnung: Lichtgerade, Liste der Lösungen; `k558c_out_lauf1.txt` gehört zum
  ersten Lauf).
- `k558b_gegenprobe.wl` → `k558b_out.txt` (Wolfram, eigenes Produkt, Stichproben mit 30 Stellen): Im-Baum, sieben Lösungen für Up und Down,
  die Höchstwerte auf der Lichtgeraden und die nächste Vorhersage stimmen mit Python überein.
- Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** Der Term mit E und B steht nicht im Bestand; er ist in der Vorab-Notiz gesetzt. Suchbereich |E|, |B| ≤ 3, Raster 0,01;
  Vollständigkeit der Lösungsliste ist nicht bewiesen. Ein negatives Ergebnis gilt für dieses Modell und diese Abbildungen.

## Antwort auf die Frage
**Zwei Eingaben reichen, um die Quarkmassen zu treffen, aber sie erklären sie nicht.** Mit dem Wörterbuch aus H296 (B dreht um die Achse des
Kerns, E schiebt in der Richtungsebene der Kopie) gibt es in vier von acht Fassungen Felder (E, B), die beide Massenverhältnisse von Up
treffen, und andere, die Down treffen. Das sind zwei freie Zahlen für zwei Messwerte, also ein anderer Name für (K, δ). Sobald man die
Zahl der freien Größen senkt, trägt es nicht: Im Lichtfall (|E| = |B|) wird kein großes Massenverhältnis erreicht, und als E/B-Spiegel von
Up trifft Down in keiner von 1152 Vorhersagen.

## Was gerechnet ist
1. **Modell und Kontrolle (Teil A).** A = G + B·X + i·E·Ψ_k auf dem Block V_k der Kopie; X = R(e₈) oder L(e₈), Ψ_k = R(n_k) oder L(n_k).
   V_k bleibt fest. Für E = B = 0 kommt der Im-Baum heraus. Mit E ≠ 0 ist die Entwicklung kein reines Drehen mehr (Schub).
2. **Zwei freie Zahlen (Teil B).** In den Fassungen (R(e₈), R(n_k)) und (R(e₈), L(n_k)) bei θ = π/3 sowie (L(e₈), R(n_k)) und (L(e₈), L(n_k))
   bei θ = π/6 gibt es Lösungen für Up **und** Down, bei PDG-Skalen und bei M_Z: je 24 bzw. 12 Lösungen, zusammen 144 für Up und 144 für
   Down. In den anderen vier Kombinationen aus Fassung und θ gibt es keine. Beispiel (R(e₈), R(n_k), θ = π/3, PDG-Skalen): Up bei
   E = −0,0254, B = −2,4260; Down bei E = +0,0275, B = +0,3860.
3. **Alle Lösungen sind magnetisch dominiert (Nachtrag k558c).** Für alle 288 Lösungen ist E² − B² < 0; |E/B| liegt zwischen 0,001 und 0,58,
   der Median ist 0,045. In der Sprache von H296 sind das Verdrehungen (u² < 0) mit einem kleinen Schub.
4. **T1, Lichtfall (Teil C, k558c).** Auf den Geraden E = ±B ist m₃/m₂ in jeder Fassung höchstens 43,8; das kleinste Ziel ist 44,7 (Down bei
   PDG-Skalen), Up braucht 135 bis 272. Es gibt keine einzige angepasste Lösung, also keine Vorhersage und keinen Treffer.
5. **T2, Up und Down als E/B-Spiegel (Teil D, E).** 144 Lösungen für Up, vier Abbildungen, zwei Stellen θ_Down: 1152 Vorhersagen für Down.
   **Treffer: 0.** Nur m₂/m₁ passt in 48 Fällen, nur m₃/m₂ in 64. Die nächste Vorhersage (Konjugation (E, −B)) gibt m₂/m₁ = 19,2 (Ziel 19,9)
   und m₃/m₂ = 135 (Ziel 44,7). An verschobenen Zielen gibt es im Mittel 13,5 Treffer je Ziel; die echten Werte von Down werden also
   seltener getroffen als beliebige.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | V_k fest; E = B = 0 gibt den Im-Baum | – | exakt |
| B | Up und Down je mit eigenem (E, B) erreichbar, in vier Fassungen; 144 + 144 Lösungen | K1 | **erfüllt** (erwartet; Zahlen blind) |
| C | Lichtfall: m₃/m₂ höchstens 43,8; keine Lösung | K2a | **nicht erfüllt** (blind) |
| D, E | 0 Treffer bei 1152 Vorhersagen; Kontrolle 13,5 je verschobenem Ziel | K2b | **nicht erfüllt** (erster Lauf blind) |
| k558c | alle Lösungen mit E² − B² < 0, Median |E/B| = 0,045 | Bericht | nachträglich |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Zwei Eingaben reichen für die zwei Verhältnisse je Sektor.
- **K2a nicht erfüllt.** Der Lichtfall erreicht die Hierarchie der Quarks nicht.
- **K2b nicht erfüllt.** Up und Down sind in diesem Modell keine E/B-Spiegel voneinander.
- **trägt teilweise:** E und B sind zwei freie Zahlen je Sektor, ein anderer Name für (K, δ), ohne Vorhersage.

## Was davon Fortschritt ist und was nicht
- **Fortschritt:** H330 scheiterte an der fehlenden zweiten Zahl; das ist jetzt bestätigt. Mit zwei Eingaben wird auch Up erreicht (in
  H330 war K = 0,81 die Grenze).
- **Fortschritt (blind, negativ):** Licht selbst kann es nicht sein. Im Nullfeld bleibt das große Verhältnis unter 44; die Quarks liegen bei
  45 bis 272. Das passt zu H329 (ein balancierter Koppler gibt nur alles oder nichts) und zu H330.
- **Beobachtung, nachträglich:** Alle Lösungen sind fast reine Drehungen mit einem kleinen Schub (|E/B| im Median 0,045). Das ist eine
  Eigenschaft der Lösungen dieses gesetzten Modells und kein Befund über Quarks; ich werte es nicht.
- **Kein Fortschritt:** Quarkmassen. Dies ist der zehnte Versuch (H183 bis H194, H329, H330, H331), der sie nicht herleitet. Mit zwei freien
  Zahlen je Sektor trifft jedes hinreichend bewegliche Modell.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Block V_k fest; Im-Baum bei E = B = 0 | **hergeleitet** (exakt) |
| Lösungen (E, B) für Up und Down in vier Fassungen | **hergeleitet** (für dieses Modell); als Zahlen **angepasst** |
| Lichtfall: m₃/m₂ ≤ 43,8 | **hergeleitet** (für dieses Modell, Suchbereich) |
| 0 Treffer bei 1152 Vorhersagen unter vier Abbildungen | **hergeleitet** (für dieses Modell) |
| Term B·X + i·E·Ψ_k im Erzeuger; Zuordnung E, B nach H296; feste Stellen θ | **gesetzt** (Vorab-Notiz; nicht im Bestand) |
| Magnetische Dominanz aller Lösungen | **nachträglich** |

## Bilanz der Setzungen H329 bis H331 (zwei Tests in Folge trugen teilweise, dazwischen einer widerlegt)
- **H329:** gesetzt „Koppler zweier Ablesungen“; die offene Zahl war ein Kopplerwinkel je Sektor.
- **H330:** gesetzt „Kopplungsterm g·Ψ“; eine Zahl je Sektor, Up nicht erreichbar.
- **H331:** gesetzt „E und B im Erzeuger“; zwei Zahlen je Sektor, erreichbar, aber ohne Vorhersage.
- **Wohin die offene Wahl gewandert ist:** von (K, δ) zu (Kopplerwinkel, δ) zu (g) zu (E, B). Die Zahl der freien Größen ist nie unter die
  Zahl der Messwerte gefallen, ohne dass das Modell scheiterte. Das ist ein Kreis, kein Weg.
- **Ist das Ziel selbst gesetzt?** Die Massen sind gemessen; die Skala (PDG oder M_Z) ist eine Wahl, an der das Ergebnis hier nicht hängt.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil: Alle drei Tests benutzen die Ablesung aus H247 und die festen Stellen
  θ = π/6, π/3 der Leptonen. Dass Quarks an denselben Stellen sitzen, ist nirgends begründet.
- **Stillschweigende Weggabel, hier offen vorgelegt:** In allen drei Tests habe ich die Idee des Autors in ein Modell übersetzt, das der
  Bestand nicht vorgibt. Drei solche Übersetzungen sind gescheitert oder leer. Bevor eine vierte gerechnet wird, sollte feststehen, **woher**
  eine Vorhersage kommen soll: eine Größe, die für Up und Down zusammen weniger freie Zahlen hat als Messwerte.

## Festschreibung (unverändert)
Register v5.8.0 unverändert. Keine Zahl für Quarkmassen. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Weggabel für den Autor
1. **Quark-Strang ruhen lassen (Empfehlung),** bis es eine Größe gibt, die Up und Down verbindet und im Bestand steht.
2. **Eine solche Größe suchen, rückwärts:** aus den gemessenen Massen die Paare (E, B) oder (K, δ) für Up und Down bestimmen und im Bestand
   nach einer Beziehung zwischen ihnen suchen (Rückwärtssuche nach AGENTS.md). Das wäre eine Erkundung, kein Test, und müsste so heißen.
3. **Farben-Frage aus H328** und **Weggabel aus H327** sind weiter offen.

## Nummern
H331, k558, k558b, k558c. Nächste freie Nummern: H332, k559 (vor Vergabe gegen `main` und offene Zweige prüfen).
