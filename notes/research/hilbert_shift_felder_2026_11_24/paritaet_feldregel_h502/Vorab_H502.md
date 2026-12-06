# Vorab-Notiz H502 · Folgt aus der Feldregel, dass die Kopplung der Kopien an die Massenmatrix unter der Zeitumkehr ungerade ist?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: K0 Kontrolle; zu K2 und K3 stehen unten auf dem Papier gewonnene
Erwartungen von Fable (bei H501 war eine solche Erwartung falsch). Blind sind K1 und K4. Anlass: Der Autor wählte am 06.12.2026 um 08:21 MEZ die Karte
„Parität aus der Feldregel? (H502)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: kleines Modell.
Skript `k733_paritaet_feldregel_h502.py` (Python, sympy exakt, numpy; Bausteine aus k728, k731, k732, k525), Gegenprobe `k733b_gegenprobe.wl` (Wolfram).

## Frage
H501: Der Abschluss als Lie-Algebra lässt drei Kopplungen zu, S (Ströme), T (Tensor-Dublett) und C. Unter der komplexen Konjugation K von M ist S
ungerade, T und C sind gerade. Die Forderung „K-ungerade bei unberührten Kopien“ wählt S, steht aber nicht im Bestand. Die Feldregel hat die antilineare
Symmetrie J_B (H386: J_B G J_B⁻¹ = −G). Legt J_B, so wie es im Bestand auf Felder, Ströme und Massenmatrix wirkt, die Paarung fest, sodass nur S
verträglich ist?

## Vorwissen geprüft
- H501 (`gsym_ausschluss_h501`): drei Geraden S, T, C; Paritäten unter K; Paarungen conj(L(u)) = ε·L(q·u) mit q in der Kopien-S₃: nur (q = 1, ε = −1)
  gibt S, (q = 1, ε = +1) gibt T und C, alle anderen Dimension 0. Die Zeitumkehr C der Kopien (θ → −θ, H455) ist die Spiegelung R und in der Zuordnung
  Z01 mit (Ortsspiegelung g_s, K) gepaart; dort sind alle drei äquivariant.
- H497 (`z2_volle_matrix_h497`): J_B = L8·C, J_B² = 1, J_B G J_B⁻¹ = −G; auf den Feldern und Strömen J_B u(θ, n) = u(−θ − π/2, n), keine feste Parität,
  Fixstrahl bei θ = −π/4 (mod π). In der Operator-Lesart D4 wirkt J_B auf M als komplexe Konjugation: C(ρ, δ) → C(ρ, −δ), P → −P. Der Bestand hat kein
  Wörterbuch für M = C + P auf der Algebra-Seite.
- H386, H387–H390: J_B auf dem Kern, Kompensator-Kanal; der Bestand nennt keine Transformationsregel der Wirkung (H390).
- H455: C (θ → −θ) als Zeitumkehr der Kopien. H472: Tausch w ↦ 2 − w = Viertelphase. H264, H293, H295: Ströme als Kommutatoren, Prüfgleichung.
- H261: Stärke κ = 4√(2/3) sin(φ/2) und Lage a = −30° − φ/2 (gesetzt); κ ist ungerade in φ.
- Hermitesche Matrizen: conj(M) = Mᵀ. Also lässt (g_s, K) den Zirkulanten C(ρ, δ) für jedes δ fest, reines K und reines g_s spiegeln δ → −δ.
- Das kleine Modell wiederholt die Stichwortsuche („J_B“ zusammen mit „Kopien“, „Versatz“, „Parität der Kopplung“, „Zeitumkehr“ zusammen mit „Strom“) und
  trägt Fundstellen in `k733_fundstellen.md` ein; beantwortet ein Fund die Frage schon, wird das vor der Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen (OP4), Frame-Tausch. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Kopplungen S, T, C wie k732 (Zuordnung Z01, Normierung ‖L(e_k)‖ = 2), Kopien-Amplituden o(θ) und Versatz Δo wie k731/k732, P₀ = (2/3)·L_S(Δo).
Algebra-Seite wie k728: Felder U_k = u(θ_k, n_k), J_B = L8·C. Antilineare Wirkungen auf M: K (reine Konjugation) und (g, K) mit g in der Orts-S₃.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** S, T, C und ihre K-Paritäten aus H501 sowie J_B u(θ, n) = u(−θ − π/2, n) aus H497 werden reproduziert (Reste < 10⁻¹²).
- **K1 (blind): Wirkung von J_B auf die Kopien-Amplituden.** Die Amplituden o_k, die in die Kopplung eingehen, werden aus den Feldern U_k gelesen
  (so, wie k731/k732 sie aus der Phase bilden). J_B verschiebt die Feldphase θ → −θ − π/2. Bestimmt wird die induzierte Abbildung auf dem Kopien-Dublett:
  (a) Ist sie eine von θ unabhängige lineare Abbildung J_K des Dubletts? (b) Wenn ja: welche (1, −1, ein Element der Kopien-S₃, eine Drehung um 90°,
  etwas anderes)? (c) Wie wirkt sie auf den Versatz Δo des Registers (exakt, nicht nur in erster Ordnung in φ)? Liest der Bestand die Amplituden auf mehr
  als eine Art aus den Feldern, wird jede Art einzeln gerechnet und benannt.
- **K2 (Erwartung notiert): Verträglichkeit je Kopplung.** Für jede antilineare Wirkung A auf M aus {K, (g, K) mit g in der Orts-S₃} und die Wirkung
  J_K aus K1: Raum der Kopplungen L = αS + βT + γC mit A(L(u)) = L(J_K u) für alle u im Dublett (exakt), Dimension und Basis. Erwartung: Ist J_K = −1
  auf dem Dublett, bleibt mit A = K genau S; ist J_K = +1, bleiben T und C; ist J_K = R, bleibt mit A = (g_s, K) alles und mit A = K nichts (H501).
- **K3 (Erwartung notiert): Die schwächere Fassung „der Versatz ist ungerade“.** Geprüft wird nur der eine Vektor u = Δo des Registers statt aller u:
  A(L(Δo(φ))) = L(Δo(−φ)) für A = K, je Kopplung, als Rest in Abhängigkeit von φ (Ordnung in φ, Wert bei φ des Registers), mit und ohne begleitende
  Ortsoperation, sowie für das volle M (Zirkulant plus Störung, δ(φ) → δ(−φ) gegen δ → −δ). Erwartung: In erster Ordnung in φ gilt die Gleichung
  genau für S, in zweiter Ordnung für keine der drei ohne begleitende Spiegelung der Lage a; ob eine Ortsoperation die zweite Ordnung heilt, ist offen.
- **K4 (blind): Legt der Zirkulant die Paarung fest?** Der ungestörte Teil C(ρ, δ(θ)) hängt selbst von der Phase ab. Für jede Wirkung A aus K2 wird
  bestimmt, welche Abbildung der Phase θ sie auf dem Zirkulanten bewirkt (θ → θ, θ → −θ, mit oder ohne Klassenwechsel), und ob das mit der Wirkung von
  J_B auf die Feldphase (θ → −θ − π/2, bis auf die im Bestand genannten Schritte der Kopien) für genau ein A übereinstimmt. Frage: Bestimmt der
  Zirkulant allein A und J_K, ohne Wahl, und welche Kopplungen lässt dieses Paar dann zu?

## Urteil, vorab festgelegt
- **trägt:** Die Wirkung von J_B, so wie sie im Bestand steht (H497 K1 auf den Feldern, D4 auf M), gibt ohne weitere Wahl ein Paar (A, J_K), unter dem
  genau S verträglich ist, exakt in φ.
- **trägt teilweise:** Genau S bleibt, aber nur mit einer benannten Wahl aus endlich vielen (zum Beispiel welche antilineare Wirkung auf M die
  Zeitumkehr ist), oder nur in erster Ordnung in φ; oder der Raum wird kleiner, ohne dass S eindeutig wird.
- **widerlegt:** Das vom Bestand gegebene Paar lässt alle drei, keine oder gerade nicht S zu, oder J_B induziert keine wohldefinierte Abbildung des
  Dubletts.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Auch bei „trägt“ bleiben Linearität, Stärke (Z4), Zuordnung (B4) und der Abschluss (H264-Lesart) gesetzt. Das Register bleibt
unverändert. Eine Einschränkung nur in erster Ordnung in φ zählt nicht als Herleitung.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Die Wahl „nur Ströme“ (H246; nach H501 eine Wahl aus drei) hat keinen eigenen Eintrag. Der Test kann zeigen, dass
sie aus S1 (Frame-Tausch J_B) folgt; dann bräuchte sie auch künftig keinen Eintrag. Die Zahl der Einträge ändert der Test nicht.
