# H427 · Ist das Vorzeichen des Im-Baums dasselbe Bit wie das Vorzeichen von δ_CP? Ergebnis

04.12.2026. Vorab: `Vorab_H427.md` (Commit 71129dae). Rechnung `k657_baum_dcp_h427.py` → `k657_out.txt`, Gegenprobe `k657b_gegenprobe.wl` →
`k657b_out.txt` (Commit 982a05c8). Nachtrag nach der Hauptrechnung `k657c_b2_zweig.py` → `k657c_out.txt`, Gegenprobe `k657d_gegenprobe.wl` →
`k657d_out.txt` (Commit ed5bf793).

**Urteil: widerlegt.** Es sind zwei getrennte Bits. Das Vorzeichen des Im-Baums (S3, Kette mit Lesart „Ankunft“) legt δ_e fest, aber nicht das
Vorzeichen von δ_CP. Der Zweig B2 (s_b → −s_b zusammen mit a → 180° − a) dreht bei festem δ_e und festem Kettenbaum allein sin δ_CP um,
bei gleichen Winkeln. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Was die Rechnung zeigt
- **T1 (1344/1344 (N), Kontrolle (G)):** Die Ablesung aus H325 Teil C gibt im Trefferzustand der Kette d = −δ_R für alle Kopien. Der Kettenbaum
  (c > 0, δ_R = +15°) hat bezüglich I = R(e₈) die Phase −15°. Bezüglich der Zeit-Einheit sign(c)·I ist er in beiden Welten −15°. Das „δ_I“ aus
  H426 und das „δ_I“ aus H325 haben entgegengesetzte Vorzeichenkonventionen und beschreiben denselben Zustand.
- **T2:** Der Fluss exp(θG) aus dem reellen Feld ist exakt U_k mit δ_R = θ/2 (Rest 2,5·10⁻¹⁶). Er erreicht den Kettenbaum bei θ = c·30°, also
  bei Uhrzeit t = +30° in beiden Welten. Die Lesart „Ankunft“ (H425/H426) und die Lesart (a) aus H325 („die Zeit läuft längs des Flusses von G
  aus dem reellen Feld“) wählen denselben Zustand. Das ist neu und verbindet die beiden Ketten.
- **T3:** In den mit S8 verträglichen Paarungen ((i)+(N), (ii)+(G)) gibt der Kettenbaum bezüglich der Zeit-Einheit sin δ_CP = −0,97989
  (258,49°), für beide Wahlen der Flavor-Einheit. Die übrigen Paarungen widersprechen S8 (unter S8 falsche Winkel, sin²θ₁₃ = 0,0101).
- **T4:** Gemeinsam klappen nur c → −c und die Nummerierung k → −k um (das ist der Spiegel aus H426). Getrennt klappt in k657 nur, was eine
  andere Setzung verletzt: Konvention oder Lage gegen S8 bzw. S4, s_b allein gegen die Winkel. Die Zeile „Flavor-i = I → −I“ vergleicht in
  verschiedenen Einheiten; bezüglich der Zeit-Einheit bleibt dort alles gleich (T3).
- **Nachtrag T4 (k657c/k657d, nach der Hauptrechnung):** Die Hauptrechnung hatte den Zweig B2 selbst nicht durchgespielt, nur s_b allein.
  Wörtlich wie in k574b (a₀′ = −180° − a₀ − x, edge = −1) am Registerpunkt: gleiche Winkel (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449,
  |U_e1|² 0,6808), sin δ_CP −0,9799 → +0,9799 (258,49° → 101,51°), δ_e = −15° und τ unverändert. Das gilt in allen 32 Zeilen, für c > 0 und
  c < 0 und für (i)+(N) wie (ii)+(G). B2 ist nicht der Spiegel (c, δ) ↦ (−c, −δ): Dieser dreht δ_e um und verschiebt die Winkel. Wolfram
  bestätigt Basis und B2-Zweig im kanonischen Fall ohne Meldungen.

## Urteil nach der Vorab-Regel
Die Regeln wurden in der festgelegten Reihenfolge geprüft. **widerlegt:** T4 findet eine Wahl des Bestands, nämlich B2 selbst, die das
Vorzeichen von δ_CP umdreht, ohne das Vorzeichen des Kettenbaums umzudrehen. Ohne den Nachtrag hätte die Hauptrechnung „trägt“ nahegelegt.
Der Nachtrag vervollständigt nur den in T4 vorab festgelegten Umfang („jede Bestandswahl“), er ändert kein Kriterium.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Kettenbaum (H426) = Zustand, den der Fluss von G aus dem reellen Feld vorwärts in der Zeit erreicht (H325 Teil A). Mit S8
  liegt damit δ_e fest (−15° bezüglich der Zeit-Einheit).
- **Hergeleitet (Präzisierung zu H325):** Die Aussage aus H325 „das Vorzeichen von δ_CP hängt nur an δ_e = δ_I“ gilt nur bei festem Zweig
  (s_b, a). Über den Zweig hinweg hängt es zusätzlich an B2. H325 bleibt so stehen (append-only), diese Einschränkung gilt ab hier.
- **Gesetzt bleibt:** B2 als eigenes Bit, S3 mit Lesart „Ankunft“, S4, S8.
- **Nicht blind:** gegenüber Daten und H125 (bekannt). Nachträglich ist der Nachtrag zum B2-Zweig.

## Seed-Liste
Gleich (7/2/9). B2 präziser: „H427: unabhängig vom Vorzeichen des Im-Baums; bei festem δ_e (S8 + Kette) geben die beiden Zweige gleiche
Winkel und entgegengesetztes sin δ_CP.“ S3 präziser: „H427: Kettenbaum = Zustand, den der Fluss von G aus dem reellen Feld vorwärts erreicht
(Lesart ‚Ankunft‘ = Lesart (a) aus H325).“

## Offen und mögliche nächste Schritte
- B2 sitzt im Zweig der θ₁₂-Störung (s_b mit der Lage a = −30° − x/2 aus H261). Ein Grund für den Zweig müsste die Lage a an das Feld oder
  an die Zeitrichtung binden. Das ist der einzige Weg aus diesem Strang, der B2 noch senken könnte.
- H418–H427 sind noch in keiner Companion-Runde (nächste v5-r19).
