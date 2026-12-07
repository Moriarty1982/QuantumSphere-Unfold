# Vorab-Notiz H524: Ist der Nullteiler-Umlauf mit Seitenwechsel am Start eine Drehung durch die Zeit?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Seitenwechsel am Start testen“ (02:20 UTC) nach Runde v5-r36. Skript `k756_seitenwechsel_start_h524.py`,
Gegenprobe `k756b_gegenprobe.wl`. Nummern gegen `origin/main` und offene Zweige geprüft: k754 ist vergeben (Zufallscheck), H523/k755 hält der Thread „Zweite Zählung als Tachyon-Restentropie prüfen“; H524 und k756 frei.

## Frage
Punkt 53 fand: Auf den 42 Zwei-Index-Kreisen p → p⊕k → p⊕m → p⊕k′ → p (Kanten-Indizes k, k′, k, k′, m = k ⊕ k′; Start p = kleinster Knoten, untere Einheit) gibt der Umlauf
mit genau einer Kante auf der anderen Seite H = −1 auf genau zwei Richtungen. Liegt die gewechselte Kante am Start (Kante 1 rechts, R(e_k); übrige links), sind das
{e₀, e_k}: die Zeit e₀ und die Kanten-Richtung e_k drehen um, alle 14 übrigen Richtungen kehren in Eintrittsrichtung zurück. Das ist eine Drehung um π in der Ebene (e₀, e_k).
Lesart aus Punkt 53 (nicht geprüft): das ist „fast“ Marcs Drehung mit Austritt = Eintritt (Punkt 13), und die einzige Abweichung ist eine Zeitumkehr, die nach Punkt 7
erlaubt ist, wenn eine Drehung sie aufhebt.

Geprüft wird, ob die Kanten des Kreises selbst diese Drehung durch die Zeit tragen.

## Bezeichnungen
- L_a = L(e_a), R_a = R(e_a) (Vierteldrehungen, L_a² = R_a² = −1). Kanten-Operator einer Kante p → q: L_{p⊕q} (links) bzw. R_{p⊕q} (rechts).
- H_S = L_{k′} L_k L_{k′} R_k (Umlauf, Kante 1 rechts, Reihenfolge X₄X₃X₂X₁).
- Halbumlauf Y = L_{k′} R_k (Kanten 1 und 2).
- W_k: Vierteldrehung in der Ebene (e₀, e_k): e₀ → e_k, e_k → −e₀, alle übrigen Basisrichtungen fest. W_k² = H_S, falls H_S die Drehung um π in (e₀, e_k) ist.
- Gruppe G_c = ⟨L_k, L_{k′}, R_k, R_{k′}⟩ (vorzeichenbehaftete Permutationen der 16 Richtungen, endlich).

## Kriterien (blind)
- **K1 (Drehung durch die Zeit aus den Kanten):** W_k liegt in G_c, für alle 42 Kreise.
- **K2 (gleicher Takt):** Y² = H_S, d. h. der Umlauf mit Wechsel am Start ist zweimal derselbe Halbschritt, für alle 42 Kreise.

## Urteil (Regel)
trägt: K1 und K2 erfüllt. trägt teilweise: genau eines erfüllt. widerlegt: keines erfüllt.

## Nicht blind / Kontrollen (nicht Teil des Urteils)
- Bekannt aus Punkt 53 und L_k² = −1 (vor der Rechnung): H_S = diag(−1 auf {e₀, e_k}, +1 sonst) = L_k R_k, denn e_k(e_j e_k) = −e_k(e_k e_j) = e_j für j ∉ {0, k}. Wird nachgerechnet.
- Bekannt aus Punkt 53: bei Wechsel an Kante j ist H_j = B_j⁻¹ (L_a R_a) B_j (B_j = Produkt der Kanten vor der Wechselkante, a = Index der Wechselkante);
  als Mengen {s, s⊕a} mit s = Summe der Indizes davor. Wird nachgerechnet.
- Basisunabhängigkeit: K1, K2 unter 200 zufälligen Basis-Vorzeichen (e_k → s_k e_k, Saat 524) wiederholen; das Urteil gilt nur, wenn es in allen Konventionen gleich ist,
  sonst wird es als konventionsabhängig vermerkt und zählt als nicht erfüllt.
- Gegenprobe in Wolfram: unabhängiges Cayley-Dickson-Produkt, K1 (Gruppen-Abschluss) und K2 für alle 42 Kreise.
- Nachträglich (nicht Teil des Urteils): K1 mit der Gruppe aller 30 Vierteldrehungen {L_a, R_a}; Ordnung von G_c.

## Vorwissen geprüft
Punkt 7 (Zeit überall positiv aus passendem Rahmen, Zeitumkehr erlaubt, wenn per Drehung aufhebbar), Punkt 13 (Marcs Drehung, 84/336/42), Punkte 28–31 (Zeitmatrix,
Vierteldrehungen, Kanten links gesetzt, Spin-Hebung), Punkt 33 (Basis-Vorzeichen-Konvention), H517 (`nullteiler_drehung_h517/`: bipartit, nie ganze Bahn mit linken
Kanten), Punkt 52 (`k_gemischt_out.txt`: ein Seitenwechsel ⇒ ganze Bahn auf 42 Zwei-Index-Kreisen, basisunabhängig), Punkt 53 (`k_zweiindex_out.txt`: Nebenklassen,
−1-Paar). Keine frühere Rechnung zu W_k in G_c oder zu Y² gefunden.

## Seed-Liste
Kein Eintrag wird gesenkt erwartet (die Lesart „Zeit überall positiv“ steht nicht auf der Seed-Liste); erwartet: 6 Zahlen, 1 Bit, 8 Setzungen, gleich.
