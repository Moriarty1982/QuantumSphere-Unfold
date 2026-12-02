# Vorab-Notiz H355 (k583): Woher kommt das Gewicht 2 der Zählregel, und ist es die 2 der Wand (K = 2)?

Stand 02.12.2026, vor der Rechnung. Anlass: Fragen des Autors nach H316 („woher könnte die 2 kommen? die anderen beiden zahlen passten
doch so, oder?“, „kommt die zwei als gewicht evtl. aus der zählregel?“, „ich rede von der zählregel bei beta_sym, einer der zählregeln
die da benutzt wird, multipliziert doch alles mit 2“). Bezug: OP1; r67 (Zählpostulat), H47, H165, H285, H311, H316. Nummern H355, k583
gegen `main`, offene PRs und die offenen Thread-Zweige geprüft (frei).

## Frage
1. Ist das Gewicht 2 je Spin aus H316 der Faktor 2 der Zählregel, und kommt er einmal oder doppelt vor?
2. Gibt es im Bestand eine Bedingung, die genau das Gewicht 2 auszeichnet?
3. Ist diese 2 dieselbe wie K = 2 der Wand (H280, H311)?
4. Variante: zwei Helizitäten bzw. Teilchen plus Antiteilchen je Spin. Welche Zählungen passen?

## Vorwissen geprüft
- **r67.P:** (C1) Im Materie-Frame zählt jeder Spin mit dem Gewicht 2 (die zwei äußersten Zustände m = ±j; U(1)-Zählung nach
  Domagala–Lewandowski und Meissner). (C3) T zählt nur j = ½, ein solcher Durchstoß trägt ein Bit. Beides ist gesetzt.
  Zählregel Σ_{k≥1} 2^(1 − γ_L c_k) = 1 = Σ 2·2^(−γ_L c_k): die 2 vorn ist das Gewicht (C1), die Basis 2 stammt aus dem Bit (C3),
  γ_T = ln 2/(π√3). Antwort auf Frage 1 steht damit fest: Es ist derselbe Faktor; er tritt als Gewicht und als Basis auf, und beide
  Male sind es die zwei Zustände von Spin ½.
- **H47 (k102), v4.9.0-r68:** Gewicht 2j + 1 (Ghosh–Mitra, SU(2)-Zählung) gibt β = 0,604468, außerhalb des Leptonfensters.
- **r67.1 (k245):** Mit glatter Fläche j + ½ und Gewicht 2 ist γ_L = 2, β = 1/√3 (Hopf-Wert) exakt.
- **r67.3 (H165 K-b):** Überlapp-Schließung Σ_j 2 β^{4j} = 2β²/(1 − β²) = 1 genau bei β² = ⅓; Spin j getragen von 2j symmetrisierten
  Qubits mit kohärenten Zuständen. **r67.4 (b):** 1/√3 = j/√(j(j+1)) bei j = ½ (Kegelwinkel), unabhängig vom Gewicht.
- **H165, Sichtung Nr. 31 (H123):** „Gewicht 2 nur bei getrennter Orientierung“ gab 0,543379 (widerlegt).
- **H285 D3:** Die Zählsumme hängt nur an γ_L; eine Größe für K oder für das Gewicht der Routen enthält sie nicht.
- **H311:** Die Zwei in K = 2 stammt aus dem HC-Projektor ½(1 + j) (zwei gleiche Hälften). **H280:** u² = 1 − K²/4.
- **H316:** Variiert wurde g in Gewicht **und** Basis zugleich; D(g) geht bei g₀ = 2,000194 quer durch null.
- Suche unter `notes/research/` nach „Helizität“ zusammen mit „Gewicht 2“ oder „Zählregel“: kein Vorbefund.

## Was vorab feststeht (nicht blind)
- Frage 1 (siehe oben).
- **Teil A von Hand:** Glatte Fläche, Gewicht w im Materie-Frame, T zählt u Zustände bei Spin ½: Σ_k w·u^(−γ(k+1)/2) = 1 ist
  geometrisch und gibt γ = 2 (Hopf-Wert) genau für w = u(u − 1). Zählen M und T Spin ½ gleich (w = u), bleibt nur w = 2.
  Überlapp-Schließung mit Gewicht w: w β²/(1 − β²) = 1 ⇔ β² = 1/(1 + w); Hopf-Wert genau bei w = 2. Die Rechnung prüft das nur nach.
- **Teil D:** Unter den J_z-Eigenzuständen von 2j symmetrisierten Qubits sind genau die zwei äußersten Produktzustände (Lehrbuch).
- Blind sind Teil B (Bezug zu K) und Teil C (Katalog der Zählungen, bis auf die bekannte Zeile 2j + 1).

## Rechnung (k583 Python mit hoher Genauigkeit und Qiskit, k583b Wolfram)
Bezeichnungen wie in H316: Seite 1 = Casimir-Fläche mit Regel des Bestands, β_B = √((γ − 1)/(γ + 1)); Seite 2 = glatte Fläche,
Tiefe artanh(1/γ_s); Wandformel Zahl = tanh(q s)/q für u² = q² > 0, tan(q s)/q für u² = −q² < 0.
- **Teil A (Nachprüfung, exakt):** γ_s(w, u) symbolisch; Bedingung für den Hopf-Wert; Überlapp-Schließung mit Gewicht w.
- **Teil B (Bezug zur Wand, blind):**
  - B1 Wo sitzt die 2? Drei Varianten der Regel mit Parameter w: (V1) Gewicht und Basis w, das ist H316; (V2) nur das Gewicht w, Basis 2;
    (V3) nur die Basis w, Gewicht 2. Je Variante D = β_B − Tiefe bei w = 3/2, 3, 4, die Nullstelle nahe 2 und die Steigung dort.
  - B2 Dieselbe 2 wie K? Setze K = w in der Wand: u² = 1 − w²/4, Tiefe artanh(1/γ_s(w)) aus V1, Zahl N_K(w) nach der Wandformel.
    D_K(w) = β_B(w) − N_K(w) bei w = 3/2, 3, 4, dazu Steigung bei w = 2. Wo die Wandformel keinen Wert zwischen 0 und 1 gibt, zählt der
    Punkt als nicht erfüllt.
- **Teil C (Katalog der Zählungen, blind bis auf Z2):** Gewichte W_k je Spin j = k/2, Einheit „ein Bit“ (Basis 2), wenn nicht anders
  gesagt. Z1: 2 (Bestand; zwei Helizitäten eines masselosen Zustands). Z2: 2j + 1 (massiv). Z3: 4 (zwei Helizitäten, Teilchen und
  Antiteilchen). Z4: 4 mit Basis 4. Z5: 1 (eine Helizität). Z6: halbzahlige Spins massiv (2j + 1), ganzzahlige masselos (2).
  Z7: halbzahlige masselos (2), ganzzahlige massiv (2j + 1). Je Zählung β_B mit Casimir-Fläche, β mit glatter Fläche, Lage zum Fenster
  der W-Masse [0,549074; 0,549784].
- **Teil D (Qiskit, nicht blind):** Für 2j = 1 bis 6 die Verschränkungsentropie eines Qubits in jedem J_z-Eigenzustand des symmetrischen
  Raums; Anzahl der Produktzustände je j.

## Entscheidungskriterien (fest)
- **K1 (zeichnet der Hopf-Wert die 2 aus?):** erfüllt, wenn Teil A exakt bestätigt, dass bei w = u nur w = 2 den Hopf-Wert gibt, auf
  beiden Wegen (glatte Regel und Überlapp-Schließung). Nicht blind.
- **K2 (ist es die 2 der Wand?):** erfüllt, wenn |D_K(w)| ≤ 3,5·10⁻⁴ an allen drei Punkten w = 3/2, 3, 4 gilt (dieselbe Schwelle wie
  in H316). Dann blieben Zählregel und Wand beisammen, wenn man beide Zweien gemeinsam ändert.
- **K3 (Katalog):** erfüllt, wenn von Z1 bis Z7 nur Z1 im Fenster der W-Masse liegt.
- **Urteil:** *trägt*, wenn K2 erfüllt ist. *Trägt teilweise*, wenn K2 nicht erfüllt ist, aber K1 und K3: Dann ist die 2 ausgezeichnet
  und im glatten Paket aus dem Hopf-Wert ableitbar, aber nicht als die 2 der Wand erkannt. *Widerlegt*, wenn weder K2 noch K3 erfüllt ist.
- **Was nicht zählt:** andere Zuordnungen von w zu K als K = w; weitere Zählungen außerhalb des Katalogs; Abgleich mit φ oder Messwerten
  außer dem festen Fenster.

## Erwartung (vor der Rechnung)
Trägt teilweise. K1 erfüllt (steht fest). K2 nicht erfüllt: Die Wand mit K ≠ 2 dürfte um 0,1 oder mehr neben der Zählregel liegen.
K3 erfüllt: Die anderen Zählungen liegen weit außerhalb. In B1 erwarte ich, dass die Nullstelle in jeder der drei Varianten nahe 2
liegt, mit verschiedenen Steigungen.

## Grenzen
K1 leitet die 2 nur im Paket „glatte Fläche“ her und setzt den Hopf-Wert und „M und T zählen Spin ½ gleich“ voraus. Das Register benutzt
die Casimir-Fläche; dort bliebe C1 ein Postulat, das nur durch das Fenster gestützt wird (nachträglich). Die Lesart „Gewicht 2 = zwei
Helizitäten eines masselosen Zustands“ ist eine Deutung und keine Herleitung.

## Folge
Unabhängig vom Ausgang: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread. Kurzfassung und Wiki
bekommen einen Absatz.
