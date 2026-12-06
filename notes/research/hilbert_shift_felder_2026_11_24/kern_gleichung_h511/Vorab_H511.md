# Vorab-Notiz H511 · Haben die Kerne K_c eine eigene Gleichung, die sie unabhängig von den Generationsfeldern festlegt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 17:47 MEZ, nach H510
die Karte „Eigene Gleichung der Kerne (H511)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k742_kern_gleichung_h511.py` (Python, numpy, scipy), Gegenprobe `k742b_gegenprobe.wl` (Wolfram). Nummern gegen main und offene PRs geprüft (keine offenen PRs;
H511/k742 nur als „nächste frei“ in `llm/Uebergabe.md`).

## Frage
H510: Als festes Feld genommen gibt der Kern K_c = ½[U_a, U_b] = U_aU_b = u(θ_ab, n_a × n_b) genau die reine Strom-Kopplung; der Bestand führt die Kerne (H242) aber
ohne eigene Gleichung. Legt die Relation K_aK_b = ℓ·exp(6δ·2G)K_c (H295) als Gleichung für unabhängige Unbekannte X₀, X₁, X₂ die Kerne selbst fest? Und bleiben
eigenständige Kerne unabhängig, oder fallen sie beim Ausintegrieren auf H509 zurück?

## Kandidaten
- **(E1) Kern-System als algebraische Gleichung.** Unbekannte X_c ∈ 𝕊 (allgemein, und eingeschränkt auf Kopien-Felder u(θ_c, q_c), q_c ∈ S⁶ ⊂ Im 𝕆) mit
  X_aX_b = ℓ·exp(6δ·2G)X_c für die drei zyklischen Paare (und ‖X_c‖ = 1). Lösungsmenge: Dimension (Tangentialrang), Bahnen unter den Symmetrien (G₂ ∩ Kopienstruktur,
  τ, Vorzeichen), Lage der Lösungen (Richtungen auf einer Fano-Geraden? Winkel θ_c?), ob die Kerne K_c von H295 darunter sind und ob jede Lösung zu ihnen äquivalent ist.
- **(E2) Rückweg zu den Generationen.** Zu einer Lösung X: Gibt es Generationsfelder U_k = u(2πk/3 − δ, n_k) mit U_aU_b = X_c, und wie viele (bis auf Symmetrie)?
  Folgt die Lage (N) bzw. (G) aus ℓ?
- **(E3) Ausintegrieren (Hubbard-Stratonovich, nicht blind in der Form).** Wirkung −|X|²/g + 2⟨X, J⟩ mit J aus H509: Elimination von X gibt g|J|² zurück (Teil 1 + Teil 2).
  Mit Zwangsbedingung E1 auf X (statt freier Hilfsgröße): Ist X durch E1 festgelegt (diskrete Lösung), sodass keine Rücksubstitution entsteht und die Hesse nach c nur Teil 1 enthält?
- **(E4) Fundstellen.** Gibt der Bestand dem „Biquaternion kernel“ (Companion, Sektoren Materie K₁, Tachyon K₂ = J·K₁, Photon K₃ = K₁K₂; H242) oder den Kernen eine
  eigene Feld- oder Bewegungsgleichung, eine Wirkung oder eine Zwangsbedingung? Wörtlich mit Datei:Zeile.

## Vorwissen geprüft
- H510 (k741): K_c = U_aU_b exakt, L(K_c) = Teil 1, Hintergrund-Lesart; Bestand ohne Kern-Gleichung.
- H509 (k740): g|J|² ⇒ Teil 1 + Teil 2; H508 (k739), H507 (k738).
- H295 (k512): K_aK_b = ℓ·exp(6δ·2G)K_c, ℓ = +1 in (N), −1 in (G±).
- H242 (`kernel_xor_h242`, k458): alte Definition „Biquaternion kernel“, K₃ = K₁K₂ = u_{−(α₁+α₂)}(e₃); Schluss ⇔ α₁ + α₂ + α₃ ≡ 0 (mod π); drei Kopien; ℤ₃-Regel.
- H241 (ℤ₃), H237 (drei G₂-Kopien, Kern span{1, e₈}; Vorsicht: anderer Wortsinn von „Kern“).
- Gesamtbild: OP4, Mastermodell. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Wie k738–k741. Lösungssuche E1: Newton/Least-Squares aus ≥ 2000 Zufallsstarts je Lage-Vorzeichen ℓ = ±1 und δ ∈ {π/12, π/12 − φ}; Tangentialrang am Lösungspunkt
(Jacobi-Rang der Gleichungen bei Nebenbedingungen); Klassifikation der Lösungen (Richtungen, Fano-Geraden, Winkel). E2: Least-Squares über (n_k orthonormal).

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** K_c aus k741 löst E1 (Rest < 10⁻¹²); Hubbard-Stratonovich mit freiem X gibt die H509-Hesse zurück (Rest < 10⁻¹²).
- **K1 (E1, blind):** Lösungsmenge: Dimension modulo der offensichtlichen Symmetrien. Erfüllt („legt fest“), wenn jede gefundene Lösung mit ‖X_c‖ = 1 im Kopien-Feld-Ansatz
  zu K_c äquivalent ist (Abstand nach Symmetrie < 10⁻⁹) und die Restdimension nach Symmetrie 0 ist; sonst Familie benennen (Parameter).
- **K2 (E2, blind):** Zahl der Generations-Tripel je Kern-Lösung; ob ℓ die Lage festlegt (ℓ = +1 ⇒ (N)).
- **K3 (E3):** Hesse nach c mit X aus E1 festgehalten: nur Teil 1 (T, C < 10⁻¹²)? Hängt die E1-Lösung von c ab (dann Rücksubstitution)?
- **K4 (E4):** Wortlaut-Fundstellen.

## Urteil, vorab festgelegt
- **trägt:** K1 erfüllt (E1 legt die Kerne bis auf Symmetrie fest), K3 erfüllt (keine Rücksubstitution, nur Teil 1) **und** K4 findet E1 oder eine Kern-Gleichung als
  Gleichung im Bestand.
- **trägt teilweise:** K1 und K3 erfüllt, aber die Relation steht im Bestand nur als hergeleitete Identität (H295) bzw. Definition (H242), nicht als Gleichung für eigene Felder;
  oder K1 nur bis auf eine benannte Familie.
- **widerlegt:** E1 hat eine Lösungsfamilie, die nicht in Stromrichtung liegt (oder K_c nicht enthält), oder X aus E1 hängt von den Amplituden ab (K3 nicht erfüllt).
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: B4, Orientierung, Stärke. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Falls K2 zeigt, dass ℓ (aus einer Kern-Gleichung) die Lage (N) festlegt, würde das S4 berühren; das wäre nur eine Verschiebung,
solange ℓ selbst gesetzt ist. Sonst ändert der Test die Zahl der Einträge nicht.
