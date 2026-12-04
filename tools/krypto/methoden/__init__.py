"""Erweiterungen des Krypto-Werkzeugs. Jede Datei hier ist eine Methode und wird automatisch geladen.

Vertrag (wird von test_krypto_scan.TestErweiterungen für jede Datei geprüft):
  NAME          kurzer Name (wie Dateiname)
  BESCHREIBUNG  ein Satz
  ANLASS        wo/wann die Methode nötig wurde (Thread, Test HNN, Datum)
  statistik(stream) -> float   größer = mehr Struktur; das Nullmodell (Permutationen) prüft sie
  details(stream) -> dict      optional, lesbare Zusatzwerte
  selbsttest() -> (strukturiert, zufall)   zwei Ströme: auf dem ersten muss Perm-p <= 0.01 sein, auf dem zweiten > 0.01
Neue Methoden zusätzlich in METHODEN.md eintragen.
"""
