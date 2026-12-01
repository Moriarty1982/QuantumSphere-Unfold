# Vorab-Notiz H314 (k538): Lässt sich das Zählpostulat als Wand mit kleiner Gegenwelle lesen?

Stand 30.11.2026, vor der Rechnung. Anlass: Auftrag des Autors („prüfe das mal mit dem rücklauf zuerst dann und das postulat“); der Rücklauf
war H313 (widerlegt), dies ist das Postulat. Bezug: OP1; r67 (Zählpostulat), k396, H271, H275 bis H277, H288, H311 bis H313. Nummern H314,
k538 gegen `main` und offene Zweige geprüft (frei).

## Frage
Bei der Tiefe p₀ = ½ ln 3 und dem Anschluss A = 1 entspricht das Zählpostulat (β_sym = 0,5494056410) einer Wand mit der Gegenwelle
B/A = r_Z = +0,0018005 (H277, H313 Teil E). Bedeutet die Casimir-Fläche des Zählpostulats eine solche Gegenwelle? Genauer: Folgt r_Z aus
der Zählregel, oder ist es nur die Umrechnung zweier Zahlen, die nahe beieinander liegen?

## Vorwissen geprüft
- **r67/k396:** Zählregel Σ_{k≥1} 2^(1 − γ a_k) = 1 mit a_k = √(k(k+2)/3) (Casimir, k = 2j); γ_L = 1,8646997646, b = 1/γ_L = 0,536279,
  β = √((γ − 1)/(γ + 1)) = √((1 − b)/(1 + b)). Mit der glatten Fläche a_k = (k + 1)/2: γ = 2, b = ½, β = 1/√3. k396: Die Abweichung von ½
  ist der mittlere Flächenüberschuss der höheren Spins (⟨δa⟩ = 0,114450); Spin ½ allein gäbe exakt ½.
- **H276:** Die Regel β = √((1 − b)/(1 + b)) ist der Spiegelfluss der Frame-Leiter (b = tanh η_b, η_b = −ln β = 0,598918 = artanh(1/γ_L)).
  Die Wand-Lesart ist eine andere Abbildung: β = Tiefe.
- **H288:** Im Fenster liegen genau zwei Pakete: „Casimir + Regel des Bestands“ (0,549406) und „glatt + Null-Fluss“ (artanh ½ = 0,549306).
  −G² = 2C + ¼: glatt und Casimir unterscheiden sich um ¼ unter der Wurzel. Casimir + Null-Fluss gäbe artanh(1/γ_L) = 0,5989 (außerhalb).
- **H271/H308:** Die Nähe beider Zahlen ist nachträglich gefunden (−0,68σ); das Register unterscheidet sie nicht (Δχ² = +0,43).
- **H278:** Kontrolle der Trefferdichte mit dem Kriterium |Δβ| < 10⁻⁶; t = 2π lag 3,7·10⁻⁶ daneben und zählte nicht.
- **H313:** r_Z = +0,0018005; als Potenz von x wäre es x hoch 5,28 (nicht ganz). 37 frühere Herleitungsversuche für die Casimir-Fläche und
  H165 (laut k396); keiner las sie als Gegenwelle.
- Suche nach „Gegenwelle“ zusammen mit „Casimir“ oder „Zählregel“ unter `notes/research/` und im Wiki: kein Vorbefund außer H312/H313.

## Suchrichtung (rückwärts) und was vorab feststeht (nicht blind)
- Ziel: r_Z als Größe der Zählregel. Notwendig wäre eine Rechnung, die vom Unterschied „Casimir gegen glatt“ (dem Abzug ¼) auf einen
  Rückweg der Wand führt, ohne dass β_sym selbst eingesetzt wird.
- Auf Papier steht fest: Die beiden Pakete aus H288 benutzen **verschiedene** Abbildungen von b auf β. Auf dem Weg von glatt nach Casimir
  wandert die Zahl des Bestands von 1/√3 = 0,5774 nach 0,5494, also um 5 %, während die Wand-Lesart bei glatt schon 0,5493 gibt. Die
  Gegenwelle ist deshalb keine kleine Störung, die mit dem Abzug stetig von null anwächst. Das spricht vorab gegen eine Herleitung.
- Von Hand überschlagen (also im Ansatz nicht blind): Liest man die Wand mit der Tiefe des Casimir-Pakets, η_b = artanh(1/γ_L), so
  braucht sie u² nahe +¾, um β_sym zu geben (Überschlag: 0,5504 bei u² = ¾, etwa 0,001 daneben).

## Rechnung (k538 Python mit hoher Genauigkeit, k538b Wolfram)
- **Teil A: der Abzug als Parameter.** Familie a_k(λ) = √(((k + 1)² − λ)/(4 − λ)) (λ = 0 glatt, λ = 1 Casimir; a_1 = 1 für jedes λ).
  γ(λ), b(λ), β_B(λ) = √((1 − b)/(1 + b)). Wert λ₀ mit β_B(λ₀) = ½ ln 3; Fenster der W-Masse in λ; Gegenwelle r(λ), die bei der Tiefe p₀
  die Zahl β_B(λ) gibt, und ihre Steigung bei λ = 1.
- **Teil B: Kandidaten für r_Z (fest).** Der Katalog besteht aus den Größen der Zählregel
  Q = {¼; 1/γ_L − ½; 2 − γ_L; p₁ − ½ mit p₁ = 2^(1−γ_L); ⟨δa⟩ = 0,114450; ⟨1/(k+1)²⟩ mit den glatten Gewichten 2^(−k); dasselbe mit den
  Casimir-Gewichten 2^(1−γ_L a_k); x; β_sym; 1/γ_L; p₁; p₀} in den Formen q, q², q³, q⁴ und q·q′ (zwei verschiedene), zusammen 114 Werte.
- **Teil C: Wand mit der Tiefe des Casimir-Pakets.** Tiefe η_b = artanh(1/γ_L); Zahl tanh(q η_b)/q bzw. tan für u² = q² ∈ {1, ¾, ½, ¼, 0}
  und für −¼, −½, −¾, −1; genauer Wert von u², der β_sym gibt.
- **Teil D: Kontrolle der Trefferdichte.** Derselbe Katalog gegen 16 verschobene Ziele r_Z·2^(m/4), m = ±1 bis ±8.
- **Teil E: Spin für Spin.** Casimir-Fläche nur für die Spins bis k ≤ K, darüber die glatte Fläche (K = 1 ist die glatte Regel, weil
  a_1 = 1 in beiden Fällen gilt; K = 2, 3, 4, 10, ∞). Wie wächst r mit den höheren Spins, und welcher Anteil stammt von welchem Spin?
- Wandformel für alle Teile: Zahl = tan(√r · s)/√r für r > 0, tanh(√|r| · s)/√|r| für r < 0, mit A = 1, r = B/A = −u² und Tiefe s.

## Entscheidungskriterien (fest)
- **K1 (Herleitung):** erfüllt, wenn ein Kandidat aus Teil B r_Z so trifft, dass |Δβ| ≤ 10⁻⁶ ist (das entspricht |Δr| ≤ 1,8·10⁻⁵, also
  1 %), **und** Teil D für die 16 verschobenen Ziele zusammen höchstens einen Treffer zeigt.
- **K2 (Wand mit Casimir-Tiefe):** erfüllt, wenn einer der neun Werte von u² in Teil C eine Zahl im Fenster [0,549074; 0,549784] gibt.
- **K3 (Stetigkeit):** erfüllt, wenn r(λ) in Teil A für λ → 0 gegen null geht (dann wäre die Gegenwelle eine Störung, die mit dem Abzug
  wächst). Vorab erwartet: nicht erfüllt.
- **Urteil:** *trägt*, wenn K1 und K3. *Trägt teilweise*, wenn K1 oder K2 allein erfüllt ist; ein solcher Treffer gilt als Kandidat für
  einen Folgetest und nicht als Herleitung. *Widerlegt*, wenn keines erfüllt ist: Dann ist „Zählpostulat = kleine Gegenwelle“ nur eine Umrechnung.
- **Was nicht zählt:** r_Z selbst oder jede Größe, in die β_sym über die Wandformel eingesetzt wurde; Abgleich mit φ; Formen außerhalb des
  Katalogs.

## Erwartung (vor der Rechnung)
Widerlegt. Erwartet: K3 nicht erfüllt (r(0) liegt bei +0,3, weil die glatte Regel 1/√3 gibt); kein Katalogtreffer; in Teil C liegt u² = ¾
knapp außerhalb des Fensters. Blind sind λ₀, das Fenster in λ, die 114 Werte, die Trefferdichte und der genaue Wert von u².

## Folge
Unabhängig vom Ausgang: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread. Kurzfassung und Wiki
bekommen einen Absatz. Die Ergebnis-Notiz enthält eine Bilanz H311 bis H314.
