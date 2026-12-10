# v5-r66: H543-Berichtigung vollzogen + Kanal iii Stufe 1 — das parameter-freie Wand-Ladder-Profil ohne Treffer (Punkt 120, k803)

Runde in zwei Teilen auf Nutzer-Entscheidung „erst 1 dann 2“: zuerst die
H543-Berichtigung, dann der Aufbau der neuen schließenden Struktur (Weg β,
Wand-Dynamik), am 10.12.2026 (Commits a0da76a5, 11:57, und e567c7a1, 12:05).
Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren).
Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k803 mit `run/`-Ausgabe);
die Berichtigung steht im Registrierungs-README
`../v5_r61_h543_registrierung/README.md` (Berichtigungs-Abschnitt).

| Teil | Inhalt | Urteil |
|---|---|---|
| Teil 1 — H543-Berichtigung (Commit a0da76a5) | Die Schlussregel der H543-Registrierung (v5-r61) ist auf Nutzer-Entscheidung qualifiziert: ein (C)-Treffer legt η als Extremstelle fest, **schließbar als stabiles Gleichgewicht nur zusätzlich unter der Gestaltbedingung (S)** f″/f′(η_t) < E_int″/E_int′ = −r (r = 2,062/2,831/3,106/4,468; Belege k799-Befund, k801-Kriterium, k802-Bestandsprüfung). Ein Kandidat, der (C) ohne (S) trifft, ist als Schließung **widerlegt** („Stelle-Ortungs-Posten“); er bleibt als Ortungs-Posten vermerkt, schließt OP1 aber nicht. Die (T_U)-Bedingung ist unverändert (k798: kein Treffer). Die ursprüngliche Registrierung bleibt unverändert stehen | Berichtigung vollzogen (Nutzer-Entscheid) |
| Teil 2 — k803 (Kanal iii, Stufe 1) | Skript `k803_wand_ladder_profil.py`, Ausgabe `run/k803_out.txt` (mpmath dps 30; Vorab-Protokoll L1–L8 im Skriptkopf; RAM-Check 9,0/31,1 GB; **parameter-frei — keine neue Setzung**). Methodik wie k797: Anforderungsprofil vor Dynamik. Die Topologie-Spur dokumentiert die Wand-Modenleiter (Blatt-Gitter) **ω_n = 4/(n + τ₀/π)** mit dokumentiertem Mitglied n = 8 → β = 0,549417509080936 (V0-reproduziert). Geprüft wurden drei Resonanz-Familien gegen die Stelle plus die Kopplungs-Kaskade | siehe Zeilen unten |
| k803 Familie (M) | Bedingung ω_n = cosh 2η: nächste Struktur n=3 bei η* = **0,5808**, Abstand 0,0367, p (W3-Fenster) = **0,198** — rauschkompatibel | kein Treffer |
| k803 Familie (V) | Bedingung ω_n = √(2 sinh 2η) — die k796-NACHTRAG-Mode, von k797-W2 noch nie gegen die Leiter geprüft: nächste Struktur n=3 bei η* = **0,6079**, Abstand **0,0096**, p = **0,074** — rauschkompatibel, die nächste Struktur des Profils | kein Treffer |
| k803 Eintritts-Kaskade | Bedingung ω_n·cosh 2η = ε: **ε=1 klammert das Ziel** mit n=8 bei η_e = 0,6031 (knapp UNTER dem Ziel) und n=9 bei 0,6784 (knapp darüber); **ε=½ ebenso** mit n=15 (0,5914)/n=16 (0,6317) | Klammer strukturiert Stufe 2 |
| k803 Tor-Bilanz | **340 getestete Resonanzbedingungen (η ∈ [0, 2], n ≤ 120 nach k797-W3), 0 p-Tor-Durchgänge** — Bonferroni-Schwelle 1,5·10⁻⁴ erübrigt sich. V0 (7 Prüfungen, 0 FAIL): β-Reproduktion exakt; k797-W2-Verifikation (ω_T = 1 exakt nicht-resonant, Irrationalitäts-Lemma k793); γ_L/φ-Regressions; Umkehrungen exakt | kein Treffer |

Kern:
- **Keine parameter-freie Struktur der dokumentierten Wand-Modenleiter trifft
  die Stelle.** Auch die nachgeholt geprüfte (V)-Lesart (k796-NACHTRAG-Mode)
  bleibt mit p = 0,074 rauschkompatibel — die nächste Struktur des Profils, aber
  kein Befund.
- **Die Kaskaden-Klammer strukturiert Stufe 2:** das Kanal-(iii)-Extrem der
  Wand-Energie liegt strukturell ZWISCHEN zwei Eintritts-Schwellen — der
  η-Verlauf der Wand-Energie ist ein sequenzielles Einsetzen von Moden, kein
  glatter Term.
- **Stufe 2 braucht die Kopplungs-Kinematik als neuen Posten** (welche Mode
  koppelt mit welcher Stärke an welche Lesart-Mode) — Registrierung nur auf
  Nutzer-Entscheidung. Damit ist der nächste Konstruktionsschritt klar benannt;
  k803 hat ihn vorbereitet, ohne etwas zu setzen.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert; keine neue H-Nummer (H543 berichtigt, H544 frei),
keine Vorhersage berührt.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r67; nächste freie Nummern ab H544, k804, Punkt 121 (gegen
main und offene Zweige prüfen).
