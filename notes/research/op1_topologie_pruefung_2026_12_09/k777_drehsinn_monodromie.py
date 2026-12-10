# k777 — Drehsinn aus der Monodromie? Achsen-Frage und Universalitätsprüfung
# Erkundung, NICHT BLIND (Strukturprüfung; die Vorab-Kriterien stehen im
# README-Nachtrag, vor der Auswertung fixiert).
#
# Ausgang (k776 + Bilanz H348-H353):
#   (ii)  K = 2 ist durch die Verzweigungslesart getragen (u_eff² = 1 - K²/4,
#         K = 2 ⇔ Rang 1 = Verzweigung).
#   (iii-a) Der relative Drehsinn von Kräuselung und Lichtlinie war offen
#         (Gegensinn gäbe β = 0,4587). Behauptung zur Prüfung: Die Monodromie
#         legt den Sinn fest — im lokalen Modell w² = u läuft die Faserphase
#         IM SELBEN SINN wie der Umlauf (φ ↦ φ/2, positive Chiralität).
#   P6    Nach einem Umlauf um den Verzweigungskreis ist die Spiegelrichtung
#         -j (halbe Drehung). Behauptung: -j ist dieselbe Spiegel auf dem
#         anderen Blatt, denn die Decktransformation (Konjugation mit k)
#         bildet j auf -j ab: -j = k·j·k. Dann kehrt die Spiegelrichtung
#         als dieselbe physikalische Spiegel zurück — die 2π-Rückkehr (H280,
#         Basissicht) und die π-Rückkehr (Blattsicht) vertragen sich.
#   P7    Universalität: Die Schließbedingung K·L = 2πk + τ₀ mit K = 2,
#         L = 2πw/β (w = toroidale Windung der (w,1)-Kurve) und
#         τ₀ = -2 arctan(3/√2) hat im m_W-Fenster [0,54907; 0,54978] genau
#         für w = 1 eine ganzzahlige Lösung (k = 4, β = 0,5494175) — die
#         (1,1)-Kurve ist die einzige Hopf-kopierfähige Kurve, für die die
#         Überlagerungs-Schließung einen Wert im Fenster liefert.

import numpy as np
import sympy as sp

print("k777 - Drehsinn aus der Monodromie (P6) und Universalität (P7)")
print()

# --- P6: -j = k·j·k (exakt) ---
i_g = sp.Matrix([[0, 1], [-1, 0]])
j_g = sp.Matrix([[1, 0], [0, -1]])
k_g = sp.Matrix([[0, 1], [1, 0]])
d_pi = sp.exp(-sp.pi * i_g / 2)                 # halber Schub = π-Drehung
spiegel_nach_umlauft = sp.simplify(d_pi * j_g * d_pi.inv())
deck_bild = sp.simplify(k_g * j_g * k_g.inv())
print("P6  Spiegelrichtung nach einem Umlauf um den Verzweigungskreis:")
print("     d(π)·j·d(π)⁻¹ =", spiegel_nach_umlauft.tolist())
print("     Deck-Bild k·j·k⁻¹ =", deck_bild.tolist())
assert spiegel_nach_umlauft == -j_g
assert deck_bild == -j_g
print("     => -j = k·j·k exakt: Die π-gedrehte Spiegel ist die deck-")
print("        transformierte Spiegel. Auf dem anderen Blatt ist sie dieselbe")
print("        physikalische Spiegel; die 2π-Rückkehr (H280) und die π-Rückkehr")
print("        (Blattsicht) sind dieselbe Aussage in zwei Sichtweisen.")
print("        (P6 erfüllt — der Achsen-Widerspruch löst sich auf.)")
print()

# --- P7: Universalität über (w,1)-Kurven ---
tau0 = -2 * sp.atan(3 / sp.sqrt(2))
beta_target_lo, beta_target_hi = 0.54907, 0.54978
print("P7  Schließbedingung 4πw/β = 2πk + τ₀  =>  β = 2w/(k - arctan(3/√2)/π)")
print(f"     m_W-Fenster: [{beta_target_lo}; {beta_target_hi}]")
print(f"     {'w':>3} {'k':>3} {'β':>12} {'im Fenster?':>12}")
treffer = []
for w in range(1, 6):
    for k in range(2, 30):
        beta = 2 * w / (k + float(tau0) / (2 * np.pi))
        if beta_target_lo <= beta <= beta_target_hi:
            print(f"     {w:>3} {k:>3} {beta:12.7f} {'JA':>12}")
            treffer.append((w, k, beta))
        elif 0.3 < beta < 1.2 and k <= 12:
            print(f"     {w:>3} {k:>3} {beta:12.7f} {'nein':>12}")
print()
if treffer:
    ws = sorted(set(w for w, _, _ in treffer))
    print(f"     => Treffer für w ∈ {ws}; (1,1)-Kurve eindeutig: {ws == [1]}")
else:
    print("     => kein Treffer")
print()

# --- Chiralität der Monodromie (analytisch, zur Dokumentation) ---
print("Chiralität (analytisch): Im lokalen Modell w² = u mit u = r·e^{iφ}")
print("läuft die Blatt-Phase w = √r·e^{iφ/2} mit φ/2 — die Faserphase sammelt")
print("+π je Umlauf IM SELBEN SINN wie der Umlauf. Die Kräuselung (Spiegel-")
print("drehung K = 2 längs des Rings) ist als Fasertransport gelesen daher")
print("gleichsinnig zur Lichtlinie; der Gegensinn (β = 0,4587) ist kein")
print("Zustand der Überlagerung, sondern ihre falsche Orientierung.")
print("(iii-a) damit aus der Struktur abgeleitet — unter der Vorab-Annahme")
print("'Spiegelrichtung = Faserphase' (README-Nachtrag, vor der Auswertung).")
