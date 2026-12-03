# OP1 · Lokale Erkundung vom 03.12.2026

Qwen3-Coder 30B wählte M bis k=5 und danach T bis k=3. Der Host ergänzte die feste MML-Vorlage und die Prämisse. Beide READOUT-Belege stimmen bei SHA-512-Prüfung und Replay samt Resultat überein. Die Dateien step1-mma.json und step2-mma.json enthalten vollständige Hashes. Die technische Ausführung hat keine offenen Verpflichtungen. Die Prämisse countrule (17A320DEC3E5257505F1B02C6480E307, reading) bleibt gesetzt. Keine Herleitung von S2 oder Z1.

Ergebnis.md und revision-182159.md sind fehlerhafte Modellausgaben. Auch nach Selbstkritik und gezielter Rückfrage verwarf Qwen den gültigen M-Zeugen. Ein negatives Spurinkrement ist kein Nachweis von Interferenz.

## Fachliche Korrektur

Für k=2j ab 1 durchläuft n=2m die Werte −k, −k+2, …, k. Der M-Beleg gibt f(±1)=1 und f(−2)=f(0)=f(2)=2/3. Setzt man alle anderen Werte null, ergibt sich für jedes ungerade k die Summe 1+1 und für jedes gerade k die Summe 3·2/3. Diese Fortsetzung ist ein analytischer Schritt über den endlichen Beleg hinaus. Bei k=3 liegen beide Beiträge auf ±1, die Extremwerte ±3 tragen null. Auch der scharfe Zeuge mit Wert 1 genau bei |n| in {1,2} funktioniert für alle k. Die Spur erzwingt keine Extremalauswahl.

Für T müsste die Differenz der Spuren bei k=3 und k=1 gleich f(−3)+f(3)=−2 sein. Das verletzt 0≤f≤1. Ausgeschlossen ist diese gemeinsame Achsenfunktion über alle Sektoren. Ein Projektor auf den gesamten j=1/2-Sektor funktioniert mit Zugriff auf j. Die Motivation der unterschiedlichen Regeln bleibt offen.

## Unabhängige Wolfram-Kontrolle

Der erste Teil prüft T exakt, die Tabellen vergleichen den zusätzlichen scharfen M-Zeugen und die sektorabhängige Extremalauswahl für k=1 bis 5. Qiskit ist für diese linearen Spurbedingungen entbehrlich.

```wolfram
{Reduce[a+b==2 && a+b+c+d==0 && 0<=a<=1 && 0<=b<=1 && 0<=c<=1 && 0<=d<=1,{a,b,c,d},Reals],Table[Total[Boole[Abs[#]==1 || Abs[#]==2]& /@ Range[-k,k,2]],{k,1,5}],Table[Total[Boole[Abs[#]==k]& /@ Range[-k,k,2]],{k,1,5}]}
```

```text
Out[1]= {False, {2, 2, 2, 2, 2}, {2, 2, 2, 2, 2}}
```

Lokale Wiederholung aus der Projektwurzel mit `python -X utf8 build/op1-qwen/pilot.py` bei laufendem Ollama. Der Ordner build ist lokal und von Git ausgeschlossen. Kein Training, keine Änderung des Forschungsstands.
