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

## Berichtigung (10.12.2026, Nutzer-Entscheidung „erst 1 dann 2"): die Schlussregel wird um das Stabilitäts-Kriterium qualifiziert

Anlass: k799 (v5-r63) hat gezeigt, dass ein (C)-Treffer die Ziel-Extremstelle als
**instabiles MAXIMUM** erzeugt — die Schlussregel „trifft ein Posten, legt die Stelle η fest
und OP1 kann geschlossen werden" ist ohne Stabilitäts-Zusatz ungültig. Die Berichtigung
steht seit v5-r63/r64/r65 als Befund fest und wird hier auf Nutzer-Entscheidung in die
Registrierung übernommen. Die ursprüngliche Registrierung (oben) bleibt unverändert
stehen; die (T_U)-Bedingung ist von der Berichtigung nicht berührt (k798: kein Treffer).

**Qualifizierte Schlussregel (ersetzt die oben stehende):** trifft ein Posten die
Größenbedingung **(C)**, legt er die Stelle η als Extremstelle fest; **schließbar als
stabiles Gleichgewicht ist sie nur zusätzlich unter der Gestaltbedingung**

  **(S)**  f″/f′(η_target) < E_int″(η_target)/E_int′(η_target) = −r,

mit r = 2,062 / 2,831 / 3,106 / 4,468 (Var. a ε=½/1, Var. b ε=½/1; k799/k801). Belege:
- k799: das gesetzte C·sech(2η) mit C = C_req erzeugt die Ziel-Extremstelle in allen
  4 Fällen als Maximum (E″ = −0,036/−0,300/−0,124/−1,049) — der sech-Term kompensiert
  die Steigung, nicht die Krümmung; Schließung als Minimum braucht |E_int″| < 1,008·E_int′
  (sech-Fall), gemessen 2,06–4,47 (Faktor 2–4,5 verletzt).
- k801: für die Familie sech^p(2η) gilt f″/f′ = 2(sech²2η − p·tanh²2η)/tanh 2η, also
  **p_min = (sech²2η_t + r·tanh 2η_t/2)/tanh²2η_t = 1,6252 / 2,0809 / 2,2438 / 3,0505**.
  Die registrierte sech-Gestalt (p = 1, f″/f′ = −1,007) kann die Stelle **prinzipiell nie**
  stabil schließen; Near-Invarianz der Größe C_req(p)/C_req(1) = sech^{1−p}(2η_t)/p
  (exakt) zeigt: die GESTALT, nicht die GRÖSSE, war das Hindernis.
- k802: kein Bestands-Posten trifft (C) UND (S) — volle-Pool-Prüfung (3589 Kandidaten,
  57 424 Vergleiche; 1 roher p-Tor = Rausch-Erwartung 0,82, kein Bonferroni-Bestehen).

**Folge für künftige Schließungskandidaten:** ein Kandidat muss BEIDE Bedingungen
ausweisen — (C) Größe C_req(f) = E_int′(η_t)/|f′(η_t)| gegen einen geerdeten Posten UND
(S) Gestalt am Ziel — und jede Prüfung zählt ihre Vergleiche (Look-elsewhere wie oben).
Ein Kandidat, der (C) ohne (S) trifft, legt η als instabile Extremstelle fest und ist als
Schließung **widerlegt** (k799-Befund); er bleibt als „Stelle-Ortungs-Posten" vermerkt,
schließt OP1 aber nicht. H543 bleibt offen; Kanal (iii) (Wand-Dynamik) unverändert der
benannte verbleibende strukturelle Weg.
