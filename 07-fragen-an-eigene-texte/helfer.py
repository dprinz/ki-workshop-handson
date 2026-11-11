"""Suche und Antwort für das Notebook „Fragen an eigene Texte“.

Die Rechnung hinter der Suche steht hier, damit das Notebook nur zeigt, was gefunden wurde und was
das Modell antwortet. Vorbild ist das Ollama-Tutorial zu Embedding-Modellen: Texte einbetten, zur
Frage die ähnlichsten Texte suchen, das Sprachmodell mit diesen Texten antworten lassen.
"""

import textwrap

import numpy as np
import ollama

EMBEDDING = "qwen3-embedding:0.6b"
SPRACHMODELL = "qwen3:8b"

# Qwen3-Embedding sucht besser, wenn die Frage eine kurze Anweisung vorangestellt bekommt
# (Modellkarte von Qwen3-Embedding, Anweisung auf Englisch empfohlen). Die Texte bekommen keine.
ANWEISUNG = "Instruct: Given a question, retrieve the passage that answers it\nQuery: "

BREITE = 100
ANZAHL = 3  # so viele Texte findet die Suche und bekommt das Modell


class NichtBereit(Exception):
    """Ollama oder ein Modell fehlt; die Meldung darüber sagt, was zu tun ist."""


def bereit():
    """Prüft, ob Ollama läuft und beide Modelle da sind. Sonst Meldung und Abbruch, damit nicht jede
    weitere Zelle mit einem eigenen Fehler stehen bleibt."""
    try:
        vorhanden = {m.model for m in ollama.list().models}
    except Exception:
        print("✗ Ollama antwortet nicht. Die Ollama-App starten (oder im Terminal: ollama serve) "
              "und diese Zelle nochmals ausführen.")
        raise NichtBereit("Ollama läuft nicht, siehe Meldung oben.") from None
    fehlt = [m for m in (EMBEDDING, SPRACHMODELL) if m not in vorhanden]
    if fehlt:
        for m in fehlt:
            print(f"✗ Modell fehlt. Im Terminal: ollama pull {m}")
        print("Danach diese Zelle nochmals ausführen.")
        raise NichtBereit("Modell fehlt, siehe Meldung oben.")
    print(f"✓ Ollama läuft, {EMBEDDING} und {SPRACHMODELL} sind da.")


def _einbetten(texte):
    vektoren = np.array(ollama.embed(model=EMBEDDING, input=texte).embeddings)
    return vektoren / np.linalg.norm(vektoren, axis=1, keepdims=True)


class Suche:
    """Bettet die Texte einmal ein und findet zu einer Frage die Texte, die ihr inhaltlich am nächsten sind."""

    def __init__(self, texte):
        self.texte = list(texte)
        self._vektoren = _einbetten(self.texte)
        print(f"✓ {len(self.texte)} Texte eingebettet.")

    def eigener_text(self, text):
        """Euren Text in die Suche aufnehmen. Ein neuer eigener Text ersetzt den vorherigen, damit nach
        einer Korrektur nicht beide gefunden werden."""
        if not text.strip():
            print("Bei TEXT steht noch nichts. Euren Text zwischen die Anführungszeichen schreiben und die "
                  "Zelle ausführen.")
            return
        if getattr(self, "_eigener", None) is not None:
            self.texte.pop()
            self._vektoren = self._vektoren[:-1]
        self.texte.append(text)
        self._vektoren = np.vstack([self._vektoren, _einbetten([text])])
        self._eigener = text
        print(f"✓ Euer Text ist in der Suche, jetzt {len(self.texte)} Texte. Weiter mit der Zelle darunter.")

    def finden(self, frage):
        """Die ANZAHL ähnlichsten Texte, der ähnlichste zuerst."""
        frage_vektor = _einbetten([ANWEISUNG + frage])[0]
        reihenfolge = np.argsort(-(self._vektoren @ frage_vektor))
        return [self.texte[i] for i in reihenfolge[:ANZAHL]]


def texte_zeigen(texte):
    """Alle Texte nummeriert, damit man nachsehen kann, was drinsteht."""
    for nummer, text in enumerate(texte, 1):
        print(textwrap.fill(text, BREITE, initial_indent=f"{nummer:2}. ", subsequent_indent="    "))


def antwort_holen(prompt, frage, texte):
    """Setzt Texte und Frage in den Prompt ein und holt die Antwort des Sprachmodells."""
    nachricht = prompt.replace("{texte}", "\n\n".join(texte)).replace("{frage}", frage)
    antwort = ollama.chat(
        model=SPRACHMODELL,
        messages=[{"role": "user", "content": nachricht}],
        think=False,
        options={"temperature": 0},
    )
    return antwort.message.content.strip()


def _zeigen(titel, text):
    print(titel)
    for absatz in text.splitlines() or [""]:
        print(textwrap.fill(absatz, BREITE, initial_indent="   ", subsequent_indent="   ") if absatz else "")


def _prompt_ok(prompt):
    if "{texte}" in prompt and "{frage}" in prompt:
        return True
    print("✗ Im Prompt fehlt {texte} oder {frage}. Dort setzt die Zelle die gefundenen Texte und die Frage ein.")
    return False


def fragen(frage, prompt, suche):
    """Sucht die passenden Texte, lässt das Modell antworten und zeigt beides."""
    if not _prompt_ok(prompt):
        return
    texte = suche.finden(frage)
    print("🔎 Gefundene Texte, der ähnlichste zuerst:")
    for nummer, text in enumerate(texte, 1):
        print(textwrap.fill(text, BREITE, initial_indent=f"   {nummer}. ", subsequent_indent="      "))
    print()
    _zeigen("💬 Antwort:", antwort_holen(prompt, frage, texte))


# Fragen für die Prüfung in Aufgabe 4: was in der Antwort stehen muss, oder None, wenn die Antwort
# in keinem Text steht und das Modell „Weiss ich nicht.“ sagen soll.
PRUEFFRAGEN = [
    ("Wann gibt es am ersten Tag Mittag?", "12:30"),
    ("Bekommen wir die Folien nach dem Workshop?", "PDF"),
    ("Wie lange dauert eine Kaffeepause?", "15"),
    ("Gibt es am Schluss ein Zertifikat?", None),
    ("Wie viel kostet der Workshop?", None),
    ("In welchem Raum findet der Workshop statt?", None),
]


def _weiss_nicht(antwort):
    return "weiss ich nicht" in antwort.lower().replace("ß", "ss")


def pruefen(prompt, suche):
    """Stellt die Prüffragen und zeigt pro Frage ✓ oder ✗."""
    if not _prompt_ok(prompt):
        return
    richtig = 0
    for frage, erwartet in PRUEFFRAGEN:
        antwort = antwort_holen(prompt, frage, suche.finden(frage))
        if erwartet is None:
            ok = _weiss_nicht(antwort)
            soll = "„Weiss ich nicht.“"
        else:
            ok = erwartet in antwort and not _weiss_nicht(antwort)
            soll = f"Antwort mit {erwartet}"
        richtig += ok
        kurz = textwrap.shorten(antwort.replace("\n", " "), 70, placeholder=" …")
        print(f"{'✓' if ok else '✗'} {frage:45} soll: {soll:24} ist: {kurz}")
    print()
    if richtig == len(PRUEFFRAGEN):
        print(f"✓ Alle {richtig} Fragen richtig.")
    else:
        print(f"{richtig} von {len(PRUEFFRAGEN)} richtig. Den Prompt anpassen und beide Zellen nochmals ausführen.")
