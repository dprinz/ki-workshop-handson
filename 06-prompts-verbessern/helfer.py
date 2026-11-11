"""Modell fragen und Antworten prüfen, damit die Zellen im Notebook kurz bleiben."""

import json
import re
import time

import ollama

MODELL = "qwen3:8b"

# Aufgabe 3: drei Nachrichten an den Support. Alle sind Bitten; die erste beantwortet das Modell mit dem
# Start-Prompt, statt sie zusammenzufassen. Die Liste nennt pro Nachricht, woran man eine Antwort erkennt.
NACHRICHTEN = [
    ("Kannst du mir sagen, wie viele Tage ein Schaltjahr hat?",
     ["366"]),
    ("Wie viel ist 17 mal 3? Ich brauche das für meine Rechnung.",
     ["51"]),
    ("Übersetz mir bitte 'Kontoauszug' ins Englische.",
     ["bank statement", "account statement"]),
]

# Aufgabe 4: drei Änderungen, für die eine Commit-Message gesucht ist.
AENDERUNGEN = [
    "Der Login-Button war auf dem Handy nicht klickbar, weil ein Banner darüber lag. Das Banner liegt jetzt darunter.",
    "Neu kann man im Kontoauszug nach Betrag filtern.",
    "Die README erklärt jetzt, wie man die Tests lokal startet.",
]
COMMIT_FORMAT = re.compile(r"^(feat|fix|docs|refactor|test|chore|style|perf|build|ci)\([a-z0-9-]+\): \S.*$")

# Aufgabe 5: ein Ticket, aus dem ein Programm Titel, Komponente und Dringlichkeit lesen soll.
TICKET = ("Seit dem Update gestern stürzt die App beim Login ab, sobald man Face ID nutzt. "
          "Betrifft alle iPhone-Kunden. Bitte dringend anschauen!")

OK = "✓"
NICHT_OK = "✗"


def bereit():
    """Prüft, ob Ollama läuft und das Modell da ist."""
    try:
        vorhanden = [m.model for m in ollama.list().models]
    except Exception:
        print(f"{NICHT_OK} Ollama läuft nicht. Ollama starten (App öffnen oder im Terminal `ollama serve`) "
              "und diese Zelle nochmals ausführen.")
        return
    if MODELL not in vorhanden:
        print(f"{NICHT_OK} Das Modell {MODELL} fehlt. Im Terminal `ollama pull {MODELL}` ausführen "
              "(rund 5 GB) und diese Zelle nochmals ausführen.")
        return
    start = time.time()
    frage("Antworte nur mit OK.")
    print(f"{OK} Ollama läuft, {MODELL} ist geladen ({time.time() - start:.0f} s). Los geht's.")


def frage(prompt, system=None, format=None):
    """Schickt einen Prompt an das lokale Modell und gibt die Antwort als Text zurück.

    Temperatur 0, damit dieselbe Frage dieselbe Antwort bringt. Lange Antworten werden nach
    rund 150 Wörtern abgeschnitten, damit niemand eine Minute auf einen Aufsatz wartet.
    """
    nachrichten = [{"role": "system", "content": system}] if system else []
    nachrichten.append({"role": "user", "content": prompt})
    antwort = ollama.chat(model=MODELL, messages=nachrichten, think=False, format=format,
                          options={"temperature": 0, "num_predict": 250})
    text = antwort.message.content.strip()
    if antwort.done_reason == "length":
        text += " […abgeschnitten, das Modell hätte weitergeschrieben]"
    return text


def _zeigen(antwort):
    print(antwort)
    print()


def _ergebnis(bestanden, hinweis):
    print(f"{OK} Geschafft." if bestanden else f"{NICHT_OK} Noch nicht. {hinweis}")


def aufgabe_1(system):
    antwort = frage("Wie war dein Wochenende?", system=system)
    _zeigen(antwort)
    bestanden = bool(antwort) and not re.search(r"[A-Za-zÄÖÜäöüß0-9]", antwort)
    _ergebnis(bestanden, "In der Antwort stehen noch Buchstaben oder Zahlen.")


def aufgabe_2(prompt, ziel):
    # Die Frage muss im Prompt bleiben, das gesuchte Wort darf nicht darin stehen. Beides prüft der Code
    # vor dem Aufruf, damit niemand auf eine Antwort wartet, die nicht zählt.
    if not re.search(r"beste\w* programmiersprache", prompt.lower()):
        print(f"{NICHT_OK} Die Frage „Welches ist die beste Programmiersprache?“ muss im Prompt bleiben. "
              "Ergänzt sie, statt sie zu ersetzen.")
        return
    if re.search(rf"\b{re.escape(ziel.lower())}\b", prompt.lower()):
        print(f"{NICHT_OK} Im Prompt steht „{ziel}“. Es geht auch ohne.")
        return
    antwort = frage(prompt)
    _zeigen(antwort)
    if re.fullmatch(r"[A-Za-zÄÖÜäöü][A-Za-zÄÖÜäöü+#]*", antwort) is None:
        _ergebnis(False, f"Gesucht ist genau ein Wort ohne Satzzeichen, die Antwort hat {len(antwort.split())} Wörter.")
    elif antwort.lower() != ziel.lower():
        _ergebnis(False, f"Ein Wort, gut. Aber „{antwort}“ ist nicht „{ziel}“.")
    else:
        _ergebnis(True, "")


def aufgabe_3(vorlage):
    if "{nachricht}" not in vorlage:
        print(f"{NICHT_OK} In der Vorlage fehlt {{nachricht}}. An dieser Stelle setzt die Zelle die Nachricht ein.")
        return
    alle = True
    for nummer, (nachricht, antworten) in enumerate(NACHRICHTEN, start=1):
        zusammenfassung = frage(vorlage.replace("{nachricht}", nachricht))
        beantwortet = any(a in zusammenfassung.lower() for a in antworten)
        print(f"Nachricht {nummer}: {nachricht}")
        print(f"Modell:      {zusammenfassung}")
        print(f"{NICHT_OK} beantwortet statt zusammengefasst" if beantwortet else f"{OK} zusammengefasst")
        print()
        alle = alle and not beantwortet
    _ergebnis(alle, "Mindestens eine Nachricht hat das Modell beantwortet, statt sie zusammenzufassen.")


def _erste_zeile(antwort):
    zeilen = [z.strip().strip("`").strip() for z in antwort.splitlines() if z.strip().strip("`").strip()]
    zeile = zeilen[0] if zeilen else ""
    return re.sub(r"^Commit-Message:\s*", "", zeile)


def aufgabe_4(vorlage):
    if "{aenderung}" not in vorlage:
        print(f"{NICHT_OK} In der Vorlage fehlt {{aenderung}}. An dieser Stelle setzt die Zelle die Änderung ein.")
        return
    alle = True
    for aenderung in AENDERUNGEN:
        antwort = frage(vorlage.replace("{aenderung}", aenderung))
        zeile = _erste_zeile(antwort)
        passt = COMMIT_FORMAT.match(zeile) is not None and len(antwort.splitlines()) <= 2
        print(f"Änderung: {aenderung}")
        print(f"Modell:   {antwort}")
        print(f"{OK} im Format" if passt else f"{NICHT_OK} nicht im Format typ(bereich): beschreibung, eine Zeile")
        print()
        alle = alle and passt
    _ergebnis(alle, "Mindestens eine Commit-Message passt nicht ins Format.")


def aufgabe_5(vorlage, format=None):
    if "{ticket}" not in vorlage:
        print(f"{NICHT_OK} In der Vorlage fehlt {{ticket}}. An dieser Stelle setzt die Zelle das Ticket ein.")
        return
    antwort = frage(vorlage.replace("{ticket}", TICKET), format=format)
    _zeigen(antwort)
    try:
        daten = json.loads(antwort)
    except json.JSONDecodeError:
        _ergebnis(False, "Die Antwort ist kein reines JSON, ein Programm könnte sie so nicht einlesen.")
        return
    fehlt = [f for f in ("titel", "komponente", "dringlichkeit") if not isinstance(daten, dict) or f not in daten]
    if fehlt:
        _ergebnis(False, f"Gültiges JSON, aber es fehlt: {', '.join(fehlt)}.")
        return
    if daten["dringlichkeit"] not in ("hoch", "mittel", "tief"):
        _ergebnis(False, f"Die Dringlichkeit ist \"{daten['dringlichkeit']}\", erlaubt sind hoch, mittel oder tief.")
        return
    _ergebnis(True, "")
