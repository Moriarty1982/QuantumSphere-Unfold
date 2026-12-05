# Ergebnis H457 · Liest S8 im Re-Sektor den Strom oder das Feld (und legt das t, Bit B4, fest)?

Datum 05.12.2026. Vorab: `Vorab_H457.md` (Commit ba2fd1a1, vor der Rechnung, unverändert). Rechnung `k687_strom_feld_h457.py` → `k687_out.txt` (importiert k686, darüber k683/k682/k660 per exec ohne deren Ausgaben); exakte Gegenprobe `k687b_gegenprobe.wl` → `k687b_out.txt` (Wolfram, ein zustandsloser Lauf unter 60 s, keine Wiederholung; kleine Angleichung der Datei an den gelaufenen Code im Kopf der Ausgabe vermerkt).
Python und Wolfram stimmen überein (Im-Zeilen, Im-Auswahl, t-Mengen aller vier Regeln, Zweig + ⇔ einheitlicher Versatz, Ablesungen, schwerste/leichteste Kopie, Spektrum C(x) = C(−x) exakt). Nur in Python: Kommutator-Ströme des Im-Sektors (Wolfram nur die Regel „Phase = −(Summe der beiden anderen)“), Prüfgleichung, Bahn, H264-λ, Z01/TABA.

## Urteil: widerlegt

Nach der Regel der Vorab-Notiz: K1 nicht erfüllt. Die C1-Regel reproduziert den Im-Sektor (−15°, Zweig +), aber die Regel „beide lesen das Feld“ reproduziert ihn ebenso. Der Im-Sektor trennt die beiden nicht, und „Re liest den Strom“ folgt nur aus der Zusatzwahl W1 (das Masse tragende Objekt wird abgelesen). K2 nicht erfüllt: S3 im Wortlaut sieht den Zweig nicht (Spektrum unter x → −x gleich, exakt), Zweig + ist genau der einheitliche Z₃-Versatz, also die Übertragung W2. K3 und K4 nicht erfüllt: unter C1, Rang und Zweig + bleibt t ∈ {0, 2}; eindeutig t = 0 nur mit W4 („Ort 0 trägt die schwerste Kopie“, H422 aus dem Im-Sektor), die dem Satz H263/Z5 nahesteht.
Hinweis an den Autor (Sonderfall nach Wortlaut nicht ausgelöst): Der Bestand schließt die Feld-Lesart nicht aus; Feld mit Zweig + gibt eindeutig t = 2 (Lage +88,87°, kein Z01). Nichts nachjustiert.
Bilanz H453–H457: t = 0 entsteht nur über eine Kette von Übertragungen vom Im- in den Re-Sektor (Objekt W1, Zweig W2, schwerste Kopie auf Ort 0 W4); jede davon ist eine Wahl, zusammen geben sie die Aussage von Z5/H263 zurück. B4 ist damit eine echte Setzung, keine verdeckte Folge des Bestands.
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen).** B4 bleibt.

## Urteilsvorschlag (Regel der Vorab-Notiz): widerlegt

K1 und K2 sind im strengen Sinn nicht erfüllt, K3 und K4 nicht. B4 bleibt. Seed-Liste **gleich (6 Zahlen, 1 Bit, 9 Setzungen)**; `Seed_Liste.md`, Wiki und PRs nicht angefasst. Entscheidung beim Autor. Kein Sonderfall im Wortlaut, aber ein Hinweis (unten): K1 schließt die Feld-Lesart nicht aus, und Feld + Zweig + gibt eindeutig t = 2.
Kern in vier Sätzen:
1. Die C1-Regel („jeder Sektor liest die Ebene, die C1 ihm zuordnet“) **reproduziert den Im-Sektor** (Feld, Kopie 0 bei −15°, x = 225°, Zweig +). Aber „beide Sektoren lesen das Feld“ reproduziert ihn **ebenso**; nur „beide Strom“ und „Im Strom, Re Feld“ scheitern (x = 135°, Zweig −). Der Im-Sektor trennt also nur das Im-Objekt, nicht die C1-Regel von der Feld/Feld-Regel.
2. Was C1 von Feld/Feld trennt, ist allein die Übertragung „das Objekt der S8-Beziehung ist das Masse tragende (Re: Strom)“. Nachträglich gefunden: nur beim Masse tragenden Objekt liegen alle x in {±θ_c} (Im Feld, Re Strom; Im Strom und Re Feld nicht). Das ist ein Kriterium, kein Bestandssatz.
3. S3 im Bestandswortlaut (Baumwerte, gemeinsame Phase φ) sieht den Zweig **nicht** (Spektrum, Beträge, 30 ± φ symmetrisch unter x → −x). Exakt gilt dagegen: Zweig + ⇔ einheitlicher Z3-Versatz b_k − k (36/36 Re, 6/6 Im). „S3 erzwingt Zweig +“ ist also nur mit der Übertragung „S3 verlangt den einheitlichen Z3-Versatz auch im Re-Sektor“ wahr (= H453 Variante Ca, H456 S8b).
4. Unter C1 + Rang + Zweig + bleibt t ∈ {0, 2}; Prüfgleichung, Bahn, H264-λ und S3-Beträge sind in j gleich. Nur eine weitere Übertragung („Ort 0 trägt die schwerste Kopie“, H422 im Im-Sektor) gibt t = 0 eindeutig.

## Befunde (Zahlen)
**A · Regel R_C1 (Im Feld, Re Strom).**
- A0 Im (H430, c > 0, δ_R = +15°): Feld-Phasen der Kopien 345°, 105°, 225°, Ablesung Kopie 0 = −15° (Vorzeichen −); Strom-Phasen (echte Kommutatoren ½[U_{k+1}, U_{k+2}], Betrag-Rest 2·10⁻¹⁷) 30°, 150°, −90°, Ablesung Kopie 0 = +30° (+); entspricht der Regel „Phase = −(Summe der beiden anderen)“. Lösungen x des Spektrums: 15, 105, 135, 225, 255, 345. Auswahl (leichtester Eigenvektor auf F′ + S8a): mit Feld x = 225°, Kopie 2, Zweig + (**reproduziert die bekannte Ablesung**); mit Strom x = 135°, Zweig − (reproduziert nicht).
- A0b (nachträglich, nicht Teil der Vorab-Regel): Spektrum-Mitgliedschaft (alle 6 x ∈ {±θ_c} des Objekts): Im Feld ja, Strom nein; Re (j = 0, 1, 2) Strom ja, Feld nein (Re-Feldphasen −15°, 105°, −135° sind keine x-Phasen).
- A1 Re unter R_C1 (Strom, Rang, s_Re = +1, Reihenfolge g, t = −j mod 3): Ablesung Strom K₀ = +30° (t = 0), −90° (t = 1), +150° (t = 2); Feld W₀ = −15°, −135°, +105°. Auswahl (x; Zweig): t = 0: 150°, +; t = 1: 210°, −; t = 2: 150°, +. Zulässige t: alle Zweige {0, 1, 2}, nur Zweig + {0, 2}; Index (c_F = 2) + Zweig +: {2}; Spiegel s_Re = −1: Zweig + {0, 1}.

**B · Regeln am Im-Sektor** (Re je Regel: Rang; alle Zweige | Zweig +).

| Regel | Im reproduziert? | Re t (alle Zweige) | Re t (Zweig +) |
|---|---|---|---|
| R_C1 (Im Feld, Re Strom) | ja | {0, 1, 2} | {0, 2} |
| R_FF (beide Feld) | **ja** | {0, 1, 2} | {2} |
| R_SS (beide Strom) | nein (135°, Zweig −) | {0, 1, 2} | {0, 2} |
| R_CS (Im Strom, Re Feld) | nein | {0, 1, 2} | {2} |

**C · Zweig und S3.**
- C1 (S3 als Wert/Winkel): Lösungsmengen unter x → −x abgeschlossen an Baum und 30 ± φ (Re) bzw. −15 ± φ (Im); je 3 Zeilen Zweig +, 3 Zeilen Zweig −; Matrix-Spektrum C(x) gegen C(−x): Abweichung 9·10⁻¹⁶ (Wolfram: Differenz der charakteristischen Polynome exakt 0). S3-Wert lässt beide Zweige zu.
- C2 (S3 als Z3-Struktur): Re (s_Re = ±1, Reihenfolge g, 36 Zeilen): Zweig + einheitlich 18, Zweig + nicht einheitlich 0, Zweig − einheitlich 0, Zweig − nicht einheitlich 18; Im 3/0/0/3 (x = 225: b = (1, 2, 0), Versatz (1, 1, 1)). Äquivalenz exakt; Zweig − ist mit der Z3-Lesart unverträglich, mit der Wert-Lesart verträglich.
- C3 (Versatz-Wert): „gleicher Wert wie Im“ (c_F = 2): S8a-Strom + Zweig + → t = 2 (Index-Lesart); die Rang-Zeilen (Zweig +, S8a-Strom) haben Versatz 0 bzw. 2, nie 1: „Rang“ und „Versatz wie Im“ schließen sich unter R_C1 aus.

**D · Zulässige t** (ohne Z01, Datenfenster, s_b): A + C = {0, 2}. Prüfgleichung (Rest 10⁻¹⁵ bei x = 0, 0,118453 bei x = φ), λ-Vorzeichen (H264) +, Bahn (≤ 7·10⁻¹⁶) und die Beträge (0,2247 / 1 / 2,2247) sind für alle j gleich: keine trennt t = 0 von 2. Die Massenordnung am Ort trennt: schwerste Kopie = Kopie 0 nur bei j = 0 (t = 0); leichteste Kopie 1, 0, 2 für j = 0, 1, 2; Kopie-0-Phase 30°/150°/270° (nur j = 0 im Fenster (0°, 60°)). Mit der Übertragung „Ort 0 = schwerste Kopie“ (im Im-Sektor H422 hergeleitet) folgt t = 0 eindeutig; für den Re-Sektor steht dieser Satz nicht im Bestand (nahe dem H263/Z5-Satz j = 0, Gleichwertigkeit nicht geprüft). Einordnung, nicht Auswahl: a(φ) = −31,1338° (t = 0, Z01, s_b = +1), −151,13° (t = 1, s_b = −1), +88,87° (t = 2, kein Z01). Alternativen: Index + Zweig + + Strom: t = 2; R_FF + Rang + Zweig +: t = 2.

**E · Kontrolle:** H456-Tabelle (7 Zeilen: Rang/Index × S8a-Strom/Feld/S8b/S8c, alle Zweige | Zweig +) vollständig reproduziert; Zweig je Klasse (Rang, S8a-Strom): j = 0, 1 Zweig +, j = 2 Zweig −.

## Kriterien
- **K1 nicht erfüllt.** Erfüllt ist der erste Teil: R_C1 reproduziert den Im-Sektor (−15°, 225°, Zweig +). Nicht erfüllt: „die Gegenregeln scheitern am Im-Sektor“ gilt für R_SS und R_CS, nicht für R_FF. Dass der Re-Sektor den Strom liest, folgt nur über die Übertragung „S8a liest das Masse tragende Objekt“; im Im-Sektor fallen „Feld“ und „Masse tragend“ zusammen, der Bestand formuliert S8a nur dort. Das ist eine zusätzliche Wahl (oder das nachträgliche Kriterium A0b).
- **K2 nicht erfüllt (ohne Übertragung).** Exakt: Zweig − ⇔ nicht einheitlicher Versatz (36/36, 6/6). Aber S3 im Wortlaut (Baumwerte, gemeinsames φ, H273/H291/H455) ist zweigblind; der einheitliche Z3-Versatz im Re-Sektor ist H453 Variante Ca bzw. H456 S8b, kein Satz von S3. Mit dieser Übertragung gilt K2.
- **K3 nicht erfüllt.** t ∈ {0, 2} unter A + C; alle drei ohne C. Prüfgleichung, Bahn, H264-λ, S3 trennen nicht.
- **K4 nicht erfüllt.** Kein eindeutiges t unter A + C. Eindeutig t = 0 nur mit der zusätzlichen Übertragung „Ort 0 = schwerste Kopie“.
- **Sonderfall:** formal nicht ausgelöst (K1 ergibt unter der benannten Übertragung den Strom, K1–K3 sind nicht alle erfüllt). Hinweis an den Autor: Der Im-Sektor kann R_FF nicht ausschließen; mit Feld + Zweig + folgt eindeutig t = 2 (Lage +88,87°, kein Z01), ebenso mit Index + Strom + Zweig +. Das ist die schon aus H456 bekannte Spannung zur gemessenen Lage, nicht nachjustiert.

## Hergeleitet, gesetzt, nachträglich, nicht blind
- **Hergeleitet:** R_C1 reproduziert Im; R_SS, R_CS scheitern am Im-Sektor, R_FF nicht; Im-Strom-Phasen 30/150/−90 aus echten Kommutatoren; Zweig + ⇔ einheitlicher Z3-Versatz (exakt); S3-Wert/φ und Spektrum sind zweigblind; Prüfgleichung, λ, Bahn, Beträge sind j-blind; H456-Tabelle.
- **Gesetzt / zusätzliche Wahlen (nicht konkret aus dem Bestand):** (W1) „S8a liest das Masse tragende Objekt“ im Re-Sektor (statt Feld); (W2) „einheitlicher Z3-Versatz“ im Re-Sektor (Zweig +); (W3) Rang-Zählung und „leichteste Re-Generation auf F′“ (aus H456); (W4) nur für t = 0 eindeutig: „Ort 0 = schwerste Kopie“. N2/C1 (Strom als Masse tragende Kopie, aus H453/H452) bleibt wie in H456.
- **Nachträglich gefunden:** Spektrum-Mitgliedschaft A0b; dass R_FF den Im-Sektor ebenso reproduziert; dass „Versatz wie Im“ und Rang sich ausschließen; die Trennung durch die Ortsmassenordnung (D2).
- **Nicht blind:** teilweise. Aus H456 waren Strom + Zweig + {0, 2} und Feld + Zweig + {2} bekannt; neu sind die Im-Strom-Ablesung, die Gegenregeln am Im-Sektor, die S3-Zweigblindheit und die D2-Trennung.
- **Grenzen:** Re-Spektrum 1 + √2 cos θ ist die Übertragung der Im-Formel, nicht an Daten geprüft; „Kommutator-Strom des Im-Sektors“ als Objekt für R_SS/R_CS ist eine Lesart (nur dort gerechnet); S3 „gemeinsamer Versatz“ wurde in zwei Lesarten geprüft (Wert/φ, Z3-Struktur), weitere sind nicht ausgeschlossen.

## Seed-Liste
**Gleich: 6 Zahlen, 1 Bit (B4), 9 Setzungen.** B4 wird nicht gestrichen. Wer t festlegt, tauscht B4 gegen W1 bis W4 (Objekt = Masse tragend, einheitlicher Z3-Versatz im Re-Sektor, Rang-Übertragung, Ort-0-Satz); Umbenennen zählt nicht. Möglichkeiten für t: 3 (C1 + Rang), 2 mit W2, 1 (t = 0) mit W2 + W4. `Seed_Liste.md`, Wiki und PRs nicht angefasst.
