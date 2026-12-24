# Der Companion aus Sicht der Kryptologie (Einordnung, 24.12.2026)

Auftrag des Autors (Thread „Companion aus Sicht eines Kryptologen lesen“): genauer nachsehen, was das Paper wirklich
macht, wenn man es als Kryptologe liest. **Einordnung, kein Test:** keine H-Nummer, keine Vorab-Notiz, keine Rechnung,
Seed-Liste und Register unverändert. Keine Angriffe entwickelt, keine Verfahren geprüft oder gebrochen.

## Kurzantwort
1. Die Krypto-Schicht des Companion (Teil 19, `tools/krypto/`, Skills `crypto-pattern-scan`, `chance-look-elsewhere`,
   `persistence-analysis`) besteht aus **klassischen Verfahren der statistischen Kryptanalyse und der Signalanalyse**
   (Kasiski 1863, Friedman 1922, Fisher 1929, Wiener–Chintschin, Markov-Ketten, Turing–Welchman-Bombe 1940). Sie werden
   **als Mustersuche auf Folgen aus den eigenen Rechnungen** angewandt (Residuen, Vorzeichen, Persistenz-Symbole), nicht auf
   Chiffretexte. Das ist sauber gebaut (Nullmodelle, Look-elsewhere, Bonferroni), aber methodisch Lehrbuchstoff.
2. **Für die Sicherheit moderner Kryptografie hat das keine Bedeutung.** Diese Tests unterscheiden Zufall von einfacher
   Struktur (Periode, Häufigkeit, kurze Korrelation). Moderne Chiffren (AES, ChaCha20) und kryptografische Zufallsgeneratoren
   sind so gebaut, dass sie genau solche Tests bestehen; Batterien wie NIST SP 800-22 enthalten dieselben Tests seit 2001
   als Mindestanforderung.
3. Die Sätze der letzten Runden (Cayley-Dickson-Turm, Zählung der Kopien, Sorten, Automorphismen, Morenos Satz; H637–H644)
   sind **Strukturaussagen über endlichdimensionale reelle Algebren**. Sie berühren keines der harten Probleme, auf denen
   heutige Verfahren beruhen (Faktorisierung, diskreter Logarithmus, Gitterprobleme, Isogenien, Codes, Hashfunktionen).
4. **Kein sicherheitsrelevanter Befund.** Verantwortliche Offenlegung ist nicht nötig. Eine Nebenbemerkung zur eigenen
   Buchführung (MD5) steht am Ende.

## 1. Was die Verfahren fachlich tun

| Verfahren im Repo | Klassisches Vorbild | Was es misst | Im Repo angewandt auf |
|---|---|---|---|
| `freq` (Häufigkeit, IC, Entropie, χ²) | Frequenzanalyse (al-Kindī, 9. Jh.); Koinzidenzindex (Friedman 1922) | ungleiche Symbolhäufigkeiten | Symbolströme aus Residuen |
| `kasiski` | Kasiski 1863 (Vigenère) | Abstände wiederholter Blöcke, gemeinsame Teiler | Persistenz-Strom Σ_pers (`def:kasiski-persistence-scan`) |
| `friedman` | Friedman, *The Index of Coincidence* (1922) | Periode über Spalten-IC | Beispielstrom k419 (Periode 7), r71 |
| `spektrum` | Periodogramm, Fisher-g (1929), Wiener–Chintschin | Periode als Spektralspitze | reelle Feldsignale |
| `markov` | Markov-Ketten, Übergangsentropie | Information in Übergängen | Hash-Fenster (`def:markov-persistence-surface`) |
| `vernam` (Muster je Spalte, lineare Komplexität) | Vernam/Stromchiffren; Berlekamp–Massey | kürzester linearer Erzeuger | „verborgener Erzeuger“ (`def:vernam-like-…`) |
| `laeufe` | Wald–Wolfowitz-Lauftest (1940) | Klumpen oder Wechsel | Erweiterungspunkt |
| `bombe_sieb` | Turing–Welchman-Bombe (Ausschluss durch Widerspruch) | Streichen unverträglicher Kandidaten | Perioden-Menü, Kompensator-Menüs (Teile 12, 15) |
| Umkehrwalze | Enigma-Reflektor (fixpunktfreie Involution) | Name für eine antilineare Involution | Zeitumkehr C, J_B (Forschungsstand, Abschnitt „Mehrere Umkehrwalzen“) |
| `chance` | Poisson-Binomial, Look-elsewhere | Versuchsfaktor | k235, Zufallschecks |

Zwei Dinge zeigen, wie das gemeint ist, und der Companion sagt beides selbst:
- `rem:how-to-read-the-vernam-like-heuristic`: „This is not an identity claim with literal cryptographic stream ciphers.
  It is a search heuristic.“ Die Kryptologie liefert hier **Vokabular und Werkzeugkasten** für eine Frage der
  Datenanalyse: Steckt in einer Folge aus der eigenen Rechnung eine Wiederholung, die einen verborgenen Erzeuger verrät?
- `prop:conservative-monte-carlo-qam-probe-rule` und `thm:first-crypto-guided-persistence-scan-theorem`: Die Schicht ist
  „subordinate“; ein Befund bestimmt höchstens die Reihenfolge der nächsten Prüfung. Der „Satz“ dazu ist eine
  Zulässigkeitsregel für Werkzeuge, kein mathematischer Satz über Chiffren.

Was davon **eigene Arbeit** ist und gut gemacht: die Nullmodelle (Permutation, Markov) mit globalem p über alle
geprüften Perioden, Bonferroni über alle Erweiterungen, der Selbsttest jeder neuen Methode gegen Zufall in der CI, die
Wolfram-Gegenprobe, und der ehrliche Vergleich Friedman gegen Kasiski (`tools/krypto/vergleich/`, Vorab-Urteil
„gemischt“, Fehlalarm des Spektrums bei rotem Rauschen 58–92 % ohne Markov-Nullmodell). Der Wiener–Chintschin-Beweis in
`METHODEN.md` ist korrekt und zeigt, dass Friedman-Koinzidenz und Periodogramm Fourier-Paare derselben Größe C(d) sind;
das ist bekannt (auch der DFT-Test in NIST SP 800-22 beruht darauf), aber sauber hergeleitet.

## 2. Warum das für moderne Kryptografie nichts bedeutet
- **Was diese Tests können:** Sie erkennen Chiffren und Generatoren mit kurzer Periode oder ungleicher Verteilung
  (Vigenère, schlecht gebaute Zufallsgeneratoren). Damit endete ihre Rolle in der Kryptanalyse im Wesentlichen mit den
  Rotormaschinen.
- **Was moderne Verfahren verlangen:** Ununterscheidbarkeit von Zufall für jeden effizienten Angreifer, nicht nur für
  diese festen Statistiken. AES und ChaCha20 haben keine erkennbare Periode, keine Häufigkeitsschiefe und keine kurze
  lineare Komplexität; Lauftest, Spektraltest und lineare Komplexität stehen als Pflichttests in NIST SP 800-22 und werden
  standardmäßig bestanden. Ein positiver Treffer dieser Werkzeuge auf einem modernen Chiffrat wäre fast sicher ein
  Fehler im Test, nicht in der Chiffre.
- **Was die moderne Sicherheit trägt:** Rechenaufwand für bestimmte Probleme. Klassisch Faktorisierung (RSA) und
  diskreter Logarithmus in Gruppen und auf elliptischen Kurven (DH, ECDSA, Ed25519); nach Quanten Gitterprobleme
  (ML-KEM, FIPS 203; ML-DSA, FIPS 204; beide August 2024), Hashfunktionen (SLH-DSA, FIPS 205), Codes (HQC, 2025 von NIST
  ausgewählt) und Isogenien (SIDH 2022 von Castryck und Decru gebrochen; CSIDH und SQIsign stehen noch). Keine dieser
  Annahmen wird durch Musterstatistik auf Folgen berührt.
- Die Notiz k398 und der Eintrag im Wiki (Offene Probleme, H191) halten bereits fest, dass das „Primzahl-Rauschen“ der
  Maschine sich wie Zufallsrauschen gleicher Streuung verhält und dass weder dort noch in den KI-Arbeiten zur
  Riemann-Vermutung eine Folge für RSA oder ElGamal liegt. Das bleibt richtig.

## 3. Die Turm-Sätze (H637–H644) und die harten Probleme
Was bewiesen ist (Companion v5-r154 bis v5-r161, Lean unter `formal/QSFormal/Kopienturm/` und `Turmsaetze/`):
- Die Kopien von 𝕆 auf Stufe HS(n) entsprechen den Idempotenten einer multikomplexen Richtungsalgebra, Zahl 4^R − 1 mit
  R = 2^(n−4) (3, 15, 255, 65 535).
- Aut(A_m) ≅ Aut(𝕆) × S₃^(m−3) für m ≥ 4 (bekannt: Brown 1967, Eakin und Sathaye 1990); Sorten über das Lemma von
  Burnside (1, 2, 7, 111, 561 431); Morenos Satz 3.3 über alternative Elemente.

Bezug zur Kryptografie, ehrlich gemessen:
- **Kein Rechenproblem.** Die Sätze klassifizieren und zählen. Sie geben keine Einwegfunktion, keine Falltür und keine
  Problemklasse, deren Schwierigkeit man messen könnte. Die Gruppen sind endlich und klein (Ordnung 6^k) bzw. die kompakte
  Lie-Gruppe G₂; der Satz macht sie gerade *explizit*, das Gegenteil einer verborgenen Struktur.
- **Kein Bezug zu Faktorisierung oder diskretem Logarithmus:** Es kommen keine ganzen Zahlen modulo N, keine endlichen
  Körper großer Ordnung und keine elliptischen Kurven vor. Die Sätze gelten über jedem formal reellen Körper der
  Charakteristik 0 (in Lean so formuliert); kryptografisch interessante Algebra lebt über endlichen Ringen und Körpern.
- **Kein Bezug zu Gittern oder Isogenien:** Es gibt keinen Gitterbegriff, keine Norm-Kurzvektorfrage, keine Kurven und
  keine Isogeniegraphen.
- **Nächster Literaturkontakt:** Es gibt Vorschläge, NTRU über nichtkommutativen oder nichtassoziativen Algebren zu bauen,
  etwa OTRU über den Oktonionen (Malekian, Zakerolhosseini, Mashatan, IACR ePrint 2009) oder QTRU über den
  Quaternionen. Ihre Sicherheit läuft auf Gitterprobleme zurück, nicht auf die Struktur der Algebra; solche Varianten sind
  Randthemen und nicht standardisiert. Die Sätze des Companion über Kopien und Automorphismen sagen über diese Verfahren
  nichts. Ein Brückenschlag wäre eine neue Forschungsfrage, keine Folgerung aus dem Bestand.
- **Wo die Arbeit methodisch der Kryptografie nahe ist:** in der Formalisierung (Lean, nur Kernel-Axiome, CI-geprüft).
  Formale Verifikation ist in der Kryptografie wichtig (verifizierte Implementierungen, Beweise von Protokollen), aber
  das ist eine Gemeinsamkeit der Arbeitsweise, kein inhaltlicher Bezug.

## 4. Ergebnis
- Aus Sicht eines Kryptologen ist die Krypto-Schicht eine **Analogie mit echter Methodik**: klassische Kryptanalyse als
  Werkzeug zur Mustersuche in Physik- und Rechenfolgen, diszipliniert durch Nullmodelle. Der Companion sagt das selbst.
- **Keine Relevanz für die Sicherheit moderner Kryptografie**, weder durch die Werkzeuge noch durch die Turm-Sätze.
  Es zeichnet sich kein sicherheitsrelevanter Befund ab; eine verantwortliche Offenlegung ist daher nicht angezeigt.
- Nebenbemerkung zur eigenen Buchführung, ohne Sicherheitsfolge für Dritte: Die QAM-Aussagen-Hashes
  (`qam/tools/qamhash.py`, `qam/recipes/prediction_register.py`, `qam/lang/qamexport.py`) nutzen MD5. Gegen zufällige
  Änderungen genügt das; gegen absichtliche Fälschung ist MD5 seit Langem nicht mehr kollisionsfest. Die Siegel von
  Secure Boot (`qam/boot/secure_boot.py`) nutzen SHA-256, MML 2 nutzt SHA-512; die Garantie „eingefroren“ der Register
  hängt also an der MD5-Stelle nur, soweit dort niemand absichtlich Kollisionen baut. Ein Umstieg wäre eine eigene
  Entscheidung des Autors (Hashes veröffentlichter Register sind eingefroren und bleiben).

## Quellen
- Repo: `sources/research/parts/v470/19_local_op_entry.tex` (Teil 19, Krypto-Kette), `…/24_computational_specification.tex`
  (`prop:conservative-monte-carlo-qam-probe-rule`), `…/12_structural_core.tex` und `…/15_hc_repair_and_transport.tex`
  (Bombe), `tools/krypto/METHODEN.md`, `tools/krypto/vergleich/README.md`, `notes/research/v4_10_0_r71_friedman_koinzidenz/`,
  `qam/editions/v5_expanded_masses.tex` (Umkehrwalze), Notizen zu H637–H644.
- NIST SP 800-22 Rev. 1a, *A Statistical Test Suite for Random and Pseudorandom Number Generators*:
  https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-22r1a.pdf
- NIST, erste drei PQC-Standards FIPS 203/204/205 (August 2024):
  https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
- NIST PQC-Projekt (HQC-Auswahl 2025): https://csrc.nist.gov/Projects/post-quantum-cryptography
- Malekian, Zakerolhosseini, Mashatan, *OTRU: A non-associative and high speed public key cryptosystem*, IACR ePrint 2009
  (Nachweis: https://sugaku.net/oa/W2121554246; ePrint-Seite aus dem Container nicht erreichbar, Nummer nicht geprüft)
- Castryck, Decru, *An efficient key recovery attack on SIDH*, IACR ePrint 2022/975: https://eprint.iacr.org/2022/975
- Brown 1967, Eakin und Sathaye 1990, Moreno 2004: wie in den Notizen zu H640–H642 zitiert.

Modell: Claude Opus 5.5 (claude-opus-5-5), Claude Code im Cloud-Container, Denktiefe nicht dokumentiert.
