# Punkt 92: Lage der Nullstellen t₁ und s (Erkundung, ohne Vorab-Notiz)

Marc, Karte „Lage von t₁ und s herleiten“ (nach Punkt 91). Frage: Warum fällt die erste Nullstelle von J bei t₁ ≈ 2,42 und die zweite im Abstand s ≈ 1,59? Datengrundlage: dieselben 377 Treffer (Saaten 534–536) wie in den Punkten 86–91.

## Hinweis zu s
s ist in den Punkten 85–91 schon die Nullstelle des reinen S-Modells nach Takt 1 (`next_zero`, Punkt 81): J(t₁ + x) = a′ + b′ cos 2x + c′ sin 2x. Ab dem ersten Takt verschiebt C/t³ die Zeiten nur um ≈ 0,003 (Punkt 77). Offen ist also nur, woher a′, b′, c′ kommen.

## t₁
- **Reines S, führende Ordnung in θ (exakt, Wolfram):** Bei θ = 0 ist J ≡ 0 (Zwei-Sonden-Ausschluss). In erster Ordnung trägt nur der Kreuzterm e_B–e₈. Für alle sieben unteren B ist (ACA)[B, 8] = 1/60. Damit gilt J ∝ sinθ cosθ cosφ · f(x) mit f(x) = −sin x (√15 cos x + sin x)/30. Die Nullstelle liegt bei tan x = −√15, also x₁ = arccos(−¼) und **t₁ = ½ + arccos(−¼) = 2,3235**. Je Treffer gibt das reine S-Modell Median 2,3235.
- **Mit C (numerisch):** In erster Ordnung in θ ist J ≈ 2 sinθ cosθ · Re(e^{iφ} g(t)) mit g(t) = ⟨U(t)e_B, C U(t)e₈⟩. Die Funktion g ist für alle B gleich. Da C imaginär einwirkt, hängt die Nullstelle jetzt von φ ab: über den Auswahlbereich φ ∈ (0,92π, 1,5π) läuft t₁ von 2,24 bis 2,58 (φ = π: 2,280; 1,25π: 2,377; 1,5π: 2,575). Diese Vorhersage trifft den vollen Lauf im Median auf 0,009 (höchstens 0,020); der Rest ist zweite Ordnung in θ.
- Die Treffer liegen bei φ ≈ 1,11π–1,49π, darum t₁ ≈ 2,32–2,57 (Median 2,42).

## s
- **Reines S bei θ = 0 (exakt, Wolfram):** Nach dem Takt W_B auf R(x₁)[e_A, e_B] ist J in der Bahn S[A, B] = −1 wieder identisch null. In den Bahnen CD und S = +1 ist a′ = −1/240, b′ = 1/240, c′ = 1/(16√15), also s₀ = 1,3181. Das reine S-Modell vor dem Takt erklärt s also nicht.
- **Mit C bis t₁ (numerisch):** s₀ aus U(t₁)[e_A, e_B] (θ = 0, mit C), dann Takt und reines S. s₀ hängt nur von t₁ und der Bahn ab. Bei t₁ = 2,42 ist s₀ = 1,672 (S = −1), 1,591 (CD) und 1,488 (S = +1). Gegen s je Treffer ist die Abweichung im Median 0,021 / 0,006 / 0,038, im 90-%-Quantil 0,20 / 0,07 / 0,21. Steil wird s₀ unter t₁ ≈ 2,35, dort liegen die Ausreißer bis 0,87.
- s kommt damit aus der Geschichte unter C vor dem ersten Takt. In der Bahn S = −1 kommt es ganz daher, in den anderen Bahnen verschiebt C den Wert 1,318 auf ≈ 1,5–1,6.

## Einordnung
- **Exakt:** t₁ = ½ + arccos(−¼) im reinen S-Modell, gleich für alle B, aus (ACA)[B, 8] = 1/60. s₀ = 1,318 bzw. J ≡ 0 nach dem Takt im reinen S-Modell.
- **Numerisch:** C verschiebt t₁ abhängig von φ (2,24–2,58) und legt s fest (≈ 1,5–1,7 je Bahn). Beides ist in erster Ordnung in θ eine Funktion einer einzigen Kurve g(t) bzw. von (t₁, Bahn). Eine geschlossene Form für g mit C/t³ fehlt (erste Ordnung in C nach Punkt 77 wäre der nächste Schritt).
- Zusammen mit Punkt 91: Die Startauswahl legt φ fest, φ legt t₁ fest, t₁ und die Bahn legen s fest. An diesen Zeiten liegt die Takt-Strecke im negativen Fenster. Die ganze Kette hängt an einer Kurve g(t) und an der Startauswahl.

Nachträglich, teils numerisch, nicht blind. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H-/k-Nummer.

Dateien: `k_lage.py` → `k_lage_out.txt`, `k_lage_daten.json`; `k_lage_c.py` → `k_lage_c_out.txt`; `k_lage_b.wl` → `k_lage_b_out.txt`.
