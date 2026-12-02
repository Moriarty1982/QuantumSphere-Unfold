"""H365, Teil C. Festgeschriebene Basis 2; S3 hat Radius 1.

D_a = 2 sigma.J + a, a = 0, 1, 3/2.
m_plus = (k+1)(k+2), m_minus = k(k+1).
Die doppelte Energie 2|D_a| ist ganzzahlig; gleiche Betraege werden
vor der Zaehlung mit konstantem Gewicht zusammengefasst.
"""
from collections import Counter
from math import fsum, sqrt

WINDOW = (0.549074, 0.549784)
HOPF = 1 / sqrt(3)
CUTOFF = 320


def spectrum(a2, first, last, choice):
    weights = Counter()
    for k in range(first, last + 1):
        plus = 2*k + a2
        minus = 2*k + 4 - a2
        if choice == "extremal (+)":
            weights[plus] += 2
        elif choice == "unterer Zweig (2)":
            if k:
                weights[minus] += 2
        elif choice == "volle Vielfachheit":
            weights[plus] += (k+1)*(k+2)
            if k:
                weights[minus] += k*(k+1)
        elif choice == "2 je Betrag":
            weights[plus] = 2
            if k:
                weights[minus] = 2
        else:
            raise ValueError(choice)
    return weights


def solve(weights):
    ground = min(weights)
    if ground == 0:
        return None
    rows = [(energy / ground, weight) for energy, weight in weights.items()]

    def count(gamma):
        return fsum(w * 2**(-gamma * c) for c, w in rows)

    left, right = 1., 16.
    assert count(left) > 1 > count(right)
    for _ in range(60):
        mid = (left + right) / 2
        if count(mid) > 1:
            left = mid
        else:
            right = mid
    gamma = (left + right) / 2
    return gamma, sqrt((gamma-1)/(gamma+1))


def main():
    print("Summe w 2^(-gamma c) = 1; c = |D|/min |D| im angegebenen Traeger.")
    print("Feste Basis 2 laut H365, auch fuer volle Vielfachheit.")
    print("Fenster", WINDOW, "Hopf", f"{HOPF:.10f}")
    print("extremal (+): zwei Extremalgewichte im oberen gekoppelten Zweig.")
    print("unterer Zweig (2): Zusatzdiagnose zur bekannten (2k+1)/3-Leiter.")
    print("2 je Betrag: nur verschiedene Absolutwerte, bei Entartung einmal.")
    print("volle Vielfachheit: jeder Eigenvektor einmal, auch bei gleichem Betrag.")
    for first in (1, 0):
        print(f"\nk >= {first}: " + ("Punktierungsleiter H362" if first else "gesamte S3"))
        for name, a2 in (("D0", 0), ("DK", 2), ("DLC", 3)):
            for choice in ("extremal (+)", "2 je Betrag", "volle Vielfachheit", "unterer Zweig (2)"):
                weights = spectrum(a2, first, CUTOFF, choice)
                answer = solve(weights)
                label = f"{name:3s} | {choice:21s}"
                if answer is None:
                    print(f"{label} | undefiniert: Nullmode, Vielfachheit {weights[0]}")
                    continue
                gamma, beta = answer
                assert max(abs(x-y) for x,y in zip(answer, solve(spectrum(a2, first, CUTOFF//2, choice)))) < 1e-13
                hit = WINDOW[0] <= beta <= WINDOW[1]
                print(f"{label} | min={min(weights)/2:.1f} | gamma={gamma:.10f} | beta={beta:.10f} | Delta_Hopf={beta-HOPF:+.10f} | Treffer={hit}")

    # Isospektrale skalare Kontrolle C = sqrt(-Delta+1) ohne G, mit Gewicht 2.
    control = solve({k+1: 2 for k in range(1, CUTOFF+1)})
    assert abs(control[1]-HOPF) < 1e-14
    print(f"\nKontrolle ohne G: sqrt(-Delta+1), k>=1, Gewicht 2: beta={control[1]:.10f}")
    print("S2, Dirac mit Monopol q=1/2: Nullmode der Multiplizitaet 1.")
    print("Normierung am kleinsten Betrag undefiniert; keine Entfernung der Nullmode.")
    # Fuer alle definierten Faelle gamma>1, c>=k/3 und w(k)<=2(k+1)^2.
    # Ab k=N+1 begrenzt dieser Quotient alle folgenden Quotienten der Majorante.
    n = CUTOFF + 1
    ratio = ((n+2)/(n+1))**2 * 2**(-1/3)
    tail = 2 * (n+1)**2 * 2**(-n/3) / (1-ratio)
    print(f"Gemeinsame obere Schranke des Restes der Zaehlsumme: {tail:.3e}")
    print("Halbierung des Cutoffs von 320 auf 160 aendert kein definiertes Ergebnis um 1e-13.")


if __name__ == "__main__":
    main()
