# Fragen an eigene Texte

Übungs-Notebook für den KI-Workshop: ein kleiner Chatbot für Fragen zum Workshop, ganz lokal mit
Ollama. Eine Suche findet zur Frage die drei passendsten von 14 kurzen Texten, das Sprachmodell
antwortet mit diesen Texten. Die Teilnehmer sehen nur die gefundenen Texte und die Antwort, keine
Vektoren, Distanzen oder Zahlen; die Rechnung steht in `helfer.py`.

Eingeplant am ersten Tag im Block zu RAG, nach der Live-Suche in Java (Folie „Vektorsuche ohne Datenbank: eine Schleife“). 15 min zu
zweit.

- **Für alle:** Aufgabe 1 eine erste Frage („Wann gibt es Mittagessen?“) und eine eigene; Aufgabe 2
  dieselbe Frage ohne gemeinsames Wort („Um welche Zeit ist Lunch?“), dann eigene Formulierungen,
  freiwillig eine, bei der die Suche danebenliegt; Aufgabe 3 eine Frage, deren Antwort fehlt („Gibt
  es am Schluss ein Zertifikat?“): Das Modell antwortet „Nein, im Text wird nicht erwähnt …“, und
  das „Nein“ steht in keinem Text; Aufgabe 4 den Prompt so ändern, dass das Modell bei fehlender
  Antwort genau „Weiss ich nicht.“ sagt, geprüft mit sechs Fragen (drei beantwortbar, drei nicht)
- **Bonus:** Aufgabe 5 dem Chatbot mit einem eigenen Text beibringen, ob es ein Zertifikat gibt:
  vorher „Weiss ich nicht.“, nachher antwortet er, was im Text steht, auch mit anderen Wörtern
  gefragt; ein neuer eigener Text ersetzt den vorherigen (`Suche.eigener_text`)

Gestartet wird mit *Run → Run All Cells*. Die erste Code-Zelle prüft, ob Ollama läuft und beide
Modelle da sind, und bricht sonst mit einer Meldung ab (`ollama pull …`). Die Teilnehmer ändern nur
Fragen in Anführungszeichen und in Aufgabe 4 den Prompt-String. Die Lösungen stehen zugeklappt als
Markdown, mit dem Ergebnis aus einem echten Lauf als Text (Lauf vom 10. November 2026).

Colab geht nicht: Die Übung braucht Ollama auf dem Laptop.

## Dateien

- `fragen_an_eigene_texte.ipynb`: das Notebook, ohne gespeicherte Ausgaben
- `texte.py`: die 14 Texte zum Workshop, ein Text pro Thema
- `helfer.py`: Prüfung von Ollama, Suche (`Suche`), Antwort, Prüfung von Aufgabe 4

## Die Texte

Nur Fakten aus diesem Repo: Zeiten und Ablauf aus `struktur-zeitplan.md`, die drei Teile und ihre
Themen, Übungen und Colab aus dem README des Hands-on-Repos, Folien als PDF aus `AGENTS.md`. Nichts
zu Raum, WLAN, Essen oder Kosten; das sind die Fragen, deren Antwort fehlt.

**Vom Zeitplan abhängig, nach jeder Änderung von `struktur-zeitplan.md` nachziehen:**

- „Mittagessen“: 12:30–13:30 am ersten, 11:55–12:55 am zweiten Tag. Die Prüfzelle von Aufgabe 4
  erwartet „12:30“ (`PRUEFFRAGEN` in `helfer.py`), die Lösung zu Aufgabe 1 nennt keine Zeit.
- „Ablauf erster Tag“ und „Ablauf zweiter Tag“: 9 bis 16 Uhr, Reihenfolge der Themen und Demos
- „Fragerunden“: 10 Minuten nach den Grundlagen, eine nach AI Engineering, Fragen am Schluss
- „Kaffeepausen“: zwei pro Tag zu je 15 Minuten, bewusst ohne Uhrzeit; die Prüfzelle erwartet „15“
- „Vorkenntnisse“: nennt die Übung „Python am Neuron“ am ersten Vormittag

## Suche

Embeddings mit `qwen3-embedding:0.6b` (639 MB). Die Frage bekommt die Anweisung aus der Modellkarte
vorangestellt (`Instruct: … Query: …`), die Texte nicht. Das Modell bekommt die drei ähnlichsten
Texte; mit nur einem Text lag die Suche öfter daneben.

Gemessen am 10. November 2026 mit 25 Formulierungen: Der richtige Text stand 19-mal an erster Stelle
und 23-mal unter den ersten drei. Ohne Anweisung war es gleich (19 und 23), mit einer deutschen
Anweisung 20 und 22, mit einer längeren englischen schlechter (16 und 21). Daneben liegt die Suche
bei umgangssprachlichen Fragen wie „Wann gibt es was zu futtern?“ und „Wann machen wir die grosse
Pause?“: Oben steht dann der Text zum Ablauf des zweiten Tages. Aufgabe 2 nutzt das als freiwillige
Suche nach einer Frage, bei der es danebengeht.

## Antworten

`qwen3:8b` (5,2 GB) über die Python-Bibliothek `ollama`, ohne Thinking, Temperatur 0.

Mit dem Start-Prompt („Beantworte die Frage mithilfe dieser Texte“) erfand das Modell im Lauf vom
10. November 2026 nichts Grobes: Bei Kosten, Raum und vegetarischem Essen schrieb es, die Texte
enthielten dazu keine Informationen, jedes Mal anders formuliert. Beim Zertifikat antwortete es
„Nein, im Text wird nicht erwähnt, dass am Schluss ein Zertifikat verliehen wird.“ Aufgabe 3 baut
auf diesem „Nein“ auf, Aufgabe 4 auf den wechselnden Formulierungen.

## Zeiten

Auf dem MacBook Pro M3 Pro ohne andere Last, 10. November 2026: Einbetten der 14 Texte 1,4 s samt
Laden des Modells, eine Suche unter 0,1 s, eine Antwort von `qwen3:8b` 1 bis 2,6 s, die Prüfzelle
von Aufgabe 4 mit sechs Fragen 3 bis 8 s. Die Lösungen im Notebook stammen aus diesem Lauf; die
Lösung zu Aufgabe 4 bestand die Prüfung in zwei Durchgängen.

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab fragen_an_eigene_texte.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Vorher Ollama starten und die Modelle holen:

```bash
ollama pull qwen3-embedding:0.6b && ollama pull qwen3:8b
```

Die Versionen im `uv.lock` (jupyterlab 4.6.5, numpy 2.5.4) sind dieselben wie in den anderen
Notebook-Ordnern, damit uv sie aus dem Cache nimmt.

## Quellen

- Ollama: „Embedding models“, Blog, 8. April 2024, https://ollama.com/blog/embedding-models (Vorbild
  für den Ablauf: Texte einbetten, ähnlichsten Text suchen, mit ihm antworten)
- Ollama-Dokumentation, Embeddings: https://docs.ollama.com/capabilities/embeddings
- Qwen3-Embedding-0.6B, Modellkarte: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B (Anweisung vor
  der Frage, nicht vor den Texten)
