"""Code an zwei Fassungen von Qwen2.5-Coder schicken und die Antworten lesbar zeigen.

Base Model und Instruct-Modell laufen lokal mit Ollama, beide mit Temperatur 0: Derselbe Text
bringt immer dieselbe Antwort. Grün ist in der Ausgabe, was das Modell geschrieben hat.
"""

import textwrap
import time

import ollama

BASE = "qwen2.5-coder:1.5b-base"
INSTRUCT = "qwen2.5-coder:1.5b-instruct"

OK = "✓"
NICHT_OK = "✗"
GRUEN = "\033[32m"
NORMAL = "\033[0m"

MAX_TOKEN_BASE = 150
MAX_TOKEN_INSTRUCT = 200
MAX_TOKEN_LUECKE = 150

# Fill-in-the-Middle: Die drei Markierungen, die Qwen2.5-Coder im Pretraining gelernt hat.
# Ollama setzt sie selbst, wenn man ihm den Code nach dem Cursor als suffix gibt; die Konstanten
# dienen nur der Anzeige.
CURSOR = "█"
ANFANG = "<|fim_prefix|>"
ENDE = "<|fim_suffix|>"
MITTE = "<|fim_middle|>"
MARKE = "\033[1;35m"



def bereit():
    """Prüft, ob Ollama läuft und beide Modelle da sind, und lädt sie."""
    try:
        vorhanden = [m.model for m in ollama.list().models]
    except Exception:
        print(f"{NICHT_OK} Ollama läuft nicht. Ollama starten (App öffnen oder im Terminal `ollama serve`) "
              "und diese Zelle nochmals ausführen.")
        return
    fehlen = [m for m in (BASE, INSTRUCT) if m not in vorhanden]
    if fehlen:
        befehle = " && ".join(f"ollama pull {m}" for m in fehlen)
        print(f"{NICHT_OK} Es fehlt {' und '.join(fehlen)}. Im Terminal `{befehle}` ausführen "
              "(rund 1 GB pro Modell) und diese Zelle nochmals ausführen.")
        return
    start = time.time()
    ollama.generate(model=BASE, prompt="int x = ", raw=True, options={"num_predict": 1})
    ollama.chat(model=INSTRUCT, messages=[{"role": "user", "content": "OK"}], options={"num_predict": 1})
    print(f"{OK} Ollama läuft, beide Modelle sind geladen ({time.time() - start:.0f} s). Los geht's.")


def base(code):
    """Base Model: Der Code geht so, wie er ist, ans Modell. Es schreibt ihn weiter.

    Eine IDE bricht die Ergänzung ab, sobald die angefangene Methode zu ist. Hier dasselbe: Schluss
    bei der Klammer, die den zuletzt geöffneten Block schliesst. Ohne diesen Schnitt schriebe das
    Base Model die nächste Methode dazu.
    """
    if not code.endswith("\n"):
        code += "\n"
    text, ende = "", "length"
    for teil in ollama.generate(model=BASE, prompt=code, raw=True, stream=True,
                                options={"temperature": 0, "num_predict": MAX_TOKEN_BASE}):
        text += teil.response
        schluss = _methodenende(code, text)
        if schluss is not None:
            text, ende = text[:schluss], "methode"
            break
        if teil.done:
            ende = teil.done_reason
    print(f"Base Model ({BASE}) bekommt euren Code, wie er ist:\n")
    print(code + _gruen(text))
    if ende == "length":
        print(f"[… nach {MAX_TOKEN_BASE} Token abgeschnitten]")
    print()


def instruct(code):
    """Instruct-Modell: Der Code geht als Nachricht eines Nutzers in den Chat, das Modell antwortet."""
    antwort = ollama.chat(model=INSTRUCT, messages=[{"role": "user", "content": code}],
                          options={"temperature": 0, "num_predict": MAX_TOKEN_INSTRUCT})
    print(f"Instruct-Modell ({INSTRUCT}) bekommt euren Code als Nachricht im Chat und antwortet:\n")
    print(_gruen(_umbrechen(antwort.message.content.strip())))
    if antwort.done_reason == "length":
        print(f"[… nach {MAX_TOKEN_INSTRUCT} Token abgeschnitten]")
    print()


def luecke(code):
    """Füllt die Lücke an der Stelle des Cursors █ (Fill-in-the-Middle), wie ein Plugin in der IDE.

    Ollama bekommt den Code vor und nach dem Cursor und setzt ihn mit den drei Markierungen von
    Qwen2.5-Coder zu einem Text zusammen. Die Ausgabe zeigt diesen Text und, was das Base Model an
    der Stelle des Cursors einsetzt.
    """
    teile = _teilen(code)
    if teile is None:
        return
    vor, nach = teile
    antwort = ollama.generate(model=BASE, prompt=vor, suffix=nach,
                              options={"temperature": 0, "num_predict": MAX_TOKEN_LUECKE})
    print("Code im Editor, █ ist der Cursor:\n")
    print(code)
    print("Text, den das Plugin an das Base Model schickt, die drei Markierungen farbig:\n")
    print(_markiert(vor, nach))
    print(f"\nDas Base Model schreibt hinter {MITTE} weiter. Eingesetzt an der Stelle des Cursors:\n")
    print(_einsetzen(vor, antwort.response, nach))
    if antwort.done_reason == "length":
        print(f"[… nach {MAX_TOKEN_LUECKE} Token abgeschnitten]")
    print()


def _teilen(code):
    """Code vor und nach dem Cursor, oder None mit einer Meldung, wenn nicht genau ein Cursor drin ist."""
    if code.count(CURSOR) != 1:
        print(f"{NICHT_OK} Im Code muss genau ein Cursor {CURSOR} stehen, gefunden: {code.count(CURSOR)}.")
        return None
    vor, nach = code.split(CURSOR)
    # Steht der Cursor allein auf seiner Zeile, beginnt die Lücke am Anfang der nächsten Zeile. Mit
    # der leeren Zeile dazwischen füllt das Modell oft nur diese eine Zeile.
    zeile = vor.rsplit("\n", 1)[-1]
    if zeile.strip() == "" and nach.startswith("\n"):
        vor, nach = vor[:len(vor) - len(zeile)], nach[1:]
    return vor, nach


def _markiert(vor, nach):
    return f"{MARKE}{ANFANG}{NORMAL}{vor}{MARKE}{ENDE}{NORMAL}{nach}{MARKE}{MITTE}{NORMAL}"


def _einsetzen(vor, mitte, nach):
    # Beginnt die Lücke am Zeilenanfang, endet sie mit einem Zeilenumbruch; mitten in der Zeile nicht.
    if vor.endswith("\n") and mitte and not mitte.endswith("\n") and nach and not nach.startswith("\n"):
        mitte += "\n"
    return vor + _gruen(mitte) + nach


def _methodenende(code, text):
    """Stelle im erzeugten Text, an der der zuletzt geöffnete Block des Codes zugeht, sonst None.

    Zählt geschweifte Klammern, ohne Strings und Kommentare zu beachten; für angefangene Methoden reicht das.
    """
    tiefe = code.count("{") - code.count("}")
    ziel = tiefe - 1
    for stelle, zeichen in enumerate(text):
        if zeichen == "{":
            tiefe += 1
        elif zeichen == "}":
            tiefe -= 1
            if tiefe == ziel:
                return stelle + 1
    return None


def _gruen(text):
    # Pro Zeile einfärben, damit die Farbe auch nach einem Umbruch in der Ausgabe stimmt.
    return "\n".join(f"{GRUEN}{zeile}{NORMAL}" if zeile else "" for zeile in text.split("\n"))


def _umbrechen(text, breite=100):
    """Lange Sätze umbrechen, Code-Blöcke zwischen ``` so lassen, wie sie sind."""
    zeilen, im_code = [], False
    for zeile in text.split("\n"):
        if zeile.lstrip().startswith("```"):
            im_code = not im_code
        zeilen.append(zeile if im_code or len(zeile) <= breite else textwrap.fill(zeile, breite))
    return "\n".join(zeilen)
