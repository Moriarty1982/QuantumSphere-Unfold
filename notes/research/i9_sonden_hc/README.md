# I9 – Lichtstrahl und Zwei-Sonden-Auslesung

Lokale Erkundung zur Idee I9 in ../v4_10_0_w1/Zurueckgestellte_Ideen.md. Keine Änderung der Zählregeln. Die Rechnungen sind Modellvergleiche ohne blinde Vorhersage.

Aus dem Repository-Stamm mit Python, NumPy, SciPy, SymPy und Qiskit ausführen, etwa mit `python notes/research/i9_sonden_hc/i9_gram.py`. hc_halo.py liest die H512-Matrizen aus k743b. Die Textdateien protokollieren die Läufe, i9_schutz_kurz.txt gehört zu i9_schutz.py.

- i9_hc_sonden, i9_dephasierung und i9_kohaerent unterscheiden Feldaufteilung, zwei bedingte Zeiger und kohärente Moden.
- i9_singular und i9_korrelation untersuchen eine formale Fortsetzung zu beiden Seiten von t = 0. Die Zeitmittelung des Produkts gegenläufiger, phasengebundener Kontraste ergibt 1/2. Die Produktmessung ist zusätzlich angenommen.
- i9_naht und i9_gram trennen die äußere Naht H349 von einer Randbedingung im Mittelpunkt. Die OP5-Spur bestimmt das projizierte Flächenquadrat nicht. Für die geprüfte HC-Ebene bleibt die Gram-Matrix unter dem gemeinsamen singulären Transport erhalten.

Der effektive Winkel π/8 und die Rapidität (ln 3)/2 setzen die jeweilige Ausleseregel voraus. OP5 bleibt offen.

## Gegenläufiger Transport

i9_transport.py prüft die H512-Basis mit dem HC-Tausch B aus hc_halo.py und dem Vorzeichen C16 aus H604. Für die Abbildung u(t) → S conjugate(u(-t)) muss S beide reellen Matrizen T und D unter Konjugation im Vorzeichen umkehren. Bei D folgt dann wegen der komplexen Konjugation derselbe singuläre Transport. Keine der drei getesteten Abbildungen erfüllt beide Bedingungen. Die Übertragung von C16 auf H512 ist eine Testannahme.

Unabhängige inverse Transporte auf der gleichen Ebene verletzen im Beispiel die Orthogonalität der Spalten. Für ein orthogonales Paar mit D-Plus-Anteilen p und 1−p ergibt der Zusatzansatz ein mittleres Flächenquadrat 1−2p(1−p). Die Identifikation mit Restkohärenz fehlt weiterhin.
