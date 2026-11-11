"""Suche und Antwort für das Notebook „Fragen an eigene Texte“.

Die Rechnung hinter der Suche steht hier, damit das Notebook zeigt, was gefunden wurde, wie ähnlich es der
Frage ist und was das Modell antwortet. Vorbild für den Ablauf ist das Ollama-Tutorial zu Embedding-Modellen:
Texte einbetten, zur Frage die ähnlichsten Texte suchen, das Sprachmodell mit diesen Texten antworten lassen.
"""

import re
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


def _fragen_einbetten(fragen):
    return _einbetten([ANWEISUNG + f for f in fragen])


def _kurz(text, breite=80):
    return textwrap.shorten(text, breite, placeholder=" …")


def _titel(text):
    return text.split(":")[0]


def uebung(frage):
    """Die Übung, nach der die Frage fragt, so geschrieben wie in den Texten: bei „Was macht man in
    Übung 4?“ also "Übung 4". None, wenn die Frage keine Übung mit Nummer nennt."""
    treffer = re.search(r"übung\s*(\d+)", frage, re.IGNORECASE)
    return f"Übung {int(treffer.group(1))}" if treffer else None


class Suche:
    """Bettet die Texte einmal ein und findet zu einer Frage die Texte, die ihr inhaltlich am nächsten sind."""

    def __init__(self, texte):
        self.texte = list(texte)
        self._vektoren = _einbetten(self.texte)
        print(f"✓ {len(self.texte)} Texte eingebettet.")

    def werte(self, frage, punkte=None, frage_vektor=None):
        """Pro Text die Ähnlichkeit zur Frage, oder mit `punkte` den Wert, den diese Funktion daraus macht."""
        if frage_vektor is None:
            frage_vektor = _fragen_einbetten([frage])[0]
        aehnlichkeiten = self._vektoren @ frage_vektor
        if punkte is None:
            return aehnlichkeiten
        werte = []
        for text, aehnlichkeit in zip(self.texte, aehnlichkeiten):
            wert = punkte(frage, text, float(aehnlichkeit))
            if not isinstance(wert, (int, float)):
                raise TypeError(f"punkte gibt {wert!r} zurück statt einer Zahl. "
                                "Steht am Ende der Funktion noch „return aehnlichkeit“?")
            werte.append(wert)
        return np.array(werte)

    def finden(self, frage, punkte=None):
        """Die ANZAHL Texte mit den höchsten Werten, der höchste zuerst, je als (Wert, Text)."""
        werte = self.werte(frage, punkte)
        reihenfolge = np.argsort(-werte, kind="stable")
        return [(werte[i], self.texte[i]) for i in reihenfolge[:ANZAHL]]


def texte_zeigen(texte):
    """Alle Texte nummeriert, damit man nachsehen kann, was drinsteht."""
    for nummer_, text in enumerate(texte, 1):
        print(textwrap.fill(text, BREITE, initial_indent=f"{nummer_:2}. ", subsequent_indent="    "))


def _zahlen(vektor):
    return "   " + " ".join(f"{z:+.3f}" for z in vektor[:8]) + "  …"


def embedding_zeigen(frage, suche):
    """Die ersten Zahlen der Embeddings von Frage und ähnlichstem Text, dazu die Ähnlichkeit der Frage zu
    den Texten, die ihr am nächsten und am fernsten sind."""
    frage_vektor = _fragen_einbetten([frage])[0]
    werte = suche._vektoren @ frage_vektor
    reihenfolge = np.argsort(-werte, kind="stable")
    erster = reihenfolge[0]
    print(f"Die Frage „{frage}“ als Embedding, {len(frage_vektor)} Zahlen:")
    print(_zahlen(frage_vektor))
    print(f"Der Text „{_titel(suche.texte[erster])}“ als Embedding, ebenfalls {len(frage_vektor)} Zahlen:")
    print(_zahlen(suche._vektoren[erster]))
    print()
    print(f"Ähnlichkeit der Frage zu den {len(suche.texte)} Texten, die höchsten und die tiefsten:")
    for i in list(reihenfolge[:4]):
        print(f"   {werte[i]:.2f}  {_kurz(suche.texte[i])}")
    print("   …")
    for i in list(reihenfolge[-2:]):
        print(f"   {werte[i]:.2f}  {_kurz(suche.texte[i])}")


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


def fragen(frage, prompt, suche, punkte=None):
    """Sucht die passenden Texte, lässt das Modell antworten und zeigt beides. Mit `punkte` sortiert die
    Suche nach den Werten dieser Funktion statt nach der Ähnlichkeit allein."""
    if not _prompt_ok(prompt):
        return
    gefunden = suche.finden(frage, punkte)
    zahl = "euren Punkten" if punkte else "Ähnlichkeit zur Frage"
    print(f"🔎 Gefundene Texte mit {zahl}, der höchste Wert zuerst:")
    for nummer_, (wert, text) in enumerate(gefunden, 1):
        print(textwrap.fill(text, BREITE, initial_indent=f"   {nummer_}. {wert:.2f}  ",
                            subsequent_indent=" " * 12))
    print()
    _zeigen("💬 Antwort:", antwort_holen(prompt, frage, [text for _, text in gefunden]))


# Fragen für die Prüfung in Aufgabe 3: jede Übung mit vier Formulierungen, zusammen 40 Fragen.
NUMMERN_VORLAGEN = ["Was macht man in Übung {n}?", "Worum geht es in Übung {n}?",
                    "Was brauche ich für Übung {n}?", "Läuft Übung {n} in Colab?"]
NUMMERN_FRAGEN = [(v.format(n=n), n) for v in NUMMERN_VORLAGEN for n in range(1, 11)]
_nummern_vektoren = None


def nummern_pruefen(punkte, suche):
    """Stellt die 40 Fragen zu den Übungen und zeigt, bei welchen die richtige Übung nicht auf Platz 1 steht."""
    global _nummern_vektoren
    if _nummern_vektoren is None:
        _nummern_vektoren = _fragen_einbetten([f for f, _ in NUMMERN_FRAGEN])
    falsch = []
    for (frage, n), frage_vektor in zip(NUMMERN_FRAGEN, _nummern_vektoren):
        werte = suche.werte(frage, punkte, frage_vektor)
        reihenfolge = list(np.argsort(-werte, kind="stable"))
        platz = next(k for k, i in enumerate(reihenfolge, 1) if suche.texte[i].startswith(f"Übung {n} "))
        if platz > 1:
            falsch.append((frage, n, platz, suche.texte[reihenfolge[0]]))
    alle = len(NUMMERN_FRAGEN)
    if not falsch:
        print(f"✓ Alle {alle} Fragen: Die richtige Übung steht auf Platz 1.")
        return
    print(f"{alle - len(falsch)} von {alle} Fragen: Die richtige Übung steht auf Platz 1. Nicht bei diesen:")
    for frage, n, platz, oben in falsch[:10]:
        print(f"✗ {frage:32} Übung {n} auf Platz {platz:2}, oben steht {_titel(oben)}")
    if len(falsch) > 10:
        print(f"  … und {len(falsch) - 10} weitere")


# Fragen für die Prüfung in Aufgabe 5: was in der Antwort stehen muss, oder None, wenn die Antwort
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
        antwort = antwort_holen(prompt, frage, [text for _, text in suche.finden(frage)])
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
