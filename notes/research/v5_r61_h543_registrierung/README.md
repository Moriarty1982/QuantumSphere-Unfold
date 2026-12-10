# v5-r61: Registrierung des fehlenden Bestands-Postens der Stelle (Punkt 115, H543)

Registrierungsrunde ohne neue Rechnung. Der Vorschlag wurde am 10.12.2026 in
`notes/research/op_stelle_aufbau_2026_12_09/README.md` (Abschnitt „H543-Registrierungs-
vorschlag") vorbereitet und **am 10.12.2026 auf Nutzer-Entscheidung registriert** (Präzedenz
v5-r52/H540 und v5-r58/H542; die dritte Registrierung der Erkundungsspur). Register
v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren; H543 ist eine
Erkundungs-H-Nummer, kein Eintrag des Zenodo-Registers). Seed-Liste: **6 Zahlen, 1 Bit,
8 strukturelle Setzungen** (gleich — H543 ist ein Anforderungsposten an den Bestand, kein
Seed-Bit).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k796/k797 mit `run/`-Ausgaben;
Wolfram-Gegenproben: `NACHHOL_WOLFRAM.md`, abgeschlossen am 10.12.2026; blinde
ChatGPT-Wolfram-Proben siehe unten).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r61.1 | 115 | **H543 — Der fehlende Bestands-Posten der Stelle:** die Stelle von k771–k797 schließt η_target genau dann, wenn im Bestand **(C)** ein geerdeter Koeffizient des einzigen fallenden Terms C·sech(2η) existiert, der **C_req(η_target) = E_int′(η_target)/(2·sech(2η)·tanh(2η)) = 0,06504 ω_T² (ε = ½) bzw. 0,33483 ω_T² (ε = 1)** trifft (k771-konforme Kopplung M–T + M–V, Variante b; direkt/Variante a: 0,0379/0,1814 ω_T²), oder **(T_U)** ein dokumentierter Umlauf-/Perioden-Posten an der Wand mit **γ_L·T_U ≡ τ₀ (mod 2π)**, **T_U,req(m = 1) = 2,1572 ω_T⁻¹** (bester dokumentierter Nah-Treffer: T_U = \|τ₀\|, Abstand 0,1927 rad — kein Treffer) | **registriert, offen** (nicht blind — die Anforderungswerte sind das Ergebnis von k796/k797, Punkt 114; Prüfgleichungen **k797 W4/W5**; jeder künftige Kandidat wird gegen genau diese zwei Zahlen getestet, jede Prüfung zählt ihre Vergleiche (Look-elsewhere wie W5: 24); ein als Stellen-Grund vorgeschlagener Kandidat, der beide Werte verfehlt, ist als solcher **widerlegt**; trifft ein Posten, legt die Stelle η fest und OP1 kann geschlossen werden) |

Kern:
- **Was H543 leistet:** die von k796/k797 nachgewiesene Lücke (kein Bestands-Grund für C,
  kein Wörterbuch-Posten T_U) wird als messscharfe Anforderung an den Bestand fixiert —
  zwei Zahlen je Zweig (0,06504/0,33483 ω_T² bzw. 2,1572 ω_T⁻¹).
- **Was H543 nicht leistet:** sie beweist die Existenz eines solchen Postens nicht und
  trägt die Stelle nicht von selbst; die Existenzfrage hängt am Bestand (Inventur,
  Wörterbuch, künftige Runden).
- **Blinde Bestätigungen (10.12.2026, ChatGPT-Connector wolfram.WolframLanguageEvaluator,
  ohne Nennung von Erwartungswerten):** k796-Variante b C_req = 0,06504/0,33483 und die
  k774-F2-Minima η = 1,73413/1,59734/1,43476/1,55912 (Variante b; Variante a: keine
  inneren Minima) — beide PR-#899-Korrekturen doppelt belegt; die Skripte
  k796_fall_audit.py und k774_laufende_kopplung.py tragen die korrigierte Logik
  (NACHTRÄGE im Kopf, historische run/-Ausgaben erhalten).

Grenzen: das Inventar (k796) erfasst nur dokumentierte η-Nennungen; ein undokumentierter
Bestands-Posten wäre bei einer erweiterten Inventur nachzutragen. Die Treffer-Kriterien
folgen der k797-Methodik (lokales Nullmodell bzw. dokumentierte Messunschärfe des
Kandidaten); eine scharfe Toleranzzahl wird je Kandidat VOR dessen Prüfung fixiert — die
Look-elsewhere-Zählung gehört dazu. Kanal (iii) (Wand-Energie-Extrem) bleibt benannt,
ohne Wand-Dynamik aber nicht rechenbar (k797-Grenze, unverändert).
