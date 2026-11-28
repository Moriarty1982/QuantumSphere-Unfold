# Ergebnis H251 (k468): Chiralität der Feldgleichung und Orientierung der Fourier-Dualität

**Datum:** 2026-11-29. **Vorab:** `Vorab_H251_Chiralitaet_Orientierung.md` (Commit 189b11b). **Rechnung:** `k468_test_h251.py` → `k468_out.txt`;
**Gegenprobe:** `k468b_gegenprobe.wl` → `k468b_out.txt` (Wolfram, exakt; alle Reste 0).

**Urteil: trägt teilweise** (wie vorab erwartet). Das Vorzeichen der θ₁₂-Richtung folgt aus der Chiralität der Feldgleichung: Sie benutzt
Linksmultiplikationen. Voraussetzung ist die gesetzte Bedingung „Kernphase des Fourier-Duals = Kernphase des Feldes“. Die Lage zwischen −27,7° und −30°
folgt nicht.

## Befunde
**Teil A (A1 und A3 nicht blind, A2 blind; exakt bestätigt).** Für F(θ) = S(θ)(1 + u₀(p)) mit δ = θ/2 gilt:
- **Unter L(e₈):** Kern = exp(−3δL(e₈))·1, Richtungsteil = exp(+δL(e₈))·u₀(p). Verhältnis Kern : Richtung = −3 : +1.
- **Unter R(e₈):** Kern = exp(−3δR(e₈))·1, Richtungsteil = exp(−δR(e₈))·u₀(p). Verhältnis +3 : +1.
  - Grund: R(e₈) dreht die Richtungen andersherum als L(e₈), R(e₈)u_θ = u_{θ+π/2}. Auf dem Kern wirken beide gleich.
- **Fourier-Dual (Lepton-Sektor, Feld e^{+iδ}):** P₀₁P₁₂P₂₀ = e^{−3iδ} für F, e^{+3iδ} für F′ = F·Parität.
- **Kriterium A erfüllt:** Gleiche Kernphase wählt unter L(e₈) das Dual F. Damit ist die Steigung −1, also a = −δ + c, das Vorzeichen der Daten.
  - Unter R(e₈) würde F′ gewählt: Steigung +1, mit Nabe-Anker a = +27,7°, θ₁₂ +4,7σ.
  - Die Daten verlangen also dieselbe Chiralität, die die Feldgleichung hat.

**Teil B (blind): robust.**
- Getestet: 200 zufällige Einheits-Imaginäroktonionen p, je drei Startwerte (1 + u₀, e₈ + u₀, (λ + μe₈) + u₀).
- Unter L(e₈) ist das Verhältnis in allen 600 Fällen genau −3, unter R(e₈) in allen 600 Fällen +3 (Rest ≤ 5·10⁻¹⁶).
- Die sieben Richtungsebenen einzeln geben dasselbe Ergebnis. **Kriterium B erfüllt.**

**Teil C (blind): chiraler Term.**
- Exakt für i = 1…7: E_i = L_iL_{8+i} erfüllt E_i² = −1, E_i·u_θ(eᵢ) = u_{θ+π/2}(eᵢ), E_i·1 = −e₈, E_i·e₈ = +1.
- Auf Kern und Richtungen wirkt E_i also wie −L(e₈). Das Verhältnis Kern : Richtung unter E_i ist −3, E_i wählt dasselbe Dual F.
- Der Vorab-Wortlaut („gleichsinnig auf den Richtungen“) war ungenau. Entscheidend ist das Verhältnis, und das stimmt überein. Ein Gesamtvorzeichen der
  Einheit kehrt Feldphase und Kernphase zugleich um.
- **Kriterium C: verträglich**, für alle i einheitlich.

**Teil D (nicht blind): Anker und Majorana.**
- Die Kernphasen-Bedingung legt nur die Steigung fest. Die Konstante c hängt von den Eigenvektorphasen ab (H250); die eichinvariante Kernphase enthält
  sie nicht. **Kriterium D nicht erfüllt.**
- Kandidaten bleiben (Zahlen aus H250 und k466c, Regel κ = tan x / cos a gesetzt):

  | a | Herkunft | θ₁₂ | θ₁₃ | δ_CP |
  |---|---|---|---|---|
  | −27,73° | Nabe mit δ_ν | +0,36σ | −1,22σ | 100,3° |
  | −30° | Baum | +0,14σ | −1,09σ | 101,2° |
  | −12,73° | Nabe mit δ_e | +1,60σ | – | – |

  Die Lage −12,73° liegt außerhalb des 1σ-Fensters.
- Majorana: Die Kernphase ist für alle Kopien gleich, also eine globale Phase. Sie ordnet der negativen Wurzel keine relative Phase zu. m_ββ bleibt
  3,44 oder 3,94 meV.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):**
  - Kernphase −3δ und Richtungsphase +δ unter L(e₈); +3 : +1 unter R(e₈).
  - E_i = −L(e₈) auf Kern und Richtungen.
  - Robust über alle Richtungen und Startwerte.
- **Gesetzt:**
  - Dirac-Prinzip mit Linksmultiplikation (k452) und i ↦ e₈ (H242).
  - Die Bedingung „Kernphase des Duals = Kernphase des Feldes“ (neu, Lesart).
  - Kopie k ↔ Ladungsindex k, Nabe-Anker, Stärke-Regel (iii).
- **Nicht blind:** die Schlusskette von A1 und A3 (von Hand vor der Rechnung). Blind waren A2, B und C.
- **Bilanz:** Das Vorzeichen-Bit aus H249/H250 wandert in die Chiralität der Feldgleichung (L statt R). Die ist nicht für diesen Zweck gewählt, sondern
  seit k452 gesetzt. Das ist ein echter Fortschritt in der Zuordnung, aber noch keine Herleitung aus einem Prinzip, das L gegenüber R auszeichnet.

## Was bleibt
- Warum L und nicht R? Im Spin-Lift G = −½L(e₈) − R(e₈) kommen beide vor; die Feldgleichung benutzt L. Eine Feldgleichung mit R gäbe das falsche
  θ₁₂-Vorzeichen. Damit ist die Händigkeit von D jetzt an eine Messgröße gekoppelt.
- Anker (−27,7° oder −30°) offen; die heutigen Daten trennen beide nicht.
- Majorana-Lesart offen (3,44 oder 3,94 meV).
- OP4 offen, φ bleibt Messzahl.

Vergeben: H251, k468. Nächste frei: H252, k469 (vor Vergabe gegen `main` prüfen).
