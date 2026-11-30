# Relative Lepton-Ausrichtung mit zwei gekoppelten Flavons

30.11.2026. Analytische Erkundung nach Landau_Seesaw.md. Die unabhängigen Familienfelder der früheren Erkundungen k278–k281 motivieren den Aufbau. Hier werden zwei reelle Dubletts mit einer gemeinsamen diskreten Symmetrie untersucht. Die Zielrelation H9 und der Registerwert sind bekannt. Die Kopplung wird angepasst.

## Ein gemeinsames Potential ohne explizite Aufspaltung

Φ=(p,q) ist das neutrale Flavon des letzten Modells. Χ=(a,b) ist ein zweites reelles Flavon für die geladenen Leptonen. Setze s_ν=p²+q², d_ν=p²−q², s_e=a²+b² und d_e=a²−b². Beide Dubletts transformieren gleich unter der Gruppe aus simultanen Achsenspiegelungen und simultanem Achsentausch, der Diedergruppe der Ordnung acht. Das Potential sei

    V = λ_ν(s_ν−f²)² + κ d_ν² + λ_e(s_e−c²)² + η a²b² + g d_ν d_e.

Alle Terme sind unter der gemeinsamen Gruppe invariant. Die lineare Aufspaltung h d_ν aus dem Ein-Flavon-Modell fehlt. Die gemischte Kopplung g d_ν d_e erzeugt sie, wenn das geladene Flavon eine Achse wählt.

Mit A=λ_e−g²/(4κ) und s_e*=λ_e c²/A gilt bis auf eine Konstante exakt

    V = λ_ν(s_ν−f²)² + κ(d_ν+g d_e/(2κ))²
      + A(s_e−s_e*)² + (η+g²/κ)a²b².

Seien λ_ν, κ, A, c² positiv und η+g²/κ > 0. Für |g|s_e* < 2κ f² sind alle Quadrate gleichzeitig null. In einem Repräsentanten der symmetrieverwandten Minima gilt b=0, a²=s_e*, s_ν=f², d_ν=−g s_e*/(2κ). Im geladenen Querkanal beträgt die Hesse-Krümmung 2(η+g²/κ)s_e*. Die übrigen drei Richtungen sind durch die unabhängigen Differentiale von s_ν, d_ν+g d_e/(2κ) und s_e stabilisiert: p,q,a sind dort alle ungleich null, sodass diese Differentiale auf dem (p,q,a)-Unterraum vollen Rang haben. Bei kanonischen kinetischen Termen sind damit alle vier skalaren Massenquadrate am gewählten Minimum positiv.

## Geladener Leptonprojektor und Neutrino-Auslese

Die beiden elektroschwachen Leptondubletts L_i bilden gemeinsam ein Familien-Dublett. Das Higgsfeld ist ein Familiensingulett. Mit J(a,b)=(−b,a) können die geladenen Diracspalten über Dimension-fünf-Terme `bar(L)·Χ H e_R` und `bar(L)·(JΧ) H μ_R` erzeugt werden. Der erste rechte Leptonzustand ist unter der Familiengruppe trivial, der zweite transformiert mit der Determinante. Denn für jede orthogonale Familienmatrix R gilt JR=det(R)RJ. Beide Terme sind elektroschwach invariant.

Die linke Elektronenrichtung folgt damit aus Χ, solange die geladenen Massen nicht entartet sind und die zu Χ gehörende Masse als die leichtere gewählt ist. Der Neutrinokanal aus Landau_Seesaw.md hat in führender Seesaw-Ordnung die Richtung Φ. Der physikalische Überlapp im Modell ist

    x = (Χ·Φ)²/(s_e s_ν) = p²/f² = 1/2 − g s_e*/(4κ f²).

Das zweite Gleichheitszeichen gilt im Repräsentanten Χ=(a,0). Der simultane Achsentausch beider Vektoren ändert den Überlapp nicht. Die beiden Leptonrichtungen folgen damit im Modell aus derselben gekoppelten Vakuumwahl.

Für λ_e=κ=f²=c²=η=1 in gewählten Einheiten liefert g=0,696490018213 den Register-Überlapp x=0,301846513311. A=0,878725413632 und s_e*=1,138011925553. Die frühere Aufspaltung h entspricht jetzt dem Produkt g s_e*=0,792613946755. Die Kopplung g bleibt kalibriert. Die Feldidentifikation Φ ∝ (B,√S), die drei Familien und die genaue Normierung im vollständigen schweren Massenblock bleiben wie in der vorherigen Erkundung offen.

## Stabilität unter weiteren erlaubten Termen

Die gemeinsame diskrete Symmetrie erlaubt auch ε(Χ·Φ)². Am obigen Minimum hat dieser Term die transversale Ableitung 2εapq und erzeugt bei ε ≠ 0 eine Drehung des geladenen Flavons. Die stabile Achsenlösung gilt exakt für das gewählte Potential. Die gemeinsame Symmetrie allein schützt sie nicht gegen alle zulässigen Kopplungen. Im gekoppelten Zahlenbeispiel ist die lokale Antwort d b/dε am ungestörten Punkt ungefähr −0,289761, bei Wahl a,p,q>0. Sie ist der negative transversale Gradient des Zusatzterms pro ε geteilt durch die transversale Hesse-Krümmung. Die übrigen drei Koordinaten können sich ebenfalls verschieben. Am ungestörten Punkt ist der Querblock wegen der geraden b-Abhängigkeit entkoppelt.

## Prüfung

Python berechnet den kalibrierten Punkt und die lokale Querantwort. Wolfram liefert exakt den Nullrest der quadratischen Ergänzung, die transversale Krümmung, das diagonale geladene Massenquadrat, die Kraft des zusätzlichen Terms und den Kalibrierrest. Der abschließende Nullwert ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung in der Rechnung. OP1 und OP4 bleiben offen.
