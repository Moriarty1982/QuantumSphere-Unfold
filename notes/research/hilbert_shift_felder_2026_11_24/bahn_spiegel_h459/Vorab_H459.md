# Vorab H459 · Ist der Ausschluss der umgekehrten Reihenfolge (g⁻¹) durch die Bahn robust?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k689 (Python), Gegenprobe k689b (Wolfram). Ordner `bahn_spiegel_h459/`.
Auftrag des Autors (Karte nach H458: „Bahn gegen Spiegel prüfen (H459)“).

## Frage
H458: Die Feld-Lesart t = 2 ist mit Reihenfolge g ≥ 7,5σ von der Messung entfernt. Mit Reihenfolge g⁻¹ (ε = −) und Zweigpartner s_b = −1
gibt t = 2 exakt die gespiegelte Register-Lage (gleiche Winkel, δ_CP 258,5° statt 101,5°). Ausgeschlossen wird g⁻¹ nur durch die Bahn aus
H430 (H454: Rest 1,5 bis 1,73; H456: g⁻¹ scheidet durch die Bahn aus). Hängt an diesem Ausschluss das Vorzeichen von δ_CP?
**Hypothese:** Der Ausschluss ist robust: Er folgt allein aus S6 (Zeitrichtung, Hand +G), gilt im Re-Sektor ohne eigene Übertragung,
und die gespiegelte Lösung ist genau das Bild von Z01 unter K ∘ (G → −G) ∘ (j → −j) (H447), braucht also −G.

## Teile
- A: Bahnrest für Reihenfolge g und g⁻¹ im Re-Sektor, für alle t und beide s, einmal mit dem aus +G gebauten Bahnoperator (τ = ψ∘g, H300/H430), einmal mit −G.
- B: Prüfen, ob (t, ε, s_b) = (2, −, −1) exakt das Bild von (0, +, +1) unter K ∘ (G → −G) ∘ (j → −j) ist (Lage, Winkel, δ_CP).
- C: Geht in den Bahnoperator des Re-Sektors außer dem Vorzeichen von G noch eine Wahl ein (Kopien-Index, Ablesung, Übertragung aus dem Im-Sektor wie in H455)? Konkret: Ist τ im Re-Sektor derselbe Operator wie im Im-Sektor, oder wird er übertragen?
- D: Kontrolle: H454-Teil C (Bahnreste) und H458-Tabelle reproduzieren.

## Kriterien
- K1: Mit +G ist der Bahnrest für g exakt 0 und für g⁻¹ ≥ 1 (alle t, beide s); mit −G umgekehrt.
- K2: Die gespiegelte Lösung ist exakt das K∘(G→−G)∘(j→−j)-Bild von Z01 (Rest < 1e-12).
- K3: Der Bahnoperator im Re-Sektor ist ohne eigene Übertragung oder Lesart festgelegt (derselbe Operator aus G, keine Wahl außer S6).

## Urteilsregel
- trägt: K1–K3 ⇒ Ausschluss von g⁻¹ ruht allein auf S6; das Vorzeichen von δ_CP folgt aus S6 (die Lage t = 0 bleibt rückwärts bestimmt, H458). Seed-Liste gleich.
- trägt teilweise: K1 und K2 erfüllt, K3 nicht ⇒ Ausschluss hängt an einer Lesart im Re-Sektor; benennen.
- widerlegt: K1 nicht erfüllt (g⁻¹ für ein t zugelassen) ⇒ gespiegelte Lösung offen, Vorzeichen von δ_CP nicht festgelegt; Rückwirkung auf die Streichung von B2 (H449) an den Autor.
Seed-Eintrag, den der Test senken könnte: keiner; der Test sichert die Streichung von B2 und den H458-Befund ab (oder stellt sie in Frage).

## Vorwissen geprüft
H458 (`feld_lesart_t2_h458/`), H454 (`z5_zuordnung_h454/`, Bahn schließt ε = − aus), H456/H457, H449 (`spannung_kappa_h449/`: unter S6, S8, H263 nur Reihenfolge g), H447 (`reihenfolge_re_stroeme_h447/`: Umkehr = K ∘ (G→−G) ∘ (j→−j)), H434 (+G und S6 schließen den Partner aus), H430 (`versatz_woerterbuch_h430/`), H300 (τ = ψ∘g), H428 (B2 = R∘K).

## Blindheit
Weitgehend nicht blind: H447, H449 und H454 legen den Ausgang nahe. Neu ist die gezielte Prüfung, ob im Re-Sektor außer S6 eine Übertragung in den Bahnoperator eingeht (K3).
