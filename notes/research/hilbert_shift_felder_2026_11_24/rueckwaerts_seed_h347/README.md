# H347 (k574): Rückwärtsrechnung aus bekannten Größen, Liste des Seeds

Anlass: Autor, 02.12.2026 (Testlauf mit bekannten Größen rückwärts; „Urseed“). Urteil: **trägt teilweise** (als Verträglichkeit,
überwiegend nicht blind). Alles rückwärts bestimmt / gesetzt, keine Herleitung; Register v5.9.0 unverändert.

| Datei | Inhalt |
|---|---|
| `Vorab_H347_Rueckwaerts_Seed.md` | Vorab-Notiz (Commit 146dd88) mit benutzten Größen, Kontrollgrößen und Kriterien |
| `k574_test_h347.py`, `k574_out.txt` | Python über das Modell k525: Seed rückwärts, 16 Bit-Kombinationen, Maske, Kontrollen |
| `k574b_gegenprobe.wl`, `k574b_out.txt` | Wolfram, eigene Mischungsrechnung; Protokoll der vier Fassungen |
| `Ergebnis_H347_Rueckwaerts_Seed.md` | Ergebnis mit Seed-Liste, Bilanz und Weggabel |

Kurz: Aus m_W, den Leptonmassen, θ₁₂, θ₁₃ und Δm²₃₁ zurückgerechnet liegen β_sym, K, λ und a₀ alle unter 1 σ bei ihren Setzungen.
Die nicht benutzten Kontrollen passen (Ω_m +0,5 σ, sin²θ₂₃ +1,4 σ, Δm²₂₁/Δm²₃₁ +1,8 σ, Vorzeichen J_CKM). Von den Vorzeichen-Bits
entscheiden die Daten nur die Ebene und (schwach) den Zweig; s, Kante und s_b sind Schreibweisen von λ und a. Das volle Modell braucht
keine zusätzliche Maske für den Materie-Frame. Seed: 7 Zahlen, 3 Bits und die strukturellen Setzungen.
