"""k914 (Test H639): Bild dazu, was vom Satz zur Zählung der Kopien jetzt in Lean geprüft ist.

Tafel a: je Teil des Satzes der Stand vor H639 (H638) und danach. Tafel b: Zahl der Lean-Aussagen je Teil.
Die Namen der Aussagen stammen aus der Tabelle „Was jetzt in Lean steht“ in
Ergebnis_H639_Kopien_Turm_Lean.md und werden gegen die Gerüstdateien im eigenen Ordner geprüft
(geruest/ ohne Grund.lean, ergaenzung_geruest/). Die Zuordnung der Aussagen zu den Teilen ist die Lesehilfe
der Ergebnis-Notiz (die Vorab-Notiz ordnet nach Dateien); einige Aussagen dienen mehreren Teilen.
Der Stand vor H639 folgt dem Abschnitt „Vorwissen geprüft“ der Vorab-Notiz: Lean prüfte die Stufen 4 bis 6
und zwei Induktionsformeln für alle Stufen. Schreibt k914_abdeckung.png in den eigenen Ordner.
Aufruf: python k914_bild.py
"""
import pathlib
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ORDNER = pathlib.Path(__file__).resolve().parent

BLAU = "#0072B2"
HELLBLAU = "#A9CFE8"
HELLGRAU = "#EEEEEE"
DUNKEL = "#222222"

# (Zeilenname, vorab festgeschrieben, nach der Vorab-Notiz ergänzt)
TEILE = [
    ("Teil 1 Struktur",
     "struktur_allgemein re_mul_imag dirMul_symm dirMul_add dirMul_smul kern_diag kern_polar eins_mul "
     "mul_add_links mul_add_rechts",
     "kern_add_links kern_add_rechts kern_smul_links kern_smul_rechts kreuz_im"),
    ("Teil 2 Richtungsalgebra",
     "dirMul_basis_alle bits_eq_popcount ef_basis_alle p1a_alle p1c_alle dirMul_eq_dagger chi_add chi_smul "
     "chi_mcMul chi_dagger chi_dirMul chiInv_chi chi_chiInv chi_norm chi_stufe4 chi_stufe5 chi_stufe6",
     ""),
    ("Teil 3 Abschluss",
     "InO_eins InO_add InO_smul produkt_form abschluss_wirklich abschluss_komponenten zulaessig_iff "
     "dirMul_selbst_null",
     "teil3"),
    ("Teil 4 Zählung",
     "zaehlsatz kopien_genau mem_loesungen loesungen_length loesungen_nodup gerade_hat_idempotent "
     "idempotent_eindeutig loesung_inj loesung_null_iff wert_inj chi_loesung loesung_gleichung InO_gerade "
     "InO_skal alle_length alle_vollstaendig alle_nodup zaehlung_nach_r anzahlNN_le anzahlNN_null zahlen "
     "aufteilung_stufe6",
     "kopien_nach_r eintrag_kopie kopien_bijektion"),
    ("Teil 5 Typ",
     "loesung_norm okt_kopie okt_kopie_iso okt_kopie_alternativ nicht_alternativ alternativ_iff "
     "iso_gleiches_r iso_nur_gleiches_r okt_alternativ alternativ_okt alternator einb_mul einb_bild einb_inj "
     "el_inj oktonionische_length oktonionische_nodup mem_oktonionische alleNN_length alleNN_nodup "
     "mem_alleNN klassen_existenz zahlen_okt",
     "iso_iff_gleiches_r el_add el_smul einb_add einb_smul okt_teil"),
    ("Teil 6 Produktregel", "produktregel produkt_tupel", "stern_z3"),
    ("Teil 7 Einordnung über G₂", "", ""),
]
RAHMEN = ("voraussetzungen_erfuellbar hauptsatz", "hauptsatz_voll")


def theoreme(dateien):
    namen = []
    for datei in dateien:
        text = datei.read_text(encoding="utf-8")
        text = re.sub(r"/-.*?-/", " ", text, flags=re.S)
        text = re.sub(r"--[^\n]*", "", text)
        namen += re.findall(r"^theorem\s+([^\s({\[:]+)", text, re.M)
    return namen


def pruefe():
    geruest = sorted((ORDNER / "geruest/QSFormal/Kopienturm").glob("*.lean"))
    vorab_datei = theoreme([d for d in geruest if d.name != "Grund.lean"])
    erg_datei = theoreme([ORDNER / "ergaenzung_geruest/QSFormal/Kopienturm/Ergaenzung.lean"])
    vorab = [n for _, v, _ in TEILE for n in v.split()] + RAHMEN[0].split()
    erg = [n for _, _, e in TEILE for n in e.split()] + RAHMEN[1].split()
    assert len(vorab) == len(set(vorab)) == len(vorab_datei) == 84
    assert set(vorab) == set(vorab_datei)
    assert len(erg) == len(set(erg)) == len(erg_datei) == 17
    assert set(erg) == set(erg_datei)


def stil():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10,
        "legend.fontsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 11,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlelocation": "left", "axes.titleweight": "regular",
        "legend.frameon": False, "xtick.direction": "out", "ytick.direction": "out",
        "savefig.dpi": 200, "savefig.bbox": "tight", "figure.dpi": 100,
        "hatch.linewidth": 0.6,
    })


def zeichne():
    pruefe()
    stil()
    fig = plt.figure(figsize=(12.0, 5.0))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.12, 1.0], wspace=0.08,
                          left=0.18, right=0.99, top=0.83, bottom=0.26)
    ax = fig.add_subplot(gs[0, 0])
    bx = fig.add_subplot(gs[0, 1])
    zeilen = range(len(TEILE))

    # ---------- a: Stand je Teil ----------
    zustaende = {
        "A": dict(facecolor=BLAU, edgecolor="white", linewidth=1.5),
        "B": dict(facecolor=HELLBLAU, edgecolor="white", linewidth=1.5),
        "C": dict(facecolor=HELLGRAU, edgecolor="#C4C4C4", linewidth=0, hatch="///"),
    }
    text_std = {"A": "alle Stufen", "B": "Stufen 4 bis 6", "C": "nur geschriebener Beweis"}
    vorher = ["B"] * 5 + ["C"] * 2
    nachher = ["A"] * 6 + ["C"]
    for x, spalte in enumerate((vorher, nachher)):
        for y, z in enumerate(spalte):
            ax.add_patch(plt.Rectangle((x, y - 0.5), 1, 1, **zustaende[z]))
            if z == "C":  # weiße Trennlinien auch um schraffierte Zellen
                ax.add_patch(plt.Rectangle((x, y - 0.5), 1, 1, fill=False, edgecolor="white", linewidth=1.5))
            text = {(0, 0): "Stufen 4 bis 6 *", (0, 4): "Stufen 4 bis 6, teilweise"}.get((x, y), text_std[z])
            kasten = dict(facecolor=HELLGRAU, edgecolor="none", pad=1.5) if z == "C" else None
            ax.text(x + 0.5, y, text, ha="center", va="center", fontsize=10,
                    color="white" if z == "A" else DUNKEL, bbox=kasten)
    ax.set_xlim(0, 2)
    ax.set_ylim(len(TEILE) - 0.5, -0.5)
    ax.set_yticks(list(zeilen))
    ax.set_yticklabels([name for name, _, _ in TEILE])
    ax.set_xticks([0.5, 1.5])
    ax.set_xticklabels(["vor H639 (Stand H638)", "nach H639"])
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", length=0, labelsize=10, pad=3)
    ax.tick_params(axis="y", length=0)
    for rand in ax.spines.values():
        rand.set_visible(False)
    titel_y = 0.955
    fig.text(ax.get_position().x0, titel_y,
             "Teile 1 bis 6 des Satzes sind jetzt\nfür alle Stufen in Lean bewiesen",
             ha="left", va="center", fontsize=11)

    # ---------- b: Zahl der Aussagen ----------
    vorab = [len(v.split()) for _, v, _ in TEILE]
    erg = [len(e.split()) for _, _, e in TEILE]
    n_vorab = sum(vorab) + len(RAHMEN[0].split())
    n_erg = sum(erg) + len(RAHMEN[1].split())
    griff_v = bx.barh(list(zeilen), vorab, 0.66, color=BLAU)
    griff_e = bx.barh(list(zeilen), erg, 0.66, left=vorab, facecolor=HELLBLAU, hatch="///",
                      edgecolor=DUNKEL, linewidth=0.8)
    for balken, e in zip(griff_e, erg):
        balken.set_visible(e > 0)  # sonst bleibt bei 0 ein dunkler Strich
    for y, (v, e) in enumerate(zip(vorab, erg)):
        if v + e == 0:
            text = "nicht Teil des Tests"
        else:
            text = "%d + %d" % (v, e) if e else str(v)
        bx.text(v + e + 0.5, y, text, ha="left", va="center", fontsize=10, color=DUNKEL)
    bx.set_ylim(len(TEILE) - 0.5, -0.5)
    bx.set_yticks([])
    bx.set_xlim(0, 33)
    bx.set_xticks(range(0, 31, 5))
    bx.set_xlabel("Zahl der Lean-Aussagen", loc="left")
    fig.text(bx.get_position().x0, titel_y,
             "%d Lean-Aussagen: %d vorab festgeschrieben,\n%d nach dem Gegenlesen ergänzt"
             % (n_vorab + n_erg, n_vorab, n_erg), ha="left", va="center", fontsize=11)
    fig.legend([griff_v, griff_e], ["vorab festgeschrieben", "nach der Vorab-Notiz ergänzt"],
               loc="upper left", bbox_to_anchor=(bx.get_position().x0, 0.145), ncols=2,
               handlelength=1.6, borderaxespad=0, borderpad=0)
    fig.text(0.02, 0.045,
             "* dazu zwei Induktionsformeln für alle Stufen. Zu den Balken kommen %d + %d Aussagen zum Rahmen "
             "(Körper ℚ(√3), Gesamtaussage). Die Zuordnung zu den Teilen ist eine Lesehilfe.\n"
             "Lean prüft die Beweise. Ob die Aussagen den Satz treffen, haben zwei Modell-Instanzen gegengelesen, "
             "kein Mensch."
             % (len(RAHMEN[0].split()), len(RAHMEN[1].split())),
             ha="left", va="center", fontsize=9, color="#333333", linespacing=1.35)
    return fig


if __name__ == "__main__":
    bild = zeichne()
    ziel = ORDNER / "k914_abdeckung.png"
    bild.savefig(ziel)
    print("geschrieben:", ziel.name)
