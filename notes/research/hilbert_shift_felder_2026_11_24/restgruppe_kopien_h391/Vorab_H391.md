# H391 · Fällt die Restgruppe t = kπ/3 des Flusses (H390) mit der Kopien-Symmetrie ℤ₃ (H237/H241/H300) zusammen? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc wählte nach H390 die Karte „H391: Restgruppe kπ/3 = Kopien?“.
Hypothese, Kriterium und Urteil: starkes Modell. Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
H390: Der Fluss der Feldregel e^{tG} dreht auf dem Kern um −3t/2, auf den Richtungen (ℂ⁷-Sprache, H290: G = −i/2 auf ℂ⁷, −3i/2 auf dem Kern) um −t/2;
die relative Phase Richtung gegen Kern läuft also mit t. Der einseitige Kompensator-Kanal (J_B, X; Minimum bei 45°, K = ⅔) ist nur unter t = kπ/3
invariant (⟨z, J_B z⟩ = cos 3t ab 45°), also unter einer Restgruppe der Ordnung 6 in t mod 2π. H300 (T1): ψ = Multiplikation der Richtungen mit
e^{2πi/3} bei festem Kern ist ein Automorphismus von 𝕊 (Phasen π/3, π/2, π nicht), τ = ψ∘g erzeugt die drei Felder bzw. Kopien (U_k = τ^k U₀).
H237: drei G₂-Kopien; H290: Kopien = reelle Formen bei Phase kπ/3; H241: ℤ₃-XOR der Kopien.

## Hypothese
Die Restgruppe {e^{kπG/3}} ist, bis auf eine Kernphase (Element, das nur auf dem Kern wirkt oder global ist), die Kopien-Gruppe: e^{(2π/3)G} wirkt auf den
Richtungen wie ψ (bzw. ψ⁻¹) und permutiert die drei G₂-Kopien zyklisch; der Zwischenschritt t = π/3 ist ψ^{±1/2}-artig und trägt zusätzlich ein Vorzeichen
(ℤ₆ = ℤ₃ × ℤ₂, ℤ₂ = Vorzeichen/Zeitumkehr). Dann hieße Z2 über den Kompensator: „die Wirkung hat statt des stetigen Flusses nur die Kopien-Symmetrie (und
ein Vorzeichen)“, eine Struktur, die im Bestand schon steht.

## Nicht blind, vorab gesagt
Aus H290 folgt analytisch: e^{tG} = e^{−3it/2} auf dem Kern, e^{−it/2} auf ℂ⁷, relative Phase e^{it}·(Kern fest gezählt). Bei t = 2π/3 ist die relative
Phase 2π/3, wie bei ψ. Ob e^{(2π/3)G} nach Abzug der Kernphase **genau** ψ ist (auch Vorzeichen, Händigkeit, ℂ-Struktur der Richtungen), ob es
die Kopien von H237 tatsächlich permutiert und was t = π/3 tut, ist offen und wird gerechnet.

## Vorwissen geprüft
H237 (`sedenion_bereiche_h237/`, k453: drei G₂-Kopien, Kern span{1, e₈}), H241 (`xor_kopien_h241/`, ℤ₃-XOR), H290 (Kopien = reelle Formen bei kπ/3,
G = −i/2 auf ℂ⁷), H300 (`bilder_zusammen_h300/`: ψ, g, τ, U_k = τ^k U₀; Phasen π/3, π/2, π keine Automorphismen), H389/H390 (Klein-Gruppe, Restgruppe
kπ/3), H247 (Brannen δ = θ/2), `drei_kopien_k259/`.

## Test
- **A (nicht blind):** Spektrum von e^{tG} auf Kern und Richtungen; relative Phase als Funktion von t.
- **B1 (blind):** Für t ∈ {π/3, 2π/3, π, 4π/3, 5π/3, 2π}: Zerlege e^{tG} = K_t · W_t mit K_t nur auf dem Kern (bzw. e^{αL8} global) und W_t mit festem Kern.
  Ist W_t ein Automorphismus von 𝕊 (Produktrest)? Gleich ψ, ψ⁻¹, ψ²? Permutiert W_t die drei G₂-Kopien aus H237 (Bild jeder Kopie = welche Kopie,
  Rest)? Wie wirkt t = π/3 (Kopie auf sich, auf eine andere, oder auf keine; Vorzeichen)?
- **B2 (blind):** Die Gruppe, unter der die J_B-Quartik invariant ist (Restgruppe, H390), mit der Gruppe vergleichen, die die Kopien als Menge festlässt:
  gleich, Untergruppe, Obergruppe? Rolle von C (Zeitumkehr) und J_B im ℤ₂-Anteil.
- **B3 (blind):** Bestand: Steht irgendwo, dass die Feldwirkung bzw. Feldregel nur die Kopien-Symmetrie (ℤ₃) hat oder den stetigen Fluss bricht?
  (Kurzer Katalog: H241, H300, r76, v5-Runden; Stichworte „ℤ₃“, „Kopie“, „copy“, „Z_3“, „breaks“.)

## Kriterium
- **trägt:** e^{(2π/3)G} ist nach Abzug einer Kernphase exakt ψ^{±1} und permutiert die drei Kopien zyklisch, und die Restgruppe der J_B-Quartik ist genau
  Kopien-ℤ₃ × ein Bestands-ℤ₂ (Vorzeichen, C oder J_B). Z2 über den Kompensator ist dann gleichwertig mit „Fluss auf die Kopien-Symmetrie gebrochen“.
  Die Seed-Zahl sinkt nur, wenn der Bestand (B3) diese Brechung schon festlegt; sonst Umbenennung, Zahl gleich.
- **trägt teilweise:** Die Gruppen stimmen nur bis auf ein Zusatzelement oder nur auf Kern bzw. Richtungen überein, oder W_t ist kein Automorphismus, permutiert
  aber die Kopien.
- **widerlegt:** W_{2π/3} permutiert die Kopien nicht (oder ist nicht ψ-artig), die Gruppen haben nichts miteinander zu tun.

## Seed-Liste
Könnte Z2 senken, nur wenn der Bestand die Brechung des Flusses auf die Kopien-Gruppe schon enthält (B3). Sonst Zahl gleich.

## Werkzeuge
Python `k619_test_h391.py` → `k619_out.txt` (Konstruktion wie `../kanal_symmetrie_h390/k618_test_h390.py`, Kopien wie `../sedenion_bereiche_h237/k453_test_h237.py`,
ψ und g wie `../bilder_zusammen_h300/k517_test_h300.py`); Wolfram-Gegenprobe `k619b_gegenprobe.wl` → `k619b_out.txt`.
