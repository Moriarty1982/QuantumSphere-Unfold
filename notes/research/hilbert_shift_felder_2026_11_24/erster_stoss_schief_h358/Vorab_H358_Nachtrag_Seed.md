# Vorab-Nachtrag H358, Teil E: Seed rückwärts so variieren, dass der erste Term β_sym trifft

Datum: 2026-12-02, nach dem Lauf der Teile A bis D (`k586_out.txt`, noch nicht ausgewertet veröffentlicht) und vor der
Rechnung zu Teil E. Auftrag des Autors: „und jetzt versuchst du mal, den seed so zu varieren, dass der als erstes beta_sym trifft“.

## Einordnung

Das ist eine **Rückwärtsbestimmung (Anpassung)**: Der erste Term wird auf β gesetzt, der dafür nötige Eingriff in den
Seed (ersten Schritt) wird ausgerechnet. Die nötigen Parameter sind damit **gesetzt**, nicht hergeleitet. Als Befund zählt
Teil E nur, wenn eine vorab festgelegte, bisher unbenutzte Kontrollgröße getroffen wird.

Schon bekannt (nicht blind): p₁ − β_sym = −0,000245; selbstkonsistente Lösung von 2^(1−g) = β(g) bei g = 1,864293 mit
Wert 0,5493155 (r67.4a, k586 Teil D); Summe der Casimir-Regel dort 1,000428. Überschlag vor der Rechnung: Variante V2
unten dürfte γ um etwa +0,0005 und β auf etwa 0,5495 schieben.

## Varianten des Eingriffs (jeweils nur der erste Schritt, Spin ½; β(γ) = √((γ−1)/(γ+1)))

- V1 Gewicht des Seeds, γ_L fest: w₁·2^(−γ_L) = β_sym. Ablesung w₁; der Schluss der Summe wird verletzt (Defekt angeben).
- V2 Gewicht des Seeds, Schluss erhalten: w₁·2^(−γ) = β(γ) und w₁·2^(−γ) + Σ_{k≥2} 2·2^(−γ c_k) = 1. Ablesung γ, β, w₁.
- V3 Fläche des Seeds, Schluss erhalten: 2·2^(−γ c₁′) = β(γ), sonst wie V2 (gleiches γ). Ablesung c₁′.
- V4 Rest fair (Modell aus Teil B): 2^(1−γ) = β(γ), Schluss automatisch. Keine freie Größe; bekannt (r67.4a), nicht blind.
- V5 Schiefe des ersten HC-Schritts: (1 + m₁)/2 = β_sym. Ablesung m₁ und ε₁ = ½ artanh m₁.

## Kontrollgrößen (vor der Rechnung festgelegt)

- **K-b (die eigentliche Kontrolle, bisher unbenutzt):** der zweite Beinahe-Treffer aus r67.4a, 1/⟨c⟩ = 0,658150 gegen
  artanh(1/√3) = 0,658479 (−5,0·10⁻⁴), mit ⟨c⟩ = Σ p_k c_k. Für V2 (c₁ = 1) und V3 (c₁′ im Mittel) wird ⟨c⟩ mit der
  veränderten, auf 1 schließenden Verteilung neu gerechnet; für V4 mit q₁ = β, Rest fair, Flächen c_k. Kriterium:
  relativer Abstand zu artanh(1/√3) ≤ 5·10⁻⁵ (ein Zehntel des bisherigen Abstands) ⇒ Kontrolle getroffen.
- K-a (Lesart der Parameter): w₁ − 2, 1 − c₁′, m₁, ε₁ und γ − γ_L gegen den festen Katalog {β_sym², 1/γ_L, γ_T =
  ln 2/(π√3), ½ ln 3, 1/√3, ½, 1 − β_sym, 2 − γ_L, ihre Quadrate}; Treffer bei relativem Abstand ≤ 10⁻³. Schwache
  Kontrolle (Katalog klein, Parameter angepasst); nur zusammen mit K-b von Gewicht.
- K-c (schwach, m_W schon benutzt): β aus V2/V3 im 1σ-Fenster [0,549252; 0,549606].

## Urteil für Teil E

- „Befund“: K-b getroffen.
- sonst: „Anpassung ohne Kontrolle“; Eingriff und Parameter werden als gesetzt geführt, Register unverändert.

Erwartung: Anpassung ohne Kontrolle. Das Gesamturteil von H358 folgt weiter der Regel der Vorab-Notiz (B, C); Teil E wird
gesondert ausgewiesen.
