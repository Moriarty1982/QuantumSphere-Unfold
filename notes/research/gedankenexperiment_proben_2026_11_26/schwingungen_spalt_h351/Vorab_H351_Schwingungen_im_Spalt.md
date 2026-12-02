# Vorab-Notiz H351 (k578): Wie viele Schwingungen von M passen in einen Planck-Spalt?

Stand 02.12.2026, vor der Rechnung. **Überwiegend nicht blind** (Größenordnung im Kopf). Anlass: H350 (k577): Die Casimir-Brücke an der Naht (I8) ist
nur zulässig, wenn ω·ε ≥ 13,99 (Cassini) bzw. 81,58 (r50) für m₀ = √(2 − γ_L) ω, oder ≥ 2,15 bzw. 12,54 für m_gap = 2,394 ω. Autor 02.12.2026,
09:29 MEZ: „dann rechne das mal“. Nummern: H351, k578 (gegen `main` und offene Thread-Zweige geprüft).

## Vorwissen geprüft
- **H350:** Schwellen oben; ω·ε im Bestand nicht festgelegt; Spalt = Planck-Länge der Frames (H304: ℓ_M; ℓ_T = √γ_L ℓ_M (L1) oder ℓ_M/√γ_L (L2)).
- **H301:** einzige Bestandslesart, die ω einen absoluten Wert gibt: m_gap = m_H ⇒ ω = 52,31 GeV (gesetzte Identifikation, c_s = β_sym).
- **H348, H283, r56:** keine eigene Länge aus dem Modell.

## Hypothese H351
Mit ω aus der Bestandslesart (m_gap = m_H) und ε = ℓ_P ist ω·ε ≈ 52 GeV / 1,22·10¹⁹ GeV ≈ 4·10⁻¹⁸, also keine Unterdrückung (g² ≈ 1). Ein Planck-Spalt
passt nicht zu einer elektroschwachen Frequenz von M; der nötige Spalt ist ≈ 14 ħc/ω ≈ 5·10⁻¹⁷ m (Cassini, m₀), also elektroschwach, nicht Planck.

## Entscheidungskriterien (vor der Rechnung)
- **K-1:** ω·ε für ω aus m_gap ∈ {m_H (Bestandslesart H301); zum Vergleich m_W, m_Z, v} und ε ∈ {ℓ_M, ℓ_T(L1), ℓ_T(L2)}. Liegen alle zwölf Werte unter 10⁻¹⁰,
  ist „Planck-Spalt mit Masse aus M“ physikalisch ohne Unterdrückung ⇒ H351 trägt (in der Sache: die Kombination aus H350 scheidet auch physikalisch aus).
- **K-2:** nötige Spaltlänge ε_min = x ħc/ω für die vier Schwellen x aus H350 und ω = 52,31 GeV, in Metern; Verhältnis zu ℓ_P angegeben. Nur beschreibend.
- **K-3:** Welches ω wäre mit ε = ℓ_P nötig (ω ≥ x M_Pl)? Angabe in GeV; liegt es unter M_Pl, wäre der Spalt mit einer Frequenz von M unterhalb der
  Planck-Skala verträglich. Erwartet: nein (x ≥ 2,1 ⇒ ω über M_Pl).
- **Gesamturteil:** trägt, wenn K-1 wie erwartet (Planck-Spalt ausgeschlossen, nötiger Spalt elektroschwach); widerlegt, wenn ein Wert ≥ 2,15 erreicht.

## Werkzeuge
Python (k578), Wolfram (k578b) für die Zahlen. Konstanten: ħc = 1,973269804·10⁻¹⁶ GeV·m, M_Pl = 1,220890·10¹⁹ GeV, ℓ_P = 1,616255·10⁻³⁵ m; m_H 125,20,
m_W 80,3692, m_Z 91,1876, v 246,21965 GeV.
