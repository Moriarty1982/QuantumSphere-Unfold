---
test: H658
blind: partial
not_blind: [Treffer aus H657 nachträglich gesehen, Erwartung „keine gemeinsame Skala“ beim Entwurf der Vorab-Notiz überschlagen, Kriterium c (m_Z·√3/2 gegen m_W) von Hand vorab abschätzbar, Messwerte aus PDG und Vorwissen]
---
# Ergebnis H658 (k933): Der Treffer 1 : 4 : 16 ist an keiner Skala exakt, hat keine Skala im Bestand und widerspricht der m_W-Zeile

**Stand:** 25.12.2026. Vorab-Notiz `Vorab_H658_Kopplungen_d_Quadrat.md` (Commit 453d6eda, vor der Rechnung, unverändert; der Commit
lag bis zum Merge von PR 1076 nur lokal vor und wurde danach gepusht). Rechnung `k933_kopplungen_d_quadrat.py` → `k933_out.txt`
(Python, RK4, eine und zwei Schleifen). Bestandssuche `k933a_bestandssuche.py` → `k933a_out.txt`. Gegenprobe `k933b_gegenprobe.wl`
→ `k933b_out.txt` (Wolfram, NDSolve und FindRoot). Wahl des Autors vom 25.12.2026 (Karte nach H657). Hypothese, Kriterien,
Rechnung und Urteil: Claude Fable 5.2. Kein Mensch hat geprüft.

## Urteil

Urteil: **widerlegt** nach Wortlaut der Vorab-Regel (a und b nicht erfüllt). Zusätzlich ist c verletzt: als Struktur gelesen
widerspricht 1 : 4 der m_W-Zeile des Bestands (P7, cot θ_W = γ_L). Die Erwartung der Vorab-Notiz traf zu.

## Kontrollen

- α̂⁻¹ = α_Y⁻¹ + α₂⁻¹ bei M_Z: Rest 0. Ein-Schleifen-Lauf bei 1 TeV: r₁ = 4,110, r₂ = 2,758 gegen 4,110 und 2,764 aus den
  H657-Zahlen (0,2 %, andere Eingaben). Halbe Schrittweite ändert μ₁ um 1,4·10⁻¹⁵ relativ.
- Python (RK4) und Wolfram (NDSolve) stimmen in allen 13 verglichenen Zahlen überein (`vergleich.json`).
- Frame und Versatz: reine Zahlenvergleiche von Messwerten im M-Frame; die Übersetzung ändert das Urteil nicht. Beide Schemata
  (MS-bar, on-shell) sind berichtet.
- Eingaben: PDG-Review 2026 (ŝ²_Z, s²_W, α_s, M_Z, M_W; heute nachgeschlagen), α̂⁻¹ = 127,930 aus Vorwissen (PDG 2024). Mit
  α_s = 0,1177 statt 0,118 ist der Rest von d² bei M_Z 0,0723 statt 0,0714 (H657).

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
| --- | --- | --- | --- |
| A, bei M_Z | α₂/α_em = 4,3249 ± 0,0011 (290σ über 4); α_s/α₂ = 3,482 ± 0,027 (19,5σ unter 4); α_s/α_em = 15,06 ± 0,12 (8,2σ unter 16) | berichtet | keines der Verhältnisse ist 4 bzw. 16; die 7 % entstehen, weil sich zwei Abweichungen von +8 % und −13 % im Mittel aufheben |
| B, Skalen | α₂/α_em = 4 bei μ₁ = 3,84 TeV (eine Schleife 3,68 TeV); α_s/α₂ = 4 bei μ₂ = 31 GeV (unter M_Z, außerhalb der Gültigkeit); α_s/α_em = 16 bei 60 GeV (ebenso). Abstand ln(μ₁/μ₂) = 4,81, Band 0,22. Bester gemeinsamer Punkt oberhalb von M_Z: M_Z selbst, Rest 0,139 | μ₁, μ₂ ≥ M_Z und Abstand ≤ Band | a nicht erfüllt |
| C, gegen P7 | m_Z·√3/2 = 78,971 GeV gegen M_W = 80,3625 ± 0,0077 (181σ); cot θ_W = √3 = 1,7321 gegen γ_L = 1,8647; sin²θ_W: ¼ gegen 0,22342 (on-shell, 295σ), 0,23122 (MS-bar, 313σ), 0,22336 (aus γ_L) | innerhalb 2σ | c nicht erfüllt |
| D, Bestandssuche | 44 Zeilen in 34 Dateien; Klasse (i) 0; Klasse (ii) 9 (H302 mit M_Z als vorab gesetztem Maßstab und „kein Maßstab des Modells“, H199, H133, H1, op3_native_kappa); Klasse (iii) 35 (μ als Verstimmung, Masse oder Index, λ als Maßstab einer Kopplung im OP5-Lauf) | mindestens eine Fundstelle (i) | b nicht erfüllt |
| E, andere dritte Kopplung | Rest von d² bei M_Z mit α_Y statt α_em 0,170, mit GUT-normiertem α₁ 0,510 | berichtet | Treffer hängt an der Wahl α_em |

## Warum es scheitert

1. **1 : 4 : 16 gilt nirgends genau.** Die zwei Verhältnisse kreuzen die 4 an Skalen, die einen Faktor 120 auseinanderliegen, die
   eine davon unterhalb von M_Z. Der Treffer bei M_Z ist das Mittel aus einem zu großen und einem zu kleinen Verhältnis.
2. **Der Bestand kennt keine Skala für Kopplungen.** m_Z ist Einheit der Masse (Seed-Liste), kein hergeleiteter Maßstab; H302
   hatte dasselbe für die Higgs-Relation gefunden.
3. **Der Bestand sagt zum Weinberg-Winkel schon etwas anderes.** P7 gibt sin²θ_W = 1/(1 + γ_L²) = 0,22336 und trifft den
   On-shell-Wert 0,22342 ± 0,00009 auf 0,7σ. 1 : 4 verlangt 0,25. Beides zugleich geht nicht.
4. **Der Treffer hängt an der Wahl α_em.** Mit der Hyperladungs-Kopplung, die im Standardmodell die eigentliche dritte Eichkopplung
   ist, ist der Rest mehr als doppelt bis siebenmal so groß.

## Seed-Liste

Zahl der Einträge **gleich**. P7 bleibt, wie es ist.

## Lesart

- Der Zahlentreffer aus H657 ist ein Zufall an einer nicht ausgezeichneten Skala und wird nicht weiter verfolgt.
- Nachträglich, nur als Beobachtung: Dass P7 den On-shell-Wert von sin²θ_W trifft, ist die bekannte m_W-Zeile (gesetzt, rückwärts
  bestimmt), kein neuer Befund.
- Kein Register ändert sich. OP1–OP5, C5, C6/T2 bleiben offen.
