# Vorab-Notiz H320: Ist der Tiefen-Erzeuger der Feldgleichung D_θ unter dem Frame-Tausch J ungerade, und folgt sein Gewicht aus dem Bestand?

**Stand:** 2026-12-01, vor der Rechnung festgelegt. **Teil A nicht blind** (auf Papier überschlagen), **Teil B blind** (die Wirkung von J auf
die Einheiten von D_θ in 𝕊 ist nicht vorab gerechnet), **Teil C: Kandidatenliste vorab fest, Zahlen blind**. Anlass: Weggabel aus H319,
Auftrag des Autors vom 01.12.2026, 12:50 MEZ („probiere alles“). Nummern: H320, k544, k544b.

## Vorwissen geprüft
- **H319 (k543):** Auf der Höhenlinie ist der Schub V_k unter J: t ↦ 1/t gerade, Drehung V_i und Dehnung V_j sind ungerade. Jeder J-ungerade
  Fluss a·V_i + c·V_j hat zwei feste Punkte mit Produkt 1; M und T für c/a = −1/v, v = 2β/(1+β²) = 0,8440405.
- **H318 (k542):** D_θ f = ∂₀f + L(u)∂_n f + L(e₈)∂₈f. Tiefen-Erzeuger M = −L(e₈)⁻¹(a + b·L(u)), M² = −(a² + b²); mit x₀ = it ist
  M² = ω² − k². Die Einheiten L(e₈) und L(e₈)L(u) antikommutieren.
- **H317 A3 (k541):** J_B wirkt auf den Fluss t′ = A + B t² als (A, B) ↦ (−B, −A), also Drehung ↦ −Drehung, Schub fest.
- **r63.7 (H156, k339):** J: z ↦ i·z̄ auf dem Kern ℂ = span{1, e₈}; Isometrie, weder Automorphismus noch Antiautomorphismus; J(zw) = J(z)·w̄.
- **v4.9.0-r51, v4.10.0-r16.1:** T und J_B sind antilinear; die Tachyon-Abbildung ist die Multiplikation mit i.
- **H276/H277, H285:** Null-Fluss V_i + V_k (Drehung plus Schub), Frame-Leiter V_j.
- **H288:** G = −L(e₈)(½ + J) mit Gewichten ½ : 1, Betrag √3/2, Rapidität ½ ln 3.
- **H290, H295:** Sprache ℂ ⊕ ℂ⁷; L(e₈) = 2G = −R(e₈) auf den Richtungen.
- Eine Rechnung zur Wirkung von J auf den Tiefen-Erzeuger von D_θ gibt es im Bestand nicht.

## Aufbau
Skript `k544_test_h320.py` (Python, numpy; Sedenionen-Produkt wie k542), Ausgabe `k544_out.txt`; Gegenprobe `k544b_gegenprobe.wl` (Wolfram
Language, eigenes Cayley-Dickson-Produkt, exakt), Ausgabe `k544b_out.txt`. Qiskit und HDL-Vergleich nicht einschlägig.

**Teil A (nicht blind): Familie der J-ungeraden Flüsse.** a·V_i + c·V_j: Art (zwei reelle feste Punkte, doppelter fester Punkt, keine
reellen), Lage, Rate. Lesart mit der Mode aus H318: Spiegel-Anteil ↔ Rate in der Zeit ω, Drehanteil ↔ Rate im Raum k, v_m = k/ω.
Berichtet: fester Punkt als Funktion von v_m, die Grenzfälle v_m → 0 und v_m → 1, das Fenster von m_W in v_m, Abhängigkeit von der Tiefe.

**Teil B (blind): J auf D_θ.** Vier Fortsetzungen von J auf 𝕊, vorab fest:
- J1: x ↦ e₈·x̄ (Linksmultiplikation, dann Konjugation in 𝕊);
- J2: x ↦ x̄·e₈;
- J3: Kern z ↦ i·z̄, Richtungen w ↦ i·w̄ mit i = L(e₈) und w̄ = Vorzeichenwechsel der Komponenten e₉ bis e₁₅ (Sprache ℂ ⊕ ℂ⁷);
- J4: Kern z ↦ i·z̄, Richtungen fest.
Für jede Fortsetzung, sechs Winkel θ, sieben Basisrichtungen und 20 Zufallsrichtungen p:
- B1: Bild der zwei Einheiten E₁ = L(e₈) und E₂ = L(e₈)L(u) unter X ↦ J X J⁻¹; liegt es in span{1, E₁, E₂, L(u)} (Rest ≤ 10⁻¹⁰), und mit
  welchem Vorzeichen bzw. mit welchem neuen Winkel θ′?
- B2: Bildet J Lösungen von D_θ auf Lösungen eines D_θ′ ab (mit Vorzeichenwechsel von Koordinaten)? Geprüft am Symbol.
- B3: Parität je Einheit nach x₀ = it, für die lineare und die antilineare Fortsetzung von J auf die komplexen Raten. Der Bestand führt J_B
  als antilinear (r51, r16.1); **maßgeblich für K2 ist die antilineare Fortsetzung**.

**Teil C (Liste fest, Zahlen blind): Gewicht.** Nur falls K2 erfüllt ist, sonst als Bericht. Fenster: β ∈ [0,549074; 0,549784] entspricht
v_m ∈ [2β/(1+β²)]. Kandidaten für v_m aus dem Bestand, ohne β_sym, γ_L, ε und ½ ln 3 als Geschwindigkeit (die wären das Ziel selbst):
½ (Gewichte von G), 1/√3, 1/√2, ⅔ (K), √(2/3), √3/2 (Betrag von ½ + J), ¾, ln 2, tanh 1, 2√2/3, cos(π/6 − φ), cos(π/12 − φ) mit
φ = 0,0395773, 1 − 2γ_string·… entfällt. Dazu die Kontrolle mit 13 verschobenen Zielen wie in H314.

## Hypothesen und Kriterien
- **K1:** Mindestens eine der vier Fortsetzungen bildet die Ebene der Tiefen-Erzeuger span{E₁, E₂} für alle θ und alle p auf eine Ebene
  derselben Art ab (Rest ≤ 10⁻¹⁰; θ′ darf von θ abweichen).
- **K2:** Unter einer solchen Fortsetzung ist nach x₀ = it der ganze Erzeuger J-ungerade (antilineare Fortsetzung). Gemischt (eine Einheit
  gerade, eine ungerade) heißt: Typ Drehung plus Schub wie in H276, kein J-ungerader Fluss.
- **K3:** Ein Kandidat aus Teil C liegt im Fenster, und kein verschobenes Ziel der Kontrolle wird getroffen.
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind. *Trägt teilweise*, wenn K1 und K2 erfüllt sind, K3 nicht. *Widerlegt*, wenn K1 für
  alle vier Fortsetzungen scheitert oder der Erzeuger unter jeder zulässigen Fortsetzung gerade oder gemischt ist.

## Erwartung des Prüfers
Offen für K1 und K2 (nicht gerechnet). K3: nicht erfüllt. Teil A: Ein J-ungerader Fluss mit lichtartiger Mode hätte seinen (doppelten) festen
Punkt beim Lichtpunkt; M bei 0,549 verlangte v_m = 0,844, nicht 1. Die Lesart „M ist fester Punkt“ und die Lesart „M wird in der Tiefe ½ ln 3
erreicht“ (H276) schließen sich dann aus.

## Folge, vorab festgelegt
Register unverändert. Trägt teilweise: Bilanz, Weggabel an den Autor. Widerlegt: Strang „Halte-Gesetz“ angehalten; die Bilanz H311 bis H319
wird fortgeschrieben. Ein Gewicht, das nur β umschreibt, zählt nicht.
