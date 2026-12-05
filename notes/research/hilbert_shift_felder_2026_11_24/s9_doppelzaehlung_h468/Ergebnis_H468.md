# Ergebnis H468 · Ist S9 (Setzung S1 aus H125) nach der Streichung von B2 eine Doppelzählung?

Datum 05.12.2026. Vorab-Notiz `Vorab_H468.md` (Kriterien und Urteilsregel unverändert). Rechnung `k698_s9_h468.py` (Python, Ausgabe `k698_out.txt`), Gegenprobe `k698b_gegenprobe.wl` (Wolfram, 30 Stellen, Ausgabe `k698b_out.txt`). **Kein Urteil festgelegt; Urteilsvorschlag unten.** Seed-Liste, Wiki, Übergabe nicht geändert.

Werkzeugwahl: Python für die Konfiguration (Importe von k659/k658/k525/k684 wie in k661/k679/k688), Wolfram für die unabhängige Neuberechnung (Brannen-Wurzeln, Massenfit der geladenen Leptonen, V = Ue†Un, 60 Stellen Rechengenauigkeit). Qiskit nicht eingesetzt (keine Quantenschaltung). Grenze: Die Gegenprobe prüft die Zahlen der Konfiguration, nicht die Herleitung von (s, sign δ_e) = (−1, −1) aus der Kette (S8-Ablesung, k658); diese ist als Bestand übernommen.

## Befunde

### A (K1): Fundstellen von S9 / H125 / „S1 aus H125“ / „with H125“ / J_CKM

`git grep` über `v5_r18_vorhersage_register_v5_10_0/`, `Seed_Liste.md`, `sources/research/parts/v5-research-layers.tex`, dazu die Ergebnis-Notizen und Skripte H446–H467.

| Fundstelle | Rolle |
|---|---|
| `Seed_Liste.md:43` | Eintrag S9 selbst („S1 aus H125, J_CKM > 0 ⇔ sin δ_PMNS < 0“); einzige Stelle der Liste, die S9 nennt (keine Notiz in S4/S6/S8/S11, keine Zeile in „Änderungen“) |
| `register_v5_10_0.md:39` | Zeile δ_CP: ±77,7°, \|sin δ\| = 0,977 (H176); „sin δ < 0 (H125)“; zusammen ≈ 282°. Wert; Vorzeichen aus H125 |
| `register_v5_10_0.md:40` | Zeile δ_CP, full model: \|δ_CP\| = 101,5°, Vorzeichen nicht festgelegt; „with H125 ≈ 258,5°“; Spalte Voraussetzungen „sign from setting S1 only (H125)“. Wert; Vorzeichen aus S1 |
| `register_v5_10_0.md:20` | Statuszeile „sign of sin δ_CP (B2; rows Full-delta, H125)“: nicht festgelegt, Bit B2 der Seed-Liste. Nur Status (Stand vor der Streichung von B2) |
| `rounds/v5_r18_round.tex:102, 103, 144` | Spiegel der Zeilen :39, :40, :20 |
| `v5-research-layers.tex:4928, 4929, 4970` | Dasselbe als Registertext in v5-r18 |
| `v5-research-layers.tex:1856, 1857, 1885` | Dasselbe in früheren Registertexten der Schichtdatei (Zeile „Full-delta“, „S1 of H125 the only sign statement“) |
| `…tex:1148–1149, 1709–1710, 1804, 1813` | frühere Registerbeschreibungen (Beschreibung: setting S1 of H125 „unchanged; not replaced (H326)“; Liste der Setzungen S1 (H125), V1 (H105)) |
| `…tex:408–409` (H326, k553) | Familienstruktur: mit S1 und J_CKM > 0 gibt H125 sin δ_PMNS < 0 (datierte Vorhersage 24.11.2026, Frist 31.12.2035). Ursprungsform von S9 |
| `…tex:1329, 1344–1345, 1353, 1362` (H325, k552) | Zweiter Anker: sin δ < 0 relativ zur Zeitrichtung; rückwärts mit Stufe A von H125 und S1 folgt J_CKM > 0 (Messung). Rückwärts-Lesung, kein Eingang |
| `…tex:441, 447, 473, 873, 875` (v5-r03.2) | Zwei Stützen in zwei Wörterbüchern; H125 hängt am Dixon-Wörterbuch; Änderungstabelle (Berichtigung „zweite Stütze im selben Bild“) |
| `…tex:1412, 1447–1448` (H326) | Familienerzeuger R_a, Σ; „antilinearer Spiegel gäbe das Relativvorzeichen von H125; das ist die Information von Σ und zählt nicht“ |
| `…tex:59, 389, 843` | Hinweis auf gedruckte Registerkriterien; „H125 bleibt die datierte Vorhersage, nicht angepasst“; Ziel „Vorzeichen δ_CP messbar, nicht gesetzt“ (H343) |
| `…tex:2020` (H347) | Kontrolle „Vorzeichen J_CKM stimmt überein (Chance ½, hängt an S1 von H125)“; nicht rückwärts benutzt |
| `…tex:2050` | Tabellenzeile S9 der Seed-Liste (r06-Abschrift der Liste) |
| `…tex:6148` (v5-r24, H458) | Beschriftung: die Konfiguration (t = 2, ε = −1, s_b = −1) liefert „gespiegeltes δ_CP = 258,49° (das ist der Zweig sin δ < 0 von H125)“. Etikett, kein Eingang (siehe Auffälligkeit 1) |
| v5-r19 bis v5-r25 (Zeilen 5039–6448) | **Nur diese eine Stelle (:6148)**; S9, „S1 aus H125“, „with H125“ und J_CKM kommen sonst nicht vor |
| Ergebnis-Notizen H446–H467 | nur `feld_lesart_t2_h458/Ergebnis_H458.md:17` (dieselbe Stelle); `Vorab_H431.md:45` nennt H125 als Grund „Test nicht blind“ |
| Skripte | `k525_elastizitaeten.py:92` (Zeile „Setzung S1 (H125, sin δ < 0) gegen Spiegelwahl“: mit S1 = 360° − δ_full), `k525c_grafik.py:71` (Beschriftung); `k552_test_h325.py:224–226` (Textausgabe). Kein Skript der Kette k657c–k688 enthält S9/H125/J_CKM |
| außerhalb des Auftrags | `seed_ziel_erkundung/Katalog_Seed_Ziele.md:49, 149, 211–216, 253` (S9: 5 Tests, H341 trägt teilweise, H342 widerlegt, Quarkseite) |

K1 erfüllt (Suche nach den fünf Mustern über den ganzen Geltungsbereich, Rollen getrennt: Wert-Zeilen :39/:40, Statuszeile :20, Ursprung, Rückwärts-Lesung, Etikett).

### B (K2): Z01 ohne S9 (k698, k698b)

Konfiguration: t = 0, Reihenfolge g, a = −30° − x/2 = −31,133807°, s_b = +1, (s, sign δ_e) = S8[c > 0] = (−1, −1) aus der Kette (S6, S8; k658, wie in k661/k676/k679). Eingänge: P0 (β, K, φ, m_e, m_μ, m_τ, λ, a₀). **Keine** Eingabe aus S9/H125/J_CKM.

| Größe | Python (k698) | Wolfram, 30 Stellen (k698b) | Register |
|---|---|---|---|
| sin²θ₁₂ / θ₁₃ / θ₂₃ | 0,3040456 / 0,0217967 / 0,4944876 | 0,304045592979073511755… / 0,021796672609080063562… / 0,494487598688304001480… | 0,30405 / 0,02180 / 0,49449 |
| sin δ_CP | −0,9798876742506664 | −0,979887674250668440267180028070 | −0,97989 |
| δ_CP | 258,489363° | 258,489362801269028355974637046° | ≈ 258,5° |
| J_PMNS | −3,254647·10⁻² | −0,0325464699794037783754350307741 | – |

Rest sin δ_CP: Python gegen Wolfram 2,1·10⁻¹⁵, gegen den ungerundeten k525-Wert (Konvention F, gespiegelt) 0; gegen die gedruckte Registerzahl −0,97989 exakt in den gedruckten fünf Stellen. Rest < 1e-12 erfüllt. Der Partner B2 (s_b = −1, a → 180° − a) hat dieselben drei Winkel (Rest 10⁻⁴⁹), sin δ = +0,97989, δ = 101,51064°, J = +3,25·10⁻² (Wolfram). Der Partner ist unter S6, S8 und H263 nicht erreichbar (H449).

Zwei Konventionen, beide gedruckt: (K) Kette mit S8-Werten (−1, −1): Basis sin δ = −0,980, δ = 258,49° (wie k661/k676/k679, „bezüglich der Zeit-Einheit“); (F) `full_model(P0)` ohne S8-Werte (wie k688/H458-K1): sin δ = +0,980, δ = 101,51° (Register: „\|δ\| = 101,5°, Vorzeichen nicht festgelegt“). K und F sind exakt gespiegelt (δ + δ′ = 360°, sin-Summe 0). **Das Vorzeichen kommt aus der S8-Ablesung der Kette, nicht aus S9.** Die Registerzeile „with H125: ≈ 258,5°“ ist numerisch dieselbe Zahl wie die Kette ohne S9.

Zeile „δ_CP ±77,7° (H176) / sin δ < 0 (H125) / zusammen ≈ 282°“ (Ein-Feld-Form, x = 0,04478): mit (s, sign δ_e) = (−1, −1) angewandt: \|sin δ\| = 0,97708 (Register 0,977), sin δ < 0, δ = 257,71°; bei (+1, +1): +0,97708, 102,29°. Das Vorzeichen sin δ < 0 wird also auch hier ohne S9 geliefert, **aber** (a) diese Form ist nicht Teil der Kette (Richtung angepasst, H176), die S8-Ablesung ist hier angewandt, nicht für sie hergeleitet; (b) die gedruckte Zahl „≈ 282°“ ist 360° − 77,7° (arcsin-Quadrant mit cos δ > 0), der Modellwert ist 257,71° (cos δ < 0). Diese Abweichung besteht mit und ohne S9 (Auffälligkeit 2).

K2 erfüllt für die Zeile „δ_CP, full model“ (Rest < 1e-12, Wolfram exakt auf 30 Stellen), für die Zeile H176 nur für Betrag und Vorzeichen (mit dem Vorbehalt (a)); die Registerzahl „≈ 282°“ ist davon unabhängig keine Modellzahl.

### C (K3, erster Teil): benutzt die Herleitung nach H449 S9?

Nein. Eingaben von k679 (lädt k676 → k661/k658/k659/k525/k552-Definitionen) und k688 (k525, k684): P0, S6-Zeitentwicklung (sign c), S8-Ablesung (s, sign δ_e) aus den Feldern der Kette (`fields_from`, `sigma_of`; k658), H263-Paarung, Prüfgleichung, Lage C1. Weder in den Skripten noch in den Eingabeabschnitten der Ergebnis-Notizen H446–H449 und H458 kommt S9, H125 oder J_CKM als Eingabe vor. Fundstellen nur als Beschriftung: H458 (Zeile 10/17), `k552_test_h325.py:224–226` (Textausgabe), `k525_elastizitaeten.py:92` (dort ist S1 die von Hand gesetzte Spiegelung 360° − δ; die Kette liefert dieselbe Spiegelung ohne Handsetzung). H449 (Ergebnis Z. 28, 53) führt sin δ_CP = −0,980 aus s_b = +1 unter S6, S8, H263 und kennt keinen Bezug auf H125.

Benannte Konventionsstelle (keine S9-Rolle, keine Zahl der Liste): Das Vorzeichen von sin δ_CP gilt relativ zur Zeit-Einheit (sinZ = c · sin δ, (c, δ) ↦ (−c, −δ) ist exakte Symmetrie, H419/H426) und hängt an der Matrixkonvention V = Ue†Un (H405: Zeile 33; H413: Zeile 104). Für den Vergleich mit dem gemessenen δ_CP braucht es diese Konvention; sie steht bereits bei S6/S8 und ist nicht S9.

### D (K3, zweiter Teil): weitere Rollen von S9

- **S11 / CP-Bedingung G = 1 (H413, H414):** G = 1 legt \|sin δ_CP\| = 1 (im Baum) fest, ausdrücklich nicht das Vorzeichen (H414 Ergebnis Z. 41: „Das Vorzeichen von sin δ_CP (Vorzeichen von b) legt G = 1 nicht fest“; H413 Z. 104). Keine Verbindung zu S9.
- **S4 (Lage):** H446: s_b unabhängig von der Lage; H419: nur die gemeinsame Änderung (δ, s) ↦ (−δ, −s) (komplexe Konjugation) wirkt auf das Vorzeichen; kein S9-Bezug. Der Partner B2 ist nach H449 unter S6, S8, H263 unerreichbar.
- **H405 (Hand von G):** das δ_CP-Vorzeichen hängt an Matrixkonvention, Lage und Wörterbuch (S4, S8, H266/H268); K allein ändert es nicht. Kein S9.
- **H406/H413/H419:** S9 nicht genannt.
- **Z-Einträge:** keine Zahl der Liste (Z1–Z7, B4) hängt an S9; B4 (t = 0) bestimmt die Lage a = −31,13°, aber nicht über S9.
- **Katalog_Seed_Ziele.md (S9):** S9 ist „Quarkseite ja“ (H341, H342, H328, H335); „J_CKM > 0 ist gemessene Eingabe“ (H325:103). Auf der Leptonenseite nur das Vorzeichen von δ_CP.
- **H347-Kontrolle (`…tex:2020`):** „Vorzeichen J_CKM stimmt überein, Chance ½, hängt an S1 von H125“: die Kontrolle benutzt S9 als Brücke, nicht als Eingang der Leptonen-Zahlen.

Ergebnis D: S9 hat im Geltungsbereich der Liste (Leptonen, Bosonmassen, Ω_m) keine weitere Rolle als das Vorzeichen von sin δ_CP in den zwei Registerzeilen.

### E (K4): S9 als Beziehung

Aus sin δ_PMNS < 0 (Kette, Basis) folgt mit S9 (J_CKM > 0 ⇔ sin δ_PMNS < 0) J_CKM > 0; PDG: J_CKM = (3,08 +0,15/−0,13)·10⁻⁵ > 0. Vorzeichen stimmt überein. Der Partner (sin δ_PMNS > 0) gäbe J_CKM < 0, gegen die Messung. S9 liefert nur das Vorzeichen, keinen Betrag. Nicht blind (H125 und H325 kannten das Vorzeichen, J_CKM gemessen); zählt nicht für das Urteil.

## Kriterien

| Kriterium | Befund | Erfüllt |
|---|---|---|
| K1 Vollständigkeit der Abzählung | Tabelle A: Register (3 Zeilen + Spiegel), Seed-Liste (1), v5-Schichtdatei (Stellen oben), r19–r25 nur :6148, Skripte/Notizen H446–H467 | ja |
| K2 gleicher Wert ohne S9 (Rest < 1e-12) | Zeile „full model“: sin δ = −0,97989 (2·10⁻¹⁵ Python/Wolfram), δ = 258,4894°; H176-Zeile: Vorzeichen und Betrag ja, „≈ 282°“ ist keine Modellzahl | ja (Vorbehalt H176-Zeile) |
| K3 Herleitung nach H449 ohne S9, keine weitere Rolle | C: keine Eingabe; D: keine weitere Rolle (S11 G = 1 betrifft den Betrag, S4 getrennt) | ja |
| K4 J_CKM > 0 mit S9 | folgt, stimmt mit der Messung; nur Verträglichkeit | ja (zählt nicht) |

## Urteil

**trägt teilweise** (Vorab-Notiz vor der Rechnung, weitgehend nicht blind). K1 und K3 erfüllt: S9 steht im Geltungsbereich der Liste nur an den Register-Zeilen zum Vorzeichen von δ_CP; die Herleitung nach H449 nutzt S9, H125 oder J_CKM an keiner Stelle, und S9 hat keine zweite Rolle (S11 mit G = 1 legt nur den Betrag fest, S4 getrennt). K2 erfüllt für die maßgebliche Zeile „δ_CP, full model“: ohne S9 sin δ_CP = −0,979887674…, δ_CP = 258,4894° (Python gegen Wolfram 2·10⁻¹⁵), gleich dem Wert „mit H125“. Für die ältere Ein-Feld-Zeile (H176) folgt das Vorzeichen ohne S9 nur, wenn man die S8-Ablesung der Kette auf diese Form überträgt, die nicht Teil der Kette ist; das ist eine benannte Lesart aus dem Bestand, keine Zahl der Liste ändert sich. Deshalb nicht „trägt“, sondern „trägt teilweise“: Vorschlag, S9 mit Vermerk zu streichen (6 Zahlen, 1 Bit, 8 Setzungen), Entscheidung beim Autor. Der Urteilsvorschlag „trägt“ wird nicht übernommen, weil die Urteilsregel K2 für jede Zeile aus A verlangt.
K4 (nicht blind, zählt nicht): mit S9 als Brückenaussage folgt J_CKM > 0, gemessen +3,08·10⁻⁵.
Hergeleitet: Vorzeichen von δ_CP im vollen Modell ohne S9 (aus S6, S8, B4, Prüfgleichung, C1). Gesetzt: S6, S8, B4 wie bisher. Nachträglich: Konventionsbefund zum Etikett in H458 (Berichtigung gehört in die nächste Runde), Registerzahl „≈ 282°“ ist arcsin-Quadrant (Modellwert 257,71°).
Seed-Liste: bis zur Entscheidung des Autors **gleich** (6 Zahlen, 1 Bit, 9 Setzungen).

## Urteilsvorschlag

**trägt** (K1–K3 erfüllt). Vorschlag nach der Urteilsregel: S9 aus der Seed-Liste streichen (dann 6 Zahlen, 1 Bit, 8 Setzungen) und als Brückenaussage zur Quarkseite führen („J_CKM > 0 ⇔ sin δ_PMNS < 0“ als Folgerung, nicht als Setzung des Leptonenteils). **Entscheidung beim Autor.** Zu vermerken, falls gestrichen wird:
1. Die Registerzeilen „with H125“ (:39, :40) bleiben als Text, die gedruckten Zahlen stimmen mit der Kette überein; das Register v5.10.0 bleibt unverändert (Hash eingefroren).
2. Die H176-Zeile (arcsin-Quadrant, „≈ 282°“) ist nicht Teil der Kette; ihr Vorzeichen folgt hier nur durch Anwendung der S8-Ablesung. Wer sie streng zählt, kann „trägt teilweise“ erwägen; eine Zahl der Liste ändert sich dadurch nicht.

## Hergeleitet / gesetzt / nachträglich

- **Hergeleitet (aus dem Bestand, ohne S9):** sin δ_CP < 0 und δ_CP = 258,49° der Basis (S6, S8, B4 t = 0, Prüfgleichung, C1; H449); gleiche drei Winkel beim Partner und dessen Unerreichbarkeit (H449); S9 hat keine weitere Rolle im Geltungsbereich (D).
- **Gesetzt / Bestand:** (s, sign δ_e) = (−1, −1) als S8-Ablesung der Kette (übernommen, hier nur angewandt, nicht neu hergeleitet); S6 (c > 0 als kanonische Orientierung, Spiegelung (c, δ) ↦ (−c, −δ) Symmetrie); Matrixkonvention V = Ue†Un; B4 (t = 0).
- **Nachträglich / nicht blind:** H125 und H325 kannten das Vorzeichen; J_CKM > 0 ist gemessen; die Übereinstimmung der Kette mit der Registerzahl 258,5° wurde nicht vor der Rechnung gegen eine unabhängige Vorhersage getestet (nur Verträglichkeit, K4). Der Rest zur Registerzahl ist eine Reproduktion, kein neuer Test.
- **Rückwärts bestimmt:** nichts.

## Seed-Liste-Bilanz

Senkbarer Eintrag: S9. Stand durch diese Notiz: **Zahl unverändert** (6 Zahlen, 1 Bit, 9 Setzungen); die Liste wurde nicht verändert. **Bei Annahme des Vorschlags „trägt“: 6 Zahlen, 1 Bit, 8 Setzungen** (Zahl gesunken um 1: S9 entfällt, weil aus S6, S8 und B4 hergeleitet; kein Umbenennen). Entscheidung und Eintrag in `Seed_Liste.md` beim Autor.

## Auffälligkeiten

1. **H458-Etikett (`…tex:6148`, Ergebnis H458 Z. 10/17):** „(t = 2, ε = −1, s_b = −1) … gespiegeltes δ_CP = 258,49° (das ist der Zweig sin δ < 0 von H125)“ gilt in der Konvention F von k688 (dort ist Z01 = 101,51°). In der Konvention der Kette (S8 (−1, −1); k676/k679) ist dieselbe Konfiguration der **Partner mit sin δ = +0,97989** (`strom_gerade_sa_h446/k676_out.txt:117`: „s_b −1: Partner (sin dCP +0,97989)“). Die H458-Aussage, dass die Rettung von t = 2 den Zweig sin δ < 0 liefert, ist also konventionsabhängig und im Sinne der Kette sin δ > 0; das ist kein S9-Eingang, aber eine Stelle, an der S9/H125 als Etikett benutzt wird und die Konvention F gegen K eine Spiegelung vertauscht. Nicht korrigiert (append-only), Berichtigung gehört in eine neue Runde.
2. Registerzeile :39 „together ≈ 282°“ ist keine Modellzahl (Modell: 257,71°); gilt mit und ohne S9.
3. Registerzeile :20 (Status „not fixed; bit B2“) ist durch die Streichung von B2 überholt, das Register ist aber eingefroren.
4. K3 ist nur so stark wie die Annahme, dass S8 (s, sign δ_e) = (−1, −1) im Bestand hergeleitet ist (H449 und B2-Streichung nehmen das an); H468 prüft sie nicht neu.
