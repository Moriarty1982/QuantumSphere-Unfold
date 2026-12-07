# Vorab-Notiz H523 (k755): Gibt der Bestand μ = ¾ her?

Stand 07.12.2026, vor der Rechnung. Auftrag des Autors (Karte „μ = ¾ als Test H523“). Frames nach Konvention F.

## Anlass
H519 (Teil B) und der Zufallscheck k754: In Schwarzschild–de Sitter ist das Temperaturverhältnis der zwei Horizonte T_b/T_c = γ_L bei
μ = M/M_Nariai = 0,75009; bei μ = ¾ exakt liegt es 1,48·10⁻⁴ daneben. Der Zufallscheck entschied nicht. Offen blieb, ob der Bestand
(a) eine Masse am de-Sitter-Augenblick, (b) einen Grund für ¾ und (c) einen Grund für „Temperaturverhältnis = γ_L“ nennt.

## Hypothese
**H523:** Mit einer im Bestand schon vorhandenen Masse wird „Verhältnis der zwei Horizonte = γ_L“ zu einer **Selbstkonsistenz-Gleichung
für β**, deren Lösung im m_W-Fenster liegt. Dann wäre β_sym ohne Zählregel bestimmt.

## Seed-Liste
Könnte senken: Z1 (Zahl hinter γ_L/β_sym) bzw. S2 (Zählregel), nur beim Urteil „trägt“. Erwartung: gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Vorwissen geprüft
- `restentropie_tachyon_h519/` (KB1–KB4), `zufallscheck_mu_h519/` (k754): Zahlen oben; „Nariai“/„Schwarzschild–de Sitter“ kommen im
  Repo sonst nicht vor (git grep über notes, analysis, wiki).
- H96 (`predictions/Vorab_Notiz_H96_Omega_M_beta2.md`): Ω_M = β_sym² heute, Ω_Λ = 1 − β²; einzige Stelle, an der der Bestand einen
  Materieanteil nennt. Ausweg (a): gilt nur heute (Forschungsstand, Zeile zu v4.8.0-r17).
- H296/H297: Portgewichte der Frames E² : B² = 1 : β² (Anteil β²/(1 + β²) = 23,2 %); γ_L = u_M/u_R (Verhältnis von Energiedichten).
- H516/Punkt 48 (v5-r34): de-Sitter-Augenblick des OP5-Originals bei t = ½ (H = 2/3, Ḣ = 0), dort keine Masse definiert.
- H519: Register-Temperaturen R: 0, M: +1,1978, T: −1,1978; ein Temperaturverhältnis M : R ist dort nicht endlich.
- H491: Maßstab m_W: 4,318 MeV zwischen ½ ln 3 und Register = 0,55σ, also 1σ ≙ Δβ = 1,81·10⁻⁴.

## Festlegungen
Einheiten G = 1, Λ = 3 (f = 1 − 2M/r − r²), μ = 3√3·M. Mit b = β², γ_L(b) = (1 + b)/(1 − b).

**Katalog der Massen (fest, jede aus einer Größe des Bestands):**
- M1 (de-Sitter-Augenblick, Λ = 3H²): Materie des Anteils b in der Hubble-Kugel, M = b/(2H) ⇒ μ = (3√3/2)·b.
- M2 (heute, H96, Λ = 3H₀²(1 − b)): M = b/(2H₀) ⇒ μ = (3√3/2)·b·√(1 − b).
- M3 (wie M2, aber Materie innerhalb des kosmologischen Horizonts r_c der Lösung selbst): M = b·r_c(M)³/(2(1 − b)), selbstkonsistent.
- M4 (Portgewicht des magnetischen Anteils, H296): μ = (3√3/2)·b/(1 + b).

**Lesarten des Verhältnisses (fest):** L_T: T_b/T_c = γ_L. L_u: (T_b/T_c)⁴ = γ_L (γ_L = u_M/u_R aus H296, Strahlungsdichte ∝ T⁴).
L_A: A_c/A_b = γ_L.

## Kriterien
- **K1 (Selbstkonsistenz, 12 Gleichungen):** Für jedes Paar (Masse, Lesart) wird b gelöst. Treffer: |β* − 0,5494056| ≤ 3,6·10⁻⁴ (2σ in m_W).
  Zufallserwartung bei 12 Versuchen und Fensterbreite 7,2·10⁻⁴ auf β ∈ (0, 1): rund 0,01.
- **K2 (Grund für ¾, exakt):** μ = ¾ ist ausgezeichnet, wenn dort exakt (symbolisch) eine dieser Größen ein Extremum hat oder rational ist:
  r_b/r_c, A_b/A_c, Entropie-Anteil (S_b + S_c)/S_dS, Temperatur des Lochs in Bousso–Hawking-Normierung (bekanntes Maximum), T_b/T_c.
- **K3 (Zuordnung):** Gibt es im Bestand eine Abbildung, die die zwei Horizonte auf zwei Frames legt, so dass das Verhältnis der Lesart
  der Lorentz-Faktor zwischen ihnen ist? Geprüft an den Register-Temperaturen (H519) und an γ_L = u_M/u_R (H296).

## Urteil
- **trägt:** K1-Treffer mit einer Masse und Lesart, und K3 nennt die Zuordnung.
- **trägt teilweise:** K1-Treffer ohne K3, oder K2 ohne K1.
- **widerlegt:** kein K1-Treffer und kein K2.

## Offenlegung (nicht blind)
- M1 mit L_T ist im Kopf überschlagen: am Registerwert gibt M1 μ = 0,784 statt 0,750, Fixpunkt bei β ≈ 0,54, voraussichtlich außerhalb.
  M2 am Registerwert: μ ≈ 0,655. Die übrigen zehn Paare sind ungerechnet.
- Der Katalog ist nach dem Sehen von μ ≈ ¾ aufgestellt; ein Treffer wäre deshalb „nicht blind gegenüber dem Ziel“, die Fixpunkt-Form
  (β nicht eingesetzt, sondern gelöst) ist der Schutz dagegen.

## Werkzeuge
Python (mpmath) für K1, Wolfram für die Gegenprobe von K1 und symbolisch für K2.
