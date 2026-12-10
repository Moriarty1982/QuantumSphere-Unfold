# v5-r65: Nullmodell-Behandlung der Gestalt-Voröffnungen — sie lösen sich auf, kein Bestands-Posten trifft (C) UND (S) (Punkt 119, k802)

Runde mit einer Rechnung (k802, Vorab-Protokoll N1–N8 im Skriptkopf, RAM-Check
9,0/31,1 GB, **nicht blind**), am 10.12.2026 (Commit 85117d58). Anschluss an
k801 Ergebnis 3 („weiter“): die 16 stabilen C_req(p)-Werte werden gegen den
VOLLEN k798-Kandidatenpool mit derselben Maschine bewertet — **k798 wird als
Modul importiert** (dieselben Objekte, keine Kopie; Pool-Identität per V0
geprüft). Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert
(eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k802 mit `run/`-Ausgabe).

| Teil | Inhalt | Urteil |
|---|---|---|
| V0 (11 Prüfungen, 0 FAIL) | Pool-Reproduktion **exakt 3589** Klassen-C-Kandidaten (6854 Dateien, 652 114 Zeilen — Korpus seit k798 unverändert); k798-Anker-Regression 4/4 mit exakten p-Werten (0,615/0,305/0,199/0,117); k801-C_req-Regression 16/16; (S)-Flags 16/16. Tore wie k798 (d = 0, σ-Tor, p-Tor p ≤ 0,05); NEU: Bonferroni-Familienkorrektur über die 16 Ziele, α′ = 0,05/16 ≈ 0,0031 | erfüllt |
| Ergebnis 1 (k801-Voröffnungen lösen sich auf) | Im vollen Pool liegen NÄHERE Kandidaten als die vier Anker: Var a ε=½ p=4 → **0,0617** (d = 2,5·10⁻⁴, **p = 0,436**); p=2 → **0,035** (d = 3,5·10⁻⁴, **p = 0,537**) — lokaldichte-kompatibel, rauschkompatibel. Die 4-Anker-Abstände 4,91 %/6,98 % waren ein Artefakt des kleinen Anker-Sets | Voröffnungen aufgelöst |
| Ergebnis 2 (genau ein roher p-Tor, erwartungskonform) | Var a ε=1, p=4 (C_req = 0,294085): die Dezimalzahl **0,2941** aus einer Eigenwert-Tabelle (k658_out.txt, H428-Zweig, Maschinen-Ausgabe — kein Wörterbuch-Posten, Grenze k798-V7). Kein Bonferroni-Bestehen. Rausch-Erwartung: 0,0513 rohe Treffer pro Ziel × 16 ≈ **0,82**; beobachtet 1. Look-elsewhere: 16 × 3589 = **57 424 Vergleiche**. Dazu 59 σ-Voröffnungen (k798-Präzedenz: sämtlich Artefakte) | erwartungskonform, kein Befund |

Kern:
- **GESAMTURTEIL: KEIN Bestands-Posten trifft (C) UND (S).** Die
  zweidimensionale Schließungsbedingung ist im Bestand unerfüllt — die
  H543-Lücke ist jetzt in BEIDEN Dimensionen geprüft und unbesetzt. Damit ist
  der Kondensat-Kanal (k796–k800) UND die Gestalt-Erweiterung (k801–k802)
  vollständig negativ abgeschlossen.
- **Eine schließende Struktur muss Neues sein:** neuer Wörterbuch-Posten T_U,
  Wand-Dynamik (β, Kanal iii) oder eine dokumentierte neue Gestalt — jeweils
  **Nutzer-Entscheidung** (neue Posten/Registrierungen).
- Die H543-Berichtigung (Stabilitäts-Zusatz aus k801) steht weiterhin aus —
  dieselbe Nutzer-Entscheidung wie in v5-r63/r64 angezeigt.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r66; nächste freie Nummern ab H544, k803, Punkt 120 (gegen
main und offene Zweige prüfen).
