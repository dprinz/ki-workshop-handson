"""Hilfsfunktionen für das Notebook: Tipps prüfen, Ziffern, Kurven und Tabellen zeigen.

Das Notebook soll das Training zeigen, nicht Matplotlib.
"""

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, MultipleLocator, PercentFormatter
from matplotlib_inline.backend_inline import set_matplotlib_formats

set_matplotlib_formats("svg")

GRUEN = "#006D41"
PETROL = "#006374"
GRAU = "#666666"
ROT = "#B3261E"


def tipp_gueltig(*tipps, von=0, bis=100):
    """True, wenn jeder Tipp eine Zahl von `von` bis `bis` ist. Sonst steht da, was einzutragen ist."""
    if any(tipp is None for tipp in tipps):
        print("Noch kein Tipp eingetragen. Oben None durch eure Vermutung ersetzen und die Zelle mit Shift+Enter ausführen.")
        return False
    for tipp in tipps:
        if isinstance(tipp, bool) or not isinstance(tipp, (int, float)) or not von <= tipp <= bis:
            print(f"{tipp!r} geht nicht: eine Zahl von {von} bis {bis}, ohne Anführungszeichen und ohne Prozentzeichen.")
            return False
    return True


def zeige_ziffern(bilder, label, anzahl=12, richtig=None):
    """Bilder mit Label. Mit `richtig` steht über jedem Bild „richtiges → neues Label“, rot, wo es nicht mehr stimmt."""
    _, achsen = plt.subplots(1, anzahl, figsize=(anzahl, 1.3))
    for i, (achse, bild, ziffer) in enumerate(zip(achsen, bilder, label)):
        achse.imshow(bild, cmap="gray_r")
        if richtig is None:
            achse.set_title(int(ziffer), fontsize=11)
        else:
            vorher, jetzt = int(richtig[i]), int(ziffer)
            achse.set_title(f"{vorher} → {jetzt}", fontsize=11, color=GRAU if vorher == jetzt else ROT)
        achse.axis("off")
    plt.show()


def _achse(achse, titel, y):
    achse.set_title(titel, fontsize=11, loc="left")
    achse.set_xlabel("Epoche")
    achse.set_ylabel(y)
    achse.spines[["top", "right"]].set_visible(False)


def zeige_lauf(lauf, titel):
    """Loss links, Accuracy rechts, je für Training und Validierung."""
    _, (links, rechts) = plt.subplots(1, 2, figsize=(11, 3.6))
    epochen = range(1, len(lauf["loss_training"]) + 1)

    links.plot(epochen, lauf["loss_training"], color=GRAU, label="Training")
    links.plot(epochen, lauf["loss_validierung"], color=GRUEN, label="Validierung")
    beste = lauf["beste_epoche"]
    links.axvline(beste, color=ROT, linestyle=":", label=f"Minimum in Epoche {beste}")
    links.legend(frameon=False)
    _achse(links, "Loss", "Loss")

    rechts.plot(epochen, lauf["treffer_training"], color=GRAU, label="Training")
    rechts.plot(epochen, lauf["treffer_validierung"], color=GRUEN, label="Validierung")
    rechts.set_ylim(0, 1.03)
    rechts.legend(frameon=False)
    _achse(rechts, "Accuracy", "richtig erkannt")
    rechts.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))

    plt.suptitle(titel, x=0.07, ha="left", fontsize=13)
    plt.tight_layout()
    plt.show()


def vergleiche_laeufe(laeufe):
    """Loss und Accuracy auf der Validierung, über der Zahl der gesehenen Trainingsbilder.

    So sind Läufe mit 1'000 Bildern und 100 Epochen und mit 10'000 Bildern und 10 Epochen vergleichbar.
    """
    _, (links, rechts) = plt.subplots(1, 2, figsize=(11, 3.6))
    farben = [GRAU, PETROL, "#8A6D3B", GRUEN]
    for (name, lauf), farbe in zip(laeufe.items(), farben):
        gesehen = [lauf["bilder"] * (i + 1) for i in range(len(lauf["loss_validierung"]))]
        links.plot(gesehen, lauf["loss_validierung"], color=farbe, label=name)
        rechts.plot(gesehen, lauf["treffer_validierung"], color=farbe, label=name)
    for achse, titel, y in [(links, "Loss auf der Validierung", "Loss"), (rechts, "Accuracy auf der Validierung", "richtig erkannt")]:
        _achse(achse, titel, y)
        achse.set_xlabel("gesehene Trainingsbilder, Wiederholungen mitgezählt")
        achse.xaxis.set_major_locator(MaxNLocator(4))
        achse.xaxis.set_major_formatter(lambda x, _: f"{x:,.0f}".replace(",", "'"))
    rechts.yaxis.set_major_locator(MultipleLocator(0.05))
    rechts.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    rechts.legend(frameon=False)
    plt.tight_layout()
    plt.show()


def zeige_tabelle(laeufe):
    """Accuracy und Loss auf der Validierung am Ende jedes Laufs."""
    print(f"{'Validierung am Ende':32}{'Accuracy':>10}{'Loss':>8}")
    for name, lauf in laeufe.items():
        print(f"{name:32}{lauf['treffer_validierung'][-1]:>10.1%}{lauf['loss_validierung'][-1]:>8.3f}")

