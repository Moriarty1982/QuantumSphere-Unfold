# Vorab H460 · Folgt die Drehrichtung +2π/3 im ψ-Faktor der Bahn (H300) aus dem Bestand?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k690 (Python), Gegenprobe k690b (Wolfram). Ordner `psi_drehrichtung_h460/`.
Auftrag des Autors (Karte nach Runde v5-r24: „Drehrichtung in ψ prüfen (H460)“).

## Frage
H459: Die Bahn τ = ψ∘g (H300) trennt die Reihenfolgen g/g⁻¹ der Re-Phasen exakt über das Vorzeichen von G in ψ = exp((2π/3)·I), I = −2G.
Außer G geht die Lesart (a) ein: Drehung +2π/3 (nicht −2π/3) als Faktor von ψ, am Im-Sektor gefunden (H300). Am Ausschluss von g⁻¹ hängt
das Vorzeichen von δ_CP (101,5° statt 258,5°) und damit die Streichung von B2.
Vorüberlegung (vor der Rechnung): Eine Umbenennung der Kopien k → −k kehrt g → g⁻¹ und +2π/3 → −2π/3 zugleich um. Unabhängig von
Konventionen ist daher nur die **relative Orientierung** σ = (Vorschub von ψ je Schritt) × (Schrittrichtung von g) bezüglich I.
**Hypothese:** σ ist im Im-Sektor durch den Bestand festgelegt: Die Felder aus H293 (Prüfgleichung, Phasen δ + 2πk/3), die Kette
H422–H427 (Klammerung, Lesart Ankunft, Baum bei δ_I = +π/12 bezüglich I = sign(c)·R(e₈)) und H174 (Elektron auf der g-festen Richtung)
lassen nur ein σ zu. Dann ist (a) keine eigene Wahl.

## Teile
- A: Umbenennungs-Invarianz: (ψ, g) ↦ (ψ⁻¹, g⁻¹) unter k → −k exakt prüfen; σ als einzige Invariante bestätigen (oder weitere finden).
- B: Im-Sektor mit σ = +1 und σ = −1: Bahnrest gegen die H293-Felder, Prüfgleichung, Massenspektrum (C-Operator H300 T2), Elektron auf der g-festen Richtung, Baumwert der Kette (H422–H427). Welche Bedingung trennt σ, wenn überhaupt?
- C: Was außer σ eingeht: Ist die trennende Bedingung schon ein Seed-Eintrag (S3, S6, H174) oder eine neue Lesart?
- D: Kontrolle: H459-Teil A (Bahnreste g/g⁻¹ mit τ_{±G}) und H300 T1/T2 reproduzieren.

## Kriterien
- K1: σ ist die einzige konventionsfreie Größe in (a) (Umbenennung exakt, Rest < 1e-12).
- K2: Genau ein σ ist im Im-Sektor mit H293 + Kette + H174 verträglich (das andere verletzt eine Bedingung um ≥ 0,1 oder exakt).
- K3: Die trennende Bedingung ist ein bestehender Seed-Eintrag oder hergeleiteter Bestand (keine neue Lesart).

## Urteilsregel
- trägt: K1–K3 ⇒ (a) ist keine eigene Wahl; der Ausschluss von g⁻¹ und die Streichung von B2 ruhen auf G, dem genannten Bestand und B4. Seed-Liste gleich (B2 bleibt gestrichen).
- trägt teilweise: K1 und K2 erfüllt, K3 nicht ⇒ (a) hängt an einer benannten Lesart; benennen.
- widerlegt: K2 nicht erfüllt (beide σ verträglich) ⇒ (a) ist eine verdeckte Wahl; die Streichung von B2 ist dem Autor erneut vorzulegen (möglicher Rückweg: ein Bit für σ).
Seed-Eintrag, den der Test berührt: keiner senkbar; geprüft wird, ob die Streichung von B2 (H449) eine verdeckte Wahl enthält.

## Vorwissen geprüft
H459 (`bahn_spiegel_h459/`: ψ_{±G}, Lesarten (a)–(c)), H300 (`bilder_zusammen_h300/`: τ = ψ∘g, U_k = τ^k U₀, C-Operator, Elektron auf g-fester Richtung), H391 (`restgruppe_kopien_h391/`: U_{2π/3} = −ψ permutiert Kopien), H293 (Prüfgleichung, Lagen (N)/(G)), H422–H427 (Kette, Klammerung, Ankunft, δ_I), H426 (`vorzeichen_c_h426/`), H174, H449 (`spannung_kappa_h449/`), H447 (Reihenfolge-Umkehr = K∘(G→−G)∘(j→−j)).

## Blindheit
Teilweise nicht blind: Die Umbenennungs-Invarianz (K1) ist vorab klar. Offen ist, ob der Im-Sektor σ festlegt (K2) und womit (K3).
