# H665 (k940): Globaler Schluss für OP5 — reicht die lokale Schließung? Ja: Ausnahmen haben Maß null, Sperre gilt fast überall

Autor-Frage vom 26.12.2026: „Kann die lokale Schließung (H664) bereits die globale Schließung sein?“ Antwort: lokal
allein nein (Rangfrage, überabzählbare T*-Vereinigung), aber mit Satz 6/7 + Codim-1-Argument ja — und numerisch gestützt.

**Urteil (26.12.2026):** **trägt**. Analytisch: A ⊂ {J(u_{T*})=0, P_{T*}=0}, Niveaumenge {J=0} lokal codim 1
(t-Richtung via j_T≠0 bzw. u-Richtung via D_T≠0) ⇒ A lokal Maß null (Fubini) ⇒ global Maß null (abzählbare Vereinigung).
Numerisch: Monte-Carlo 0 von 48 Ausnahmen (Saat 665, J(u)>0.05, bis τ=1e-3; kleinste min J = 2,8e-2). mpmath 30 Stellen
konsistent (rel ≤ 6,7e-3). Restlücken benannt: D_T≤0 analytisch, Enden ohne Potenzverhalten, Satz 6′. OP5 global
geschlossen (fast überall Sperre), Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.

## Dateien

- `Vorab_H665_Global.md`: Vorab (0d884b60) + Nachtrag (e743456a).
- `Ergebnis_H665_Global.md`: Ergebnis-Notiz.
- `k940_global.py`, `k940_out.txt`, `k940_daten.json`: Monte-Carlo.
- `k940b_out.txt`: mpmath-Kontrolle.
- `vergleich.json`: numpy vs mpmath (2 Paare, PASS).
- `qam/`: QAM-Akte (htest_record, H665).

Der Rundentext steht in `../v5_r180_global_h665/rounds/v5_r180_round.tex` (Runde v5-r180). Modelle: `llm/Modell-Einsatz.md`.
