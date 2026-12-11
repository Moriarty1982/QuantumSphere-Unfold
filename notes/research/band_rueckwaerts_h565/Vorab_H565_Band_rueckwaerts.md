# Vorab-Notiz H565 (k834): das Band rückwärts bauen, eine Zahl für alle offenen Probleme

Stand 11.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors: „Versuche das Band so zu bauen, dass es alle offenen
Probleme löst. Ignoriere erstmal, ob OP1 und OP3 wirklich verträglich sind. Finde eine Zahl, die dir das Problem löst.“
Anschluss an H563 (k832, ein Band mit einem Kopf). Nummern gegen main und den offenen PR 924 (H564, k833) geprüft.

## Art des Tests

Rückwärtssuche (AGENTS.md, „Suchrichtung prüfen“). Die Zielwerte sind bekannt, gesucht ist die Bauzahl. Was dabei gefunden
wird, heißt **rückwärts bestimmt** und ist keine Herleitung. Ein Seed-Eintrag fällt dadurch nicht weg.

## Das Band

Eine Spinor-Linie als Spirale mit Naht (H310), Zelle = Ganghöhe der Wand. Einzige stetige Unbekannte:

- **x = Zahl der Zellen je Umlauf** (reell, gesucht in [1, 10]).

Abgeleitet: Rest nach m Umläufen r_m(x) = m·x − nächste ganze Zahl (in Zellen, mit Vorzeichen). Diskrete Bauwahlen, alle
vorab aufgezählt: Winkel je Zelle α ∈ {π, 2π} (Ganghöhe π bzw. Drehung K·ℓ = 2π bei K = 2), Umlaufzahl m ∈ {1, 2, 3, 4},
Zahl der Köpfe 1 oder 3 (gleicher Abstand x/3).

## Ablesungen je Problem (vor der Rechnung festgelegt)

- **A (OP1):** β = 2/x im m_W-Fenster (0,54907; 0,54978), also x ∈ (3,63782; 3,64254). Punkt der Wandkette x = 4 + c = 3,640219.
- **B (OP2, Versatz ½, H270):** der Kopf steht nach m Umläufen eine halbe Zelle neben dem Raster: |r_m(x)| = ½ für ein m ∈ {1, 2, 4}.
- **C (OP3, drei Kopien):** drei Köpfe im Abstand x/3 sehen drei um ein Drittel versetzte Zellphasen: x ≡ ±1 (mod 3).
- **C′ (OP3, Kern bei 45° und Bäume, Z2, S3):** α·|r_1(x)| ∈ {π/4, π/6, π/12}.
- **D (OP4, φ = 0,0395773, Seed Z3):** α·|r_m(x)| = q·φ mit m ∈ {1, 2, 3, 4}, q ∈ {1, 3} (3φ wegen H291).
- **E (OP5):** die Naht fügt ein, also r_1(x) ≠ 0. Kein Zielwert (der Bestand hat keinen Wert für Λ). E ist nur eine Ja-Nein-Bedingung.

Toleranzen: B, C, C′ auf 0,01 Zellen, D auf 1 % von q·φ, A das Fenster.

## Rechnung (k834)

a. Für jede Ablesung alle Lösungen x in [1, 10] exakt aufzählen (C nicht blind: ganze Zahlen, die kein Vielfaches von 3 sind).
b. Kontrollpunkt Wandkette x = 4 + c: alle Ablesungen auswerten (Reste, Abstand zu jedem Zielwert).
c. **Die Zahl im Fenster:** alle x im Fenster A, die B, C, C′ oder D innerhalb der Toleranz erfüllen, mit Liste der erfüllten Ablesungen.
d. **Die Zahl ohne Fenster** (OP1 gegen OP3 ignoriert): das x in [1, 10], das die meisten der vier Zahlen-Probleme (OP1 über A, OP2 über B, OP3 über C oder C′, OP4 über D) zugleich erfüllt. Alle x mit höchster Trefferzahl nennen.
e. Je Problem die Lösung, die 4 + c am nächsten liegt, mit Abstand.
f. Zufallserwartung: 10⁶ gleichverteilte x im Fenster A und 10⁶ in [1, 10], Anteil mit mindestens so vielen erfüllten Ablesungen wie der beste Fund. Dazu die erwartete Zahl exakter D-Lösungen im Fenster (Dichte mal Breite).

Hauptrechnung Python (mpmath/sympy), Gegenprobe Wolfram für a, b, c, e. RAM vor dem Lauf prüfen.

## Urteilsregel

- **trägt:** ein x im Fenster A erfüllt B, (C oder C′) und D, und der Zufallsanteil dafür liegt unter 0,05.
- **trägt teilweise:** ein x im Fenster erfüllt A und mindestens eine weitere Ablesung mit Zufallsanteil unter 0,05, oder ein x in [1, 10] erfüllt mindestens drei der vier Zahlen-Probleme mit Zufallsanteil unter 0,05.
- **widerlegt:** sonst. Auch dann werden die je Problem nötigen Zahlen berichtet.

## Erwartung (vor der Rechnung)

Keine gemeinsame Zahl. Die Dichte der D-Lösungen ist 2·(1+2+3+4)·2·2 = 80 je Einheit, im Fenster der Breite 0,0047 sind also etwa 0,38
exakte D-Lösungen zu erwarten. Ein einzelner D-Treffer im Fenster wäre Zufallsniveau. B hat im Fenster vermutlich keine Lösung
(nächste x = 3,625), C nur bei x = 4.

## Vorwissen geprüft

H309/H310 (Drei-Kopf-Maschine, Spirale mit Naht, Länge je Zelle fehlte), H563 (ein Kopf sieht nur den Nahtwinkel, k fällt heraus,
nur die einfügende Naht wächst), H270/H545 (Versatz ½ in OP2), H291 (φ nur als 3φ in Ladung 3/6), H290/H294 (φ aus keiner Struktur),
Seed-Liste Z1–Z3, S3, B4, H530–H538 (OP5 ohne Wert für Λ). Eine Rückwärtssuche über die Zellenzahl gab es noch nicht.

## Frame und Versatz

Alle Größen sind reine Zahlen in Wandeinheiten (Zellen, Winkel). β ist die Tiefe R → M, φ ist im Materie-Frame gemessen. Es wird
nichts zwischen Frames übersetzt, die Ablesungen selbst sind gesetzte Wörterbuch-Zeilen.

## Gesetzt

Alles am Band: Spirale, Zelle = Ganghöhe, die Ablesungen A bis E, die Toleranzen, der Suchbereich. Seed-Liste: der Test könnte Z1, Z2
und Z3 nur dann senken, wenn die gefundene Zahl nachträglich einen Grund im Bestand bekommt. Für sich senkt er keinen Eintrag.
