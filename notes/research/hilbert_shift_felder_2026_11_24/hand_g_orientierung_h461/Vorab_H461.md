# Vorab H461 · Legt die gemeinsame Hand +G die relative Orientierung Re gegen Im fest?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k691 (Python), Gegenprobe k691b (Wolfram). Ordner `hand_g_orientierung_h461/`.
Auftrag des Autors (Karte nach H460: „Gemeinsame Hand G als Grund prüfen“).

## Frage
H460: Die Orientierung σ der Ortsreihenfolge ist in einem Sektor allein keine beobachtbare Größe (ein G₂-Automorphismus A, n₁ ↔ n₂, vertauscht mit
ψ, G, I und bildet σ = +1 exakt auf σ = −1 ab). Beobachtbar ist nur die relative Orientierung σ_rel = σ_Re·σ_Im (H459, Mischung, s_b).
Sie wurde B4 zugerechnet. H434: Gemeinsame Hand +G und S6 schließen den exakten B2-Partner aus; der Kopplungsterm W = ⟨V_Re, G V_Im⟩ hat
|W| = 3/2 bei gleicher Orientierung und mittelt sich bei einem allein gespiegelten Sektor zu 0.
**Hypothese:** Ein Objekt des Bestands, das aus dem einen G gebaut ist und beide Sektoren zugleich enthält, legt σ_rel = +1 fest, ohne neue
Auswahlregel. Dann ist σ_rel keine Wahl, und B4 ist wieder nur t ∈ ℤ₃.

## Kandidaten (alle aus dem Bestand)
- G1: Eine Bahn für beide Sektoren: τ = ψ g mit einem ψ (aus I = −2G) und einem g auf ℂ ⊕ ℂ⁷ (H300, H430, H459). Prüfen, ob die Re-Felder auf
  derselben τ-Bahn liegen müssen, wenn g der gemeinsame Schritt ist (und nicht je Sektor eigens gewählt), und welches σ_rel dann bleibt.
- G2: Kopplungsterm W = ⟨V_Re, G V_Im⟩ (H434), Summe über die drei Kopien, und die Varianten mit L(e₈), R(e₈).
- G3: Produktformel H290 (ℂ ⊕ ℂ⁷): Kern- und Richtungsanteil der Produkte Re-Feld · Im-Feld je Kopie; messbare Phasensummen (H291).
- G4: Kantenströme als Kommutatoren (H264/H293) über Sektorgrenzen: [U_Re,k, U_Im,k'] gegen die Prüfgleichung mit λ > 0.
- G5: Zeitrichtung S6 gemeinsam (Fluss e^{tG} auf beiden Sektoren zugleich, H432/H434), Vorzeichen des Flusses je σ_rel.

## Teile
- A: Für jeden Kandidaten den Wert bei σ_rel = +1 und σ_rel = −1 (je beide Einzelorientierungen), über alle (N)-Tripel des Im-Sektors und die
  zulässigen Re-Lagen (H449, H452), δ ∈ {π/12, φ-Wert}.
- B: Invarianz: gemeinsames Umbenennen (k → −k in beiden Sektoren) und gemeinsames A lassen jeden Kandidatenwert gleich; Umbenennen in einem
  Sektor allein ändert σ_rel.
- C: Für jeden trennenden Kandidaten: welche Bestandsregel (S3, S6, S8, H174, H264, Prüfgleichung, Bahn H430) verlangt welchen Wert? Ist eine
  neue Auswahl nötig (Extremum, „≠ 0“, Vorzeichen frei gewählt)?
- D: Kontrollen: H434 T3/T4 (|W| = 3/2, W = 0 bei einseitigem Spiegel), H459 Teil A (Re-Bahn nur σ_Re = +1 bei gegebenem ψ), H460 K1.

## Kriterien
- K1: Mindestens ein Kandidat trennt σ_rel (Unterschied ≥ 0,1 oder exakt 0 gegen ≠ 0) und ist unter gemeinsamem Umbenennen und gemeinsamem A
  invariant (Rest < 1e-12, Wolfram exakt).
- K2: Eine Regel aus dem Bestand (ohne neue Auswahl wie Extremum oder „Kopplung ≠ 0“) verlangt den Wert von σ_rel = +1.
- K3: σ_rel = +1 gibt Z01 mit s_b = +1 (sin δ_CP < 0), und kein zulässiger Kandidat verlangt σ_rel = −1.

## Urteilsregel
- trägt: K1–K3 ⇒ σ_rel hergeleitet; B4 wieder nur t ∈ ℤ₃; Streichung von B2 ruht nicht mehr auf einer Orientierungswahl.
- trägt teilweise: K1 und K3, K2 nur mit einer benannten neuen Auswahl (z. B. „Kopplung ≠ 0“) ⇒ Vermerk bei B4, Auswahl offen benannt.
- widerlegt: K1 nicht erfüllt, oder Kandidaten widersprechen sich (K3 verletzt) ⇒ σ_rel bleibt Wahl in B4; Entscheidung über B2 beim Autor.
Seed-Eintrag, den der Test berührt: B4 (Inhalt). Die Zahl der Einträge kann nicht sinken (B4 bleibt wegen t ∈ ℤ₃ ein Bit); der Test entscheidet,
ob die Streichung von B2 ohne verdeckte Orientierungswahl steht.

## Vorwissen geprüft
H460 (`psi_drehrichtung_h460/`, σ in einem Sektor Etikett, A), H459 (`bahn_spiegel_h459/`, Bahn trennt g/g⁻¹ über Vorzeichen von G in ψ),
H434 (`chirale_kopplung_h434/`, gemeinsame Hand +G, W), H433 (`re_liest_im_baum_h433/`, B2 = relative Orientierung, C1), H432 (Fluss
gibt Reihenfolge g), H430 (Bahn-Wörterbuch), H300 (`bilder_zusammen_h300/`, eine Bahn τ), H290/H291 (Produktformel, messbare Phasen),
H293/H264 (Kantenströme, Prüfgleichung), H449/H452 (Re-Lage, C1), H324 (Hand und Zeitrichtung getrennte Bits).

## Blindheit
Teilweise nicht blind: H434 zeigt schon, dass W bei einseitigem Spiegel verschwindet (G2 trennt also wahrscheinlich, braucht aber eine Auswahl
„W ≠ 0“). Offen sind G1 (gemeinsames g), G3, G4 und ob eine Bestandsregel ohne neue Auswahl den Wert verlangt (K2).
