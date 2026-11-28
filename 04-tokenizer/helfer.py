"""Hilfsfunktionen für das Tokenizer-Notebook: Token abwechselnd hinterlegt anzeigen.

Wie die Live-Komponente auf der Folie: Jede ID wird für sich dekodiert, Leerzeichen
erscheinen als ·, Zeilenumbrüche als ↵. Ein Zeichen, das über mehrere Token verteilt
ist, erscheint in jedem Stück als �.
"""

from html import escape

from IPython.display import display

NAMEN = {"Qwen/Qwen2.5-1.5B": "Qwen2.5", "openai-community/gpt2": "GPT-2"}
FARBEN = ("rgba(0, 120, 130, 0.22)", "rgba(230, 150, 0, 0.32)")


def _sichtbar(stueck):
    return stueck.replace(" ", "·").replace("\n", "↵")


class Zerlegung:
    def __init__(self, text, tokenizer):
        self.name = NAMEN.get(tokenizer.name_or_path, tokenizer.name_or_path)
        self.ids = tokenizer.encode(text)
        self.stuecke = [tokenizer.decode([i]) for i in self.ids]

    def __repr__(self):
        return (
            f"{self.name}: {len(self.ids)} Token\n"
            + "|".join(_sichtbar(s) for s in self.stuecke)
            + f"\n{self.ids}"
        )

    def _repr_html_(self):
        stuecke = "".join(
            f'<span style="background:{FARBEN[i % 2]};padding:2px 1px;white-space:pre">'
            + escape(_sichtbar(s)).replace("·", '<span style="opacity:0.45">·</span>')
            + "</span>"
            for i, s in enumerate(self.stuecke)
        )
        return (
            '<div style="margin:0.4em 0 0.9em 0;font-family:monospace">'
            f'<div style="font-family:sans-serif"><b>{self.name}</b>: {len(self.ids)} Token</div>'
            f'<div style="font-size:1.25em;line-height:1.9">{stuecke}</div>'
            f'<div style="opacity:0.7">{self.ids}</div>'
            "</div>"
        )


def zeige(text, *tokenizer):
    """Zerlegt text mit jedem der Tokenizer und zeigt Token, Anzahl und IDs.

    Eine Zahl ohne Anführungszeichen wird zu Text, statt mit einem Fehler aus transformers abzubrechen.
    """
    if not isinstance(text, str):
        text = str(text)
    for t in tokenizer:
        display(Zerlegung(text, t))


def _als_zahl(schaetzung):
    """Schätzung als ganze Zahl, None wenn noch keine eingetragen ist."""
    if schaetzung is None or isinstance(schaetzung, bool):
        return None
    try:
        return int(float(str(schaetzung).strip().replace(",", ".")))
    except ValueError:
        return None


def _rueckmeldung(schaetzung, anzahl):
    if schaetzung == anzahl:
        print(f"✓ Genau geschätzt: {anzahl} Token.")
    else:
        print(f"Geschätzt: {schaetzung} Token. Es sind {anzahl}.")


def schaetze(text, tokenizer, schaetzung, *weitere):
    """Zeigt die Zerlegung von text erst, wenn eine Schätzung der Anzahl Token eingetragen ist.

    weitere Texte werden danach zum Vergleich zerlegt.
    """
    wert = _als_zahl(schaetzung)
    if wert is None:
        print(f"✏️ „{_sichtbar(str(text))}“: zuerst oben statt None eine Zahl eintragen, dann Shift+Enter.")
        return
    zerlegung = Zerlegung(str(text), tokenizer)
    display(zerlegung)
    _rueckmeldung(wert, len(zerlegung.ids))
    for w in weitere:
        display(Zerlegung(str(w), tokenizer))


def vergleiche(englisch, deutsch, tokenizer, schaetzung):
    """Zeigt den englischen Satz sofort, den deutschen erst nach einer Schätzung, dazu den Faktor."""
    en = Zerlegung(str(englisch), tokenizer)
    display(en)
    wert = _als_zahl(schaetzung)
    if wert is None:
        print("✏️ Deutscher Satz: zuerst oben statt None eine Zahl eintragen, dann Shift+Enter.")
        return
    de = Zerlegung(str(deutsch), tokenizer)
    display(de)
    _rueckmeldung(wert, len(de.ids))
    if en.ids:
        faktor = len(de.ids) / len(en.ids)
        print(f"Deutsch braucht hier {faktor:.1f}-mal so viele Token wie Englisch.")
