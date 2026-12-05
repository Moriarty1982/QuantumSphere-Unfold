# Vorab H468 · Ist S9 (Setzung S1 aus H125) nach der Streichung von B2 eine Doppelzählung?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k698 (Python), Gegenprobe k698b (Wolfram). Ordner `s9_doppelzaehlung_h468/`.
Auftrag des Autors (Karte nach v5-r25: „Nächsten Seed-Eintrag angehen“).

## Frage
S9 ist die Setzung S1 aus H125: CP in beiden Sektoren aus der Familienstruktur, J_CKM > 0 ⇔ sin δ_PMNS < 0. Im Register war S9 die einzige
Quelle des Vorzeichens von sin δ_CP (Zeilen „δ_CP, full model … with H125: ≈ 258,5°“, H325 Anker E). Seit der Streichung von B2 (Entscheidung
des Autors nach H449) folgt sin δ_CP < 0 (−0,980, δ_CP = 258,5°) aus S6, S8 und B4 mit der Prüfgleichung im Re-Sektor und der Lesart C1,
ohne Quarks. Die Seed-Liste gilt nur für Leptonen, Bosonmassen und Ω_m; Quarks sind ausgenommen.
**Hypothese:** Innerhalb des Geltungsbereichs der Liste braucht keine Zahl S9 mehr. S9 ist dort eine Doppelzählung zu B4 (wie B1 nach H450/H451)
und wird zur Brückenaussage Leptonen ↔ Quarks, die J_CKM > 0 als Folgerung liefert.

## Teile
- A: Alle Zeilen des Registers v5.10.0 (`register_v5_10_0.md`) und alle Einträge der Seed-Liste und der Runden ab v5-r19, die S9, „S1“ (H125) oder „with H125“ nennen, vollständig auflisten.
- B: Für jede Zeile aus A den Wert ohne S9 berechnen (Z01-Konfiguration: S6, S8, B4 t = 0, Prüfgleichung, C1) und mit dem Wert mit S9 vergleichen (Vorzeichen und Betrag von sin δ_CP, δ_CP, J_PMNS).
- C: Prüfen, ob die Herleitung nach H449 S9 an irgendeiner Stelle benutzt (Eingaben der Skripte k679, k688 und der Ergebnis-Notizen H446–H449, H458).
- D: Prüfen, ob S9 eine weitere Rolle hat (Verbindung zu S11 / CP-Bedingung G = 1, zu S4, zu Z-Einträgen).
- E: Mit S9 als Beziehung das Vorzeichen von J_CKM aus sin δ_PMNS < 0 folgern und mit der Messung vergleichen (nicht blind).

## Kriterien
- K1: A ist vollständig (git grep über Register, Seed-Liste, v5-Runden; Fundstellen im Ergebnis).
- K2: Jede Zeile aus A hat ohne S9 denselben Wert (Rest < 1e-12 für sin δ_CP; Wolfram exakt bzw. 30 Stellen).
- K3: Die Herleitung nach H449 benutzt S9 nicht (C), und S9 hat innerhalb der Liste keine weitere Rolle (D).
- K4: Mit S9 folgt J_CKM > 0 (gemessen > 0); nur Verträglichkeit, zählt nicht für das Urteil.

## Urteilsregel
- trägt: K1–K3 erfüllt ⇒ Vorschlag, S9 aus der Seed-Liste zu streichen (6 Zahlen, 1 Bit, 8 Setzungen) und als Brückenaussage zur Quarkseite zu führen; Entscheidung beim Autor.
- trägt teilweise: K1, K2 erfüllt, K3 nur mit einer benannten Rolle von S9, die keine Zahl der Liste ändert ⇒ Streichung nur mit Vermerk vorschlagen.
- widerlegt: eine Zeile im Geltungsbereich braucht S9 (K2 verletzt) oder die Herleitung nach H449 benutzt S9 (K3 verletzt) ⇒ S9 bleibt.
Seed-Eintrag, den der Test senken könnte: S9.

## Vorwissen geprüft
H125 (S1, Anker Quarks), H325 (`delta_cp_vorzeichen_h325/`: sin δ < 0 relativ zur Zeitrichtung, gleiches Vorzeichen wie H125, J_CKM > 0 rückwärts nachträglich),
H446–H449 (`spannung_kappa_h449/` u. a.: Partner nur mit −G oder anderer Zuordnung, sin δ_CP = −0,980), Streichung B2 (PR #712), H453–H459 (Abhängigkeit
von B4/t = 0), H405/H419 (Spiegelung δ ↦ −δ, B2/S9-Seite), H413/H414 (S11 mit CP-Bedingung G = 1), Register v5.10.0 (Zeilen δ_CP, full model),
Katalog_Seed_Ziele.md (S9: H341 trägt teilweise, H342 widerlegt, Quarkseite).

## Blindheit
Weitgehend nicht blind: H325 und H449 zeigen bereits dasselbe Vorzeichen auf beiden Wegen. Neu sind die vollständige Abzählung (K1), die Prüfung,
dass die Herleitung nach H449 S9 nicht implizit nutzt (K3), und die Frage, ob S9 im Geltungsbereich eine zweite Rolle hat.
