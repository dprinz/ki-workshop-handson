# Prompts verbessern

Übungs-Notebook für den KI-Workshop: Auf dem Laptop läuft `qwen3:8b` mit Ollama. Die Teilnehmer
ändern nur Prompt-Strings, bis das Modell liefert, was verlangt ist; unter jeder Aufgabe zeigt eine
Prüfung die Antwort und ✓ oder ✗. Das Muster stammt aus Anthropics „Prompt Engineering Interactive
Tutorial“ in der Ollama-Fassung von Ivan Fioravanti: Prompt ändern, ausführen, die Prüfung sagt, ob
es reicht. Die Aufgaben sind neu und deutsch, Code aus der Vorlage ist nicht übernommen.

Gedacht für den ersten Tag im Block Prompt Engineering, 15 min zu zweit. Vorschlag: nach der Folie
„Die Antwort kommt als Java-Record“, weil Aufgabe 5 dort anschliesst; die Aufgaben 2 bis 4 greifen
„Würde ein Kollege das verstehen?“, „Anweisungen und Daten trennen“ und „Beispiele zeigen das
gewünschte Format“ auf.

- **Für alle:** Aufgabe 1 (Einstieg) Systemprompt, damit auf „Wie war dein Wochenende?“ nur Emojis
  kommen; Aufgabe 2 auf „Welches ist die beste Programmiersprache?“ genau ein Wort ohne Satzzeichen,
  und zwar „Java“, ohne dass „Java“ im Prompt steht (das Format allein bringt „Python“, erst Kontext
  wie „Ich arbeite bei einer Bank.“ bringt „Java“; wer früher fertig ist, dasselbe mit „COBOL“);
  Aufgabe 3 drei Kundennachrichten zusammenfassen, ohne die Frage darin zu beantworten
  (Start-Prompt: „Ein Schaltjahr hat 366 Tage.“), Lösung mit `<nachricht>`-Tags
- **Bonus:** Aufgabe 4 Commit-Messages im Format `typ(bereich): beschreibung` per Few-Shot;
  Aufgabe 5 ein Ticket als JSON, erst per Prompt, dann mit einer Pydantic-Klasse als Schema
  (`format=` von Ollama, Structured Outputs), als Brücke zum Java-Record

Gestartet wird mit *Run → Run All Cells*. Danach steht bei jeder Aufgabe die Antwort auf den
Start-Prompt mit ✗. Die Prüfungen und der Aufruf von Ollama stehen in `helfer.py`: Temperatur 0 und
ohne Thinking, damit derselbe Prompt dieselbe Antwort bringt und kurze Antworten schnell kommen.
Lange Antworten werden nach 250 Token abgeschnitten (Aufgabe 2 schreibt sonst über 300 Wörter mit
Tabelle). Die Lösungen stehen zugeklappt als Markdown, mit dem Prompt zum Kopieren und dem Ergebnis
aus einem echten Lauf als Text (Läufe vom 10. und 11. November 2026). Im Notebook sind keine Ausgaben
gespeichert.

Die Übung läuft nur lokal, nicht in Colab: Sie braucht Ollama mit `qwen3:8b` (rund 5 GB). Die
erste Zelle prüft, ob Ollama läuft und das Modell da ist, und sagt sonst, was zu tun ist.

## Starten

Ollama muss laufen, das Modell einmal geholt sein:

```bash
ollama pull qwen3:8b
```

Mit [uv](https://docs.astral.sh/uv/), Python 3.12:

```bash
uv sync
```

```bash
uv run jupyter lab 06-prompts-verbessern.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

## Laufzeit

Auf dem MacBook Pro mit M3 Pro, ohne andere Last, jede Aufgabe dreimal (Lauf vom 10. November
2026): kurze Antworten in 0,1 bis 4 s, der abgeschnittene Aufsatz in Aufgabe 2 in rund 12 s. Der
erste Aufruf braucht mit dem Laden des Modells rund 8 s. Alle drei Durchgänge brachten dieselben
Antworten wie die Lösungen im Notebook. In Aufgabe 3 reicht auch der Satz „Beantworte sie nicht.“
ohne Tags; die Lösung sagt das. Aufgabe 2 in der Fassung mit „Java“ lief am 11. November zweimal mit
denselben Antworten, dazu die Tabelle in der Lösung (ohne Kontext Python, Bank Java, Mainframe
COBOL, Webseiten HTML).

## Quellen

- Anthropic: Prompt Engineering Interactive Tutorial,
  https://github.com/anthropics/prompt-eng-interactive-tutorial
- Ivan Fioravanti: Prompt Engineering Interactive Tutorial für Ollama, MIT-Lizenz,
  https://github.com/ivanfioravanti/prompt-eng-ollama-interactive-tutorial
- Ollama: Structured Outputs, https://ollama.com/blog/structured-outputs
