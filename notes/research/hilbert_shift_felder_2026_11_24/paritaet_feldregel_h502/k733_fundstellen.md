# k733 Fundstellen und Fehlläufe (Test H502)

Suche (grep -E über `notes`, `wiki`, `sources/research/parts`; Stichworte mit Regex, Stand 06.12.2026):
- „J_B“ zusammen mit „Kopien“/„Versatz“ (je ≤ 200 Zeichen Abstand): 40 Dateien. Relevant:
  - `restgruppe_kopien_h391/Ergebnis_H391.md` (Z. 19, 28, 41): Restgruppe der J_B-Quartik auf 𝕊 ist πℤ, Kopiengruppe 2πℤ/3, Schnitt ±1; „Kopien“ dort als Permutationen, keine Aussage zur Wirkung auf Amplituden o_k oder auf den Versatz.
  - `t_null_sektor_transport_h455/Ergebnis_H455.md` (Z. 18) und `Seed_Liste.md` (Z. 171): Kandidat T_d = J_B = L8·C als Sektor-Transport; „J_B unzulässig (nur Hälfte der Familie, ändert t)“. Keine Aussage zur K-Parität der Kopplung.
  - `versatz_brannen_h429/Ergebnis`, `versatz_woerterbuch_h430/Ergebnis`: Der Fluss exp(θG) gibt für das Feld cos(δ − θ_k); die Schreibweise +2πk/3 in H247 ist k ↦ −k (Schreibweise). Gilt hier für die Orientierungskontrolle.
  - `Seed_Liste.md` Z. 16 (Z2-Zeile): „Feldregel wählt keine zweite Zeitumkehr“ (H380), J_B = Frame-Tausch auf dem Kern; nicht auf Kopien-Amplituden angewandt.
  - `gsym_ausschluss_h501/Ergebnis_H501.md` Z. 64: stellt genau diese Frage („Folgt die Parität unter der Zeitumkehr aus der Feldregel …“) als Anschluss.
- „Parität der Kopplung“ / „Paritaet der Kopplung“: keine Fundstelle.
- „K-ungerade“: nur `gsym_ausschluss_h501/Ergebnis_H501.md` (Forderung „K-ungerade bei unberührten Kopien“ = Strom-Gerade, nicht hergeleitet).
- „Zeitumkehr“ zusammen mit „Strom/Ströme“: `zeit_fliessen_h343/Ergebnis` (Strom ⟨Ḟ,GF⟩ unter der Zeitumkehr C ungerade; Feldfluss, nicht Kopplung der Kopien), `reihenfolge_re_stroeme_h447/Vorab_H447.md` (Umkehr der Reihenfolge der Re-Ströme = Zeitumkehr des Re-Flusses G → −G), `Seed_Liste.md` Z. 160/218, `gsym_ausschluss_h501`, Wiki-Seiten (Wiederholungen der genannten).
- Ergebnis: Kein Fund beantwortet die Frage (keine Fundstelle gibt die auf den Amplituden o_k induzierte Abbildung von J_B an). Nicht abgebrochen; Rechnung gemacht.
- Grenze: Stichwortsuche; Aussagen ohne die Suchwörter können übersehen sein.

## Fehlläufe und Korrekturen
- Erster Lauf von K3(i) führte ein frei wählbares Vorzeichen s = ±1 vor A; das vermischte „K gerade/ungerade“ mit dem Vorzeichen. Korrigiert: nur die wörtliche Gleichung (s = +1); die Vorzeichenstruktur steht jetzt in der Erklärzeile (J* = −R_j, e_Z).
- Erste K1-Fassung kannte nur eine Übertragung von J_B auf die Amplituden. Es zeigte sich, dass „θ → −θ − π/2 in der Formel o_k(θ) einsetzen“ (Index k ↦ −k) und „feldweise, k fest“ verschiedene J_K geben (Spiegelung gegen Drehung). Beide Lesarten, mit θ direkt und Brannen δ = θ/2, stehen getrennt (V1s, V1f, V2s, V2f); welche der Bestand meint, ist nicht entschieden.
- Die Ortsoperationen kommen in zwei Fassungen: unsignierte Permutationsmatrizen (Auftrag) und die signierten Ortsgruppen-Elemente aus k732 (`G_s`, in denen die Z01-Spiegel liegen). Mit unsignierten Permutationen erhält der Zirkulant bei Dreierzyklen eine Verschiebung 180° (T hat Vorzeichen); die Z01-Aussagen (Spiegel + R gibt Dimension 3) gelten nur mit der signierten Fassung. Beide Tabellen stehen in `k733_out.txt`.
- Der Aufbau (S, T, C, Z01) wird aus `k732` per exec des Teils vor dem Abschnitt K0 übernommen (Ausgabe unterdrückt), nicht neu geschrieben.
- Wolfram: ein Aufruf, Ausgabe von Hand übertragen (Bruchdarstellung in Zeilenschreibweise); Warnung Symbol::undefined2 (harmlos). Wolfram rechnet die Dimension in der Mathematica-Nullraumbasis, verglichen werden Dimensionen und J_K. Zusatz nur in Wolfram: (g_s, ohne K).
- Python: Lauf 25 s, `k733_err.txt` leer.
