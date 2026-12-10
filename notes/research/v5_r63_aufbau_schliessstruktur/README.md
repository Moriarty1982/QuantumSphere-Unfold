# v5-r63: Aufbau der schließenden Struktur — das gesetzte C erzeugt ein Maximum, die Kondensat-Bilanzen die ersten stabilen Minima am falschen Ort (Punkt 117, k799 + k800)

Runde mit zwei Rechnungen (k799: Stabilitäts-Audit + Zweig-Bilanzen, mpmath
dps 30, Vorab-Protokoll A1–A8 im Skriptkopf, V0-Selbsttest eigsy gegen 2×2
geschlossen exakt, C_req-Regression 4/4 PASS mit rel. Abständen ≤ 3,4·10⁻⁴,
RAM-Check 11,7/31,1 GB; k800: ε-Scan der Kondensat-Bilanzen, mpmath dps 25 —
für Lagen auf 1e-6 ausreichend, Vorab-Protokoll K1–K7, V0 Reproduktion der
k799-Minimumslagen 4/4 PASS ≤ 2,7·10⁻⁶, Lauf 116 s; beide **nicht blind**), am
10.12.2026 (Commit 3165fce9). Anschluss an k798 („vielleicht doch weiter
aufbauen“, 10.12.2026): zwei Baustellen — das nie geprüfte Stabilitäts-Audit der
H543-Schlusslogik und der strukturelle Aufbau fallender Terme ohne freien
Parameter. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert
(eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k799/k800 mit
`run/`-Ausgaben).

| Teil | Inhalt | Urteil |
|---|---|---|
| k799 Teil 1 (Stabilitäts-Audit) | Mit C = C_req (grid-exakt aus derselben Implementierung) hat E_ges = E_int + C·sech(2η) in allen 4 Fällen (Var. a/b × ε = ½/1) genau die Ziel-Extremstelle — aber als **MAXIMUM** (E″ = −0,036 / −0,300 / −0,124 / −1,049): der Term kompensiert die Steigung, nicht die Krümmung. Grund: E_int steigt konkav gegen seine 0-Asymptote (E_int″ < 0), der sech-Term trägt am Ziel nur +C·4·sech(2η)·(2tanh²2η−1) = +0,913·C. Die Schließungsbedingung als Minimum lautet (sech-Fall, C_req eingesetzt): **\|E_int″(η_t)\| < E_int′(η_t)·2(2tanh²2η_t − 1)/tanh 2η_t ≈ 1,008·E_int′(η_t)** — gemessen werden aber Verhältnisse \|E_int″\|/E_int′ = **2,06 / 2,83 / 3,10 / 4,47**, um Faktor 2–4,5 verletzt. T1c: Var a hat keine weiteren inneren Extremstellen; Var b je eine weitere Struktur weit weg vom Ziel. T1d: das Ziel-Extremum ist nie das globale Minimum | Befund — die H543-Schlussregel „(C)-Treffer ⇒ OP1 schließbar“ ist ohne Stabilitäts-Zusatz UNGÜLTIG; Berichtigung angezeigt, Entscheidung beim Autor |
| k799 Teil 2 (Zweig-Bilanzen) | Die exakte 2×2/3×3-Struktur zerfällt in Zweig-Anteile; der M-Zweig-Anteil E₊ = ½(√λ₊ − ω_M) FÄLLT mit η (der zweite-Ordnungs-Shift ~ ε²/sinh²2η → 0) — k771 zählte stets nur die Gesamtsumme. Vorab-fixierte Bilanzen (kein freier Parameter, ε ∈ {½, 1}): E₊/E₋ allein sind monoton; aber die Kondensat-Bilanzen **B3 = E_int + E₊** (Var a) und **B5 = E_int + E_M-Zweig** (Var b, M-Zweig per Überlapp-Tracking) erzeugen **stabile innere Minima** — die ersten des gesamten Stellen-Programms aus ungetunter Struktur (Doppelzählung des Kondensat-Zweigs = dokumentierter Setzungs-Preis; die k775-Monotonie-Barriere gilt nur für Summen reiner Aufwärtsterme). Lagen: B3 0,8493 (ε=½) / 0,8073 (ε=1); B5 1,1189 (ε=½) / 1,1064 (ε=1 — Korrektur: der ursprüngliche Kandidat 0,3637 lag in der instabilen Region, kleinster Eigenwert −0,0004, Artefakt der k799-Clipping-Konvention, durch das Instabilitäts-Gate von k800 aufgedeckt). Abstände zum Ziel 0,19–0,50 | Befund (Struktur ja, Lage nein) |
| k800 (ε-Scan, 230 Vergleiche) | Die Minima wandern mit ε: B3 (Var a) 0,8493 → 0,8403 → 0,8344 → 0,8073 → **0,7423 (ε = 5/4)** → keine (Instabilität); B5 (Var b) 1,1189 → 1,1158 → 1,1139 → 1,1064 → 1,0955 → 1,0792 → bis √3: 1,0549, dann keine. Der kontinuierliche Sweep (ε ∈ [10⁻³; 10], 100 Punkte, Zweig-Verfolgung + Bisektion) findet **keinen Zweig, der η_target kreuzt**: B3 nähert sich dem Ziel (bis Abstand 0,1247 bei ε = 5/4 — der nächsten ungetunten Struktur des gesamten Programms), stirbt aber im Instabilitätsbereich (ε → ω_M), bevor es ihn erreicht; B5 bleibt oberhalb 1,05. Look-elsewhere: 2 Bilanzen × (15 VORAB + 100 Sweep) = 230 Vergleiche | kein Zieltreffer |

Kern:
- **H543-Qualifikation (Befund, berührt die registrierte Schlussregel):** ein
  (C)-Treffer legt η als Extremstelle fest, aber als **instabiles Maximum** —
  die Stelle schließt so nicht als Gleichgewicht. Die Schließungsbedingung
  braucht zusätzlich die Krümmungs-Ungleichung (im sech-Fall um Faktor 2–4,5
  verletzt) oder einen fallenden Term mit stärkerer Ziel-Krümmung.
  **Berichtigung von H543s Schlussregel angezeigt — Entscheidung beim Autor**
  (H-Nummern nur auf Nutzer-Entscheidung; die Lücke selbst bleibt durch
  k796/k797/k798 nachgewiesen, daran ändert die Qualifikation nichts).
- **Der I4-Kondensat-Kanal ist jetzt vollständig bearbeitet und bleibt negativ:**
  als Modell-Grund für C (Registerbreite, PR #899), als feste/thermische
  Besetzung (k773/k775) und nun als Zweig-Bilanz (k799/k800): Struktur ja — die
  ersten stabilen Minima des Programms —, Lage nein (kein ε bringt sie auf den
  Zielwert; Instabilitätsgrenze vorher).
- **Verbleibende Aufbauwege:** (β) die Wand u² = 0 mit eigener Dynamik
  (Kanal iii — braucht neue Kinematik, wäre neuer Posten); ein neuer
  Wörterbuch-Posten T_U (Nutzer-Entscheidung); fallende Terme mit anderer
  Gestalt (sech² u. a. — neues, noch nicht registriertes Kriterium mit anderer
  C_req).

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r64; nächste freie Nummern ab H544, k801, Punkt 118 (gegen
main und offene Zweige prüfen).
