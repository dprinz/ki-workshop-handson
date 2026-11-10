"""Tests starten und Mutationen automatisch durchprobieren, damit das Notebook den Ablauf zeigt."""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ORDNER = Path(__file__).parent
PARSER = ORDNER / "sse_parser.py"
ROTE_ZEIGEN = 5  # so viele rote Tests zeigt die Testzelle mit Meldung, der Rest wird nur gezählt
ZURUECKNEHMEN = ("in der Parser-Zelle Cmd+Z (Mac) oder Ctrl+Z drücken, bis die Originalzeile wieder dasteht, "
                 "und die Parser-Zelle nochmals ausführen (Shift+Enter).")

# Nummer, was sich ändert, Text im Parser, Ersatz. Dieselben Mutationen wie in der Tabelle im Notebook.
MUTATIONEN = [
    ("1", "\\r\\n nicht mehr umwandeln",
     '(self.puffer + stueck).replace("\\r\\n", "\\n")', "self.puffer + stueck"),
    ("2", "Rest nicht im Puffer behalten",
     "self.puffer = events.pop()", "events.pop()"),
    ("3", "Leerzeichen nach data: nicht entfernen",
     '            if wert.startswith(" "):\n                wert = wert[1:]\n', ""),
    ("4", "Datenzeilen ohne Zeilenumbruch verbinden",
     'return "\\n".join(werte)', 'return "".join(werte)'),
    ("5", "Puffer beim Abschliessen nicht leeren",
     '        self.puffer = ""\n        daten = daten_aus_event(rest)', "        daten = daten_aus_event(rest)"),
    ("6", "Grenze nicht mehr durchsetzen",
     "raise EventZuGross()", "pass"),
    ("7", "nur fertige Events prüfen, den Puffer nicht",
     "for event in events + [self.puffer]:", "for event in events:"),
    ("8", "Zeichen statt Bytes zählen",
     'len(event.encode("utf-8"))', "len(event)"),
]
NUMMERN = [nummer for nummer, *_ in MUTATIONEN]

_bisher = {}  # Fehlernummer -> "gefangen" oder "nicht gefangen", aus den Läufen der Testzelle


def _veraendert(quelle):
    """Nummern der Fehler aus der Tabelle, deren Originalzeile im Parser nicht mehr steht."""
    return [nummer for nummer, _, alt, _ in MUTATIONEN if quelle.count(alt) != 1]


def _stellen(nummern):
    return ("der Stelle von Fehler " if len(nummern) == 1 else "den Stellen von Fehler ") + ", ".join(nummern)


def _originalzeile(nummer):
    alt = next(alt for n, _, alt, _ in MUTATIONEN if n == nummer)
    return alt.strip().splitlines()[0].strip()


def _zustand(quelle):
    veraendert = _veraendert(quelle)
    if not veraendert:
        return "Parser: alle acht Stellen der Tabelle wie im Original."
    return (f"Parser: verändert an {_stellen(veraendert)}. "
            "Vor dem nächsten Versuch zurücknehmen, die Originalzeile steht in der Tabelle.")


def _unittest(ordner, testdateien, ausfuehrlich):
    shutil.rmtree(Path(ordner) / "__pycache__", ignore_errors=True)
    module = [Path(datei).stem for datei in testdateien]
    befehl = [sys.executable, "-B", "-m", "unittest", "-v" if ausfuehrlich else "-q", *module]
    return subprocess.run(befehl, cwd=ordner, capture_output=True, text=True, timeout=60)


def _ergebnis(lauf):
    anzahl = re.search(r"Ran (\d+) test", lauf.stderr)
    if anzahl is None:
        return "Code lässt sich nicht laden"
    tests = f"{anzahl.group(1)} Test" if anzahl.group(1) == "1" else f"{anzahl.group(1)} Tests"
    if lauf.returncode == 0:
        return f"grün ({tests})"
    rot = sum(int(zahl) for zahl in re.findall(r"(?:failures|errors)=(\d+)", lauf.stderr))
    return f"rot ({rot} von {tests})"


def _lauf_zeigen(lauf):
    """Zeigt rote Tests und das Ergebnis. Gibt False zurück, wenn der Code sich nicht laden liess."""
    if "Ran " not in lauf.stderr:
        print("Die Tests sind nicht gestartet, Python kann den Code nicht laden:")
        print(lauf.stderr.strip().splitlines()[-1])
        print("Tipp: Ein Block braucht mindestens eine Zeile. Wer eine Zeile ganz löscht, schreibt pass hin.")
        return False
    if lauf.returncode != 0:
        rote = []  # pro rotem Test: Name, darunter die Fehlermeldung
        for zeile in lauf.stderr.splitlines():
            if zeile.startswith(("FAIL:", "ERROR:")):
                rote.append([zeile.split(" (")[0]])
            elif rote and (zeile.startswith("AssertionError") or "Error:" in zeile and not zeile.startswith(" ")):
                rote[-1].append("    " + zeile)
        for eintrag in rote[:ROTE_ZEIGEN]:
            print("\n".join(eintrag))
        if len(rote) > ROTE_ZEIGEN:
            print(f"… und {len(rote) - ROTE_ZEIGEN} weitere. Alle: helfer.tests_laufen_lassen(ausfuehrlich=True)")
        print()
    print("Ergebnis:", _ergebnis(lauf))
    return True


def parser_testen(fehler=0):
    """Die Testzelle im Notebook: prüft zuerst, ob genau der angegebene Fehler im Parser steckt
    (0 heisst keiner), und lässt dann die 61 Tests in einem eigenen Prozess laufen, damit immer
    die aktuelle sse_parser.py gilt."""
    fehler = str(fehler).strip()
    if fehler != "0" and fehler not in NUMMERN:
        print(f"Bei fehler steht {fehler}. Erlaubt sind 0 (kein Fehler eingebaut) und die Nummern 1 bis 8 aus der Tabelle.")
        return
    quelle = PARSER.read_text(encoding="utf-8")
    veraendert = _veraendert(quelle)
    if fehler == "0" and veraendert:
        print(f"Der Parser ist an {_stellen(veraendert)} verändert, bei fehler steht aber 0.")
        print(f"Tragt die Nummer ein, also fehler = {veraendert[0]}, und führt diese Zelle nochmals aus.")
        print("Oder die Änderung zurücknehmen:", ZURUECKNEHMEN)
        return
    if fehler != "0" and fehler not in veraendert and fehler in _bisher and not veraendert:
        print(f"Fehler {fehler} ist zurückgenommen, der Parser ist wieder wie im Original. "
              "Hier fehler = 0 eintragen und die Zelle nochmals ausführen, dann sind alle 61 Tests wieder grün.")
        return
    if fehler != "0" and fehler not in veraendert:
        print(f"Fehler {fehler} steckt nicht im Parser: In sse_parser.py steht noch die Originalzeile")
        print(f"    {_originalzeile(fehler)}")
        if veraendert:
            print(f"Verändert ist der Parser an {_stellen(veraendert)}. Steht bei fehler die falsche Nummer? "
                  "Sonst diese Stelle zurücknehmen, die Originalzeile steht in der Tabelle.")
        else:
            print("Die Zeile in der Parser-Zelle ändern, wie es die Tabelle sagt, die Parser-Zelle ausführen "
                  "(Shift+Enter), dann diese Zelle nochmals.")
        return
    andere = [nummer for nummer in veraendert if nummer != fehler]
    if fehler != "0" and andere:
        print(f"Fehler {fehler} ist eingebaut, aber der Parser ist auch an {_stellen(andere)} verändert.")
        print("Immer nur einen Fehler auf einmal. Die andere Stelle zurücknehmen, die Originalzeile steht in der Tabelle, "
              "dann die Parser-Zelle ausführen (Shift+Enter) und diese Zelle nochmals.")
        return

    lauf = _unittest(ORDNER, ["test_sse_parser.py"], ausfuehrlich=False)
    if _lauf_zeigen(lauf):
        if fehler == "0":
            print(_zustand(quelle))
        else:
            _bisher[fehler] = "gefangen" if lauf.returncode != 0 else "nicht gefangen"
            print(f"Fehler {fehler}: {_bisher[fehler]}.")
            print("Jetzt zurücknehmen:", ZURUECKNEHMEN, "Dann hier wieder fehler = 0.")
    if _bisher:
        print("\nBisher getestet:", " · ".join(f"Fehler {n} {_bisher[n]}" for n in sorted(_bisher)))


def tests_laufen_lassen(*testdateien, ausfuehrlich=False):
    """Startet unittest in einem eigenen Prozess, damit immer die aktuelle sse_parser.py gilt.
    Gibt True zurück, wenn alle Tests grün sind."""
    lauf = _unittest(ORDNER, testdateien or ["test_sse_parser.py"], ausfuehrlich)
    if ausfuehrlich:
        print(lauf.stderr)
    elif _lauf_zeigen(lauf):
        print(_zustand(PARSER.read_text(encoding="utf-8")))
    return lauf.returncode == 0


def eigene_tests_pruefen(datei="test_grenze.py"):
    """Die Prüfzelle der Bonusaufgaben: Sind die eigenen Tests mit dem Original grün, und fangen sie
    zusammen mit den 61 generierten die Fehler 6, 7 und 8?"""
    if len(re.findall(r"^\s*def test_", (ORDNER / datei).read_text(encoding="utf-8"), re.M)) < 2:
        print(f"In {datei} steht nur der Mustertest. Unter dem Kommentar # Aufgabe 4 in der Zelle darüber einen Test "
              "ergänzen, die Zelle ausführen (Shift+Enter), dann diese Zelle nochmals.")
        return
    veraendert = _veraendert(PARSER.read_text(encoding="utf-8"))
    if veraendert:
        print(f"Der Parser ist noch an {_stellen(veraendert)} verändert. Eure Tests sollen den richtigen Parser prüfen.")
        print("Zurücknehmen:", ZURUECKNEHMEN, "Dann diese Zelle nochmals.")
        return
    print(f"Eure Tests in {datei} mit dem richtigen Parser:")
    if not tests_laufen_lassen(datei):
        print("\nEin eigener Test ist schon mit dem richtigen Parser rot oder lässt sich nicht laden. "
              "Erst wenn alle grün sind, zählt, ob sie bei einem Fehler rot werden.")
        return
    print()
    mutationen_pruefen("test_sse_parser.py", datei, nummern=("6", "7", "8"))


def mutationen_pruefen(*testdateien, nummern=None):
    """Wendet jede Mutation auf die aktuelle sse_parser.py an und lässt die Tests in einer Kopie laufen."""
    testdateien = testdateien or ("test_sse_parser.py",)
    quelle = PARSER.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        for datei in testdateien:
            shutil.copy(ORDNER / datei, tmp)
        (Path(tmp) / "sse_parser.py").write_text(quelle, encoding="utf-8")
        if _unittest(tmp, testdateien, ausfuehrlich=False).returncode != 0:
            if _veraendert(quelle):
                print("Die Tests sind schon ohne Mutation rot.", _zustand(quelle))
            else:
                print("Die Tests sind schon ohne Mutation rot, obwohl die acht Stellen der Tabelle wie im Original sind. "
                      "Schlägt ein eigener Test fehl? helfer.tests_laufen_lassen(...) mit der Testdatei zeigt, welcher.")
            return
        print(f"Tests: {', '.join(testdateien)}")
        if _veraendert(quelle):
            print(_zustand(quelle))
        print()
        for nummer, beschreibung, alt, neu in MUTATIONEN:
            if nummern is not None and nummer not in nummern:
                continue
            if quelle.count(alt) != 1:
                print(f"{nummer}  {beschreibung:<46} Zeile nicht gefunden, Parser zurücksetzen")
                continue
            (Path(tmp) / "sse_parser.py").write_text(quelle.replace(alt, neu), encoding="utf-8")
            lauf = _unittest(tmp, testdateien, ausfuehrlich=False)
            urteil = "nicht gefangen" if lauf.returncode == 0 else "gefangen"
            print(f"{nummer}  {beschreibung:<46} {urteil:<16} {_ergebnis(lauf)}")
