# H381 · Legt die OP5-Sonden-Koframe die Nullmode ε = 2g des W-Vermittlers fest? Ergebnis

03.12.2026. Vorab: `Vorab_H381.md` (Commit 3329c49, vor der Rechnung). Hauptrechnung k609 (Python, `k609_test_h381.py` → `k609_out.txt`,
Stichprobe `k609c_*`), Gegenprobe k609b (Wolfram, `k609b_gegenprobe.wl` → `k609b_out.txt`, tatsächliche Ausgabe). Rechnung und Gegenprobe
von einem kleinen Modell (Sonnet), Hypothese, Kriterium und Urteil vom starken Modell (Regel des Autors vom 02.12.).

**Urteil: widerlegt.** Die selbstkonsistente Drei-Moden-Koframe (#628) legt die Diagonalenergie der dritten Sonde nicht fest. ε = 2g
erscheint nur als Grenzwert t → ∞, in dem die Rückwirkung der Koframe verschwindet; das ist die alte Bedingung ohne OP5, keine Auswahl.
Seed-Liste: **gleich** (kein Eintrag berührt). Die Lücke „Diagonalenergie“ von W bleibt offen, ebenso die gemeinsame Ablesung. OP1, OP5 offen.

## Kontrollen (alle Nullreste exakt 0, Python und Wolfram)
- Beispiel aus #628: (J, J̇, J̈) = (1/12, 1/3, 1), H = 2/3, ä/a = 4/9 bei t = ½.
- Eigenwerte von H_g: {2g, −g, −g} bei ε = 0, {3g, 0, −g} bei ε = 2g; det(3g − H_g) = 8g²(2g − ε).
- Basis (Summe s, Differenz d, dritte p): C = diag(¼, −¼, 0); d entkoppelt exakt auch unter F C ([P_d, H_g + F C] = 0), P_d erhalten.
  Damit J = tr(u†Cu) = ¼(P_s(t) − P_d): J hängt nur an der Rabi-Schwingung zwischen s und p.
- Vollintegration (3×2, Sondenbasis) gegen Propagator des geraden Blocks: |ΔJ| ≤ 2·10⁻¹⁰, u†u auf 10⁻⁹, P_d auf 2·10⁻¹¹.

## A · Zulässigkeit J > 0 auf dem ganzen Zweig (blind)
- Für **jedes** ε gibt es zulässige Anfangsdaten (z. B. Komplement n = e_d: J = ¼ konstant). Für **kein** ε gilt J > 0 für alle zulässigen
  Daten (0 von 1809 Rasterpunkten; analytisch, weil die Kopplung √2g ≠ 0 Besetzung aus p in s pumpt).
- Anteil zulässiger Daten (200 je Punkt, ε/g ∈ [−4, 6], Schritt 0,05, ρ_vac ∈ {−1, 0, 1}, t₀ ∈ {½, 1, 2}): zwischen 0,495 und 0,78, glatt in ε,
  Minimum bei ε ≈ 0,7–1,1 g. Bei ε = 2g: 0,505–0,59, gleich den Nachbarn 1,95 und 2,05; Rang der zweiten Differenz bei ε = 2 zwischen 2 und 114
  von 199. Worst-case-Maß m(ε) glatt, Maximum bei ε ≈ g, nichts bei 2g.
- **ε = 2g ist weder Rand noch Extremum der zulässigen Menge.**

## B · Momentane Nullmode (nicht blind)
- Gerader Block von M + F C: {{g + F/4, √2g},{√2g, ε}}, Nullmode ⇔ ε(g + F/4) = 2g². Bei ε = 2g bleibt der Rest F/2.
- ρ_vac ≥ 0: F > 0 für alle t, also Nullmode für ε = 2g nur im Grenzwert t → ∞. Die Menge der ε mit endlichem Nullmoden-Zeitpunkt ist
  (0, 2g) (ρ_vac = 0: t* = [4(2g/ε − 1)]^{−1/3}); 2g ist ihr Rand nur, weil F → 0 die Koframe-Rückwirkung abschaltet.
- ρ_vac = −1: t* = 1 exakt für ε = 2g, aber für jedes ε in einem Intervall gibt es ein eigenes t*; t* = 1 ist durch ρ_vac und κ gesetzt,
  nicht durch die Lösung.
- An den von der Koframe ausgezeichneten Zeitpunkten (torsionsfrei V_t = 0, Wendepunkt ä = 0, Maximum von J; je 95–190 Ereignisse pro Lösung)
  ist der Rest F/2 nie null; er fällt monoton mit t (kleinster Betrag 6·10⁻⁸ bei ρ_vac = 0, nur bei t ≈ 199 am Ende des Intervalls).
  Bei ρ_vac = −1 liegt kein Ereignis bei t = 1 (nächster Abstand 0,12).

## C · Adiabatische Mitführung (blind)
- Start des geraden Anteils in der momentanen Nullmode: Anteil außerhalb der Nullmode über [t₀, 200] bleibt für kein ε unter 10⁻⁶, außer bei
  später Startzeit (t₀ = 20: alle 44 ε-Werte, rein adiabatisch, weil Ḟ klein) bzw. ρ_vac = −1, t₀ = 2 für 5 Werte, alle bei ε ≳ 3,5g.
- Bei ε = 2g: 8,0·10⁻² (ρ = 0, t₀ = ½), 7,8·10⁻⁴ (t₀ = 1), 6,2·10⁻⁶ (t₀ = 2); bei ρ = −1, t₀ = 1 exakt in der Nullmode gestartet 2,4·10⁻⁴.
  Kleinste Lecks liegen stets bei großem ε (größere Lücke), ein Zeitskaleneffekt ohne Bezug zu 2g.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** d-Entkopplung, J = ¼(P_s − P_d), Nullmodenbedingung ε(g + F/4) = 2g², t*(ε).
- **Gesetzt (unverändert aus #627/#628):** gleiche Paarkopplungen g, Selektor C = σ_x/4 ⊕ 0, κ, ρ_vac, Anfangsdaten; Zuordnung der drei
  Koframe-Moden zu den drei Sonden des W-Vermittlers.
- **Nachträglich:** Die Koframe-Rückwirkung F C verschiebt nur die Summensonde gegen die dritte Mode; bei ρ_vac ≥ 0 schiebt sie die Nullmode
  immer zu ε < 2g. Will man ε = 2g als „Endzustand“ lesen, ist das gleichbedeutend mit „Koframe-Rückwirkung abgeklungen“, also ohne OP5.

## Grenzen
Raster und Zufallsdaten (200 je Punkt), Intervall bis t = 200; Wolfram-NDSolve erhält u†u nur auf 10⁻⁷ (Python 10⁻⁹), J-Werte stimmen auf alle
6 Stellen; beim flachen Doppelminimum (ρ = 0) gleicher Wert 0,093282 an verschiedenen Zeitpunkten (179,7 gegen 60,3). Keine Quantenschaltung,
daher kein Qiskit. Nicht geprüft: Koframe mit nicht gleich gekoppelten Sonden oder mit den triadischen Austauschslots des Companion-Blocks.

## Weggabel (für den Autor)
(a) Strang „W aus OP5-Sonden“ anhalten; H381 mit H379/H380 und den Erkundungen #626–#628 als Runde v5-r09 festhalten (Empfehlung).
(b) Triadische Austauschslots des Companion-OP5-Blocks (T₁₂, T₂₁, orthogonale Komponente) direkt auf die gleich gekoppelte Reduktion
abbilden: Legt deren Struktur das Verhältnis direkter zu vermittelter Kopplung (v²/(z − ε) = 2g) fest?
(c) Die zweite Lücke von W angehen: gemeinsame Mehrkern-Ablesung aus einer Feld-Bilinearform.
