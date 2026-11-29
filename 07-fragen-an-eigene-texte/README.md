# Fragen an eigene Texte

Übungs-Notebook für den KI-Workshop: ein kleiner Chatbot für Fragen zum Workshop, ganz lokal mit
Ollama. Eine Suche findet zur Frage die drei passendsten der kurzen Texte aus `texte.py` (Infos zum
Workshop, danach ein Text pro Übung), das Sprachmodell antwortet mit diesen Texten. Die Teilnehmer
sehen die gefundenen Texte mit ihrer Ähnlichkeit zur Frage und die Antwort. Die Rechnung steht in
`helfer.py`.

Eingeplant am ersten Tag im Block zu RAG, nach der Folie „Was findet die Suche zur Milchstrasse?“.
25 min zu zweit.

Was die Teilnehmer mitnehmen: Der Chatbot weiss nur, was die Suche ihm in den Kontext legt. Findet
sie den richtigen Text, antwortet er richtig. Findet sie ihn nicht, weil es keinen gibt oder weil
sie ihn verfehlt, antwortet er trotzdem; dass er dann „Weiss ich nicht.“ sagen soll, muss im Prompt
stehen.

- **Vor den Aufgaben:** Die Zelle unter „Die Suche“ zeigt die Ähnlichkeit einer Frage zu den Texten,
  die höchsten und die tiefsten; der Text darüber sagt, dass höher ähnlicher heisst. Wie viele Texte
  es sind und wie viele Zahlen ein Embedding hat, meldet die erste Code-Zelle aus dem Lauf; der Text
  nennt dazu die 384 Zahlen des Modells von den Folien. Das Wort Kosinus fällt nicht.
- **Für alle (Pflicht), Aufgaben 1 bis 4:**
  - Aufgabe 1: eine erste Frage („Wann gibt es Mittagessen?“) und eine eigene.
  - Aufgabe 2: dieselbe Frage mit anderen Wörtern („Um welche Zeit ist Lunch?“), erst vermuten, dann
    eine eigene Formulierung.
  - Aufgabe 3: eine Frage, deren Antwort fehlt („Gibt es am Schluss ein Zertifikat?“), erst
    vermuten, dann den Prompt so ändern, dass das Modell bei fehlender Antwort genau „Weiss ich
    nicht.“ sagt, geprüft mit sechs Fragen (drei beantwortbar, drei nicht).
  - Aufgabe 4: Die Antwort steht in den Texten, die Suche findet sie nicht. „Wann machen wir die
    grosse Pause?“ ist vorgegeben; erst vermuten, dann die Antwort mit dem eigenen Prompt aus
    Aufgabe 3 und in einer zweiten Zelle mit dem Prompt vom Anfang (`START_PROMPT`) lesen. Danach
    zwei, drei Versuche mit einer eigenen Frage, die den Text verfehlt; weitere solche Fragen stehen
    in der zugeklappten Lösung.
- **Bonus, Aufgabe 5:** gleiche Wörter und andere Nummer: „Was macht man in Übung 4?“. Die Funktion
  `punkte` ist vorgegeben; die Teilnehmer stellen nur `BONUS` ein (0, 0.1, 0.2) und sehen an den
  Prüffragen, wo die richtige Übung auf Platz 1 kommt. Kein Python zu schreiben.

Grob gerechnet für ein typisches Paar: Start und Einleitung 2 min, Aufgabe 1 3 min, Aufgabe 2
4 min, Aufgabe 3 8 min, Aufgabe 4 5 min, zusammen 22 von 25 min. Das ist eine Schätzung, kein
gemessener Durchlauf mit Teilnehmern. Das Notebook nennt als Richtwert 8 Minuten bis Aufgabe 3 und
17 Minuten bis Aufgabe 4.

Gestartet wird mit *Run → Run All Cells*. Die erste Code-Zelle prüft, ob Ollama läuft und beide
Modelle da sind, und bricht sonst mit einer Meldung ab (`ollama pull …`). Die Teilnehmer ändern nur
Fragen in Anführungszeichen, in Aufgabe 3 den Prompt-String und in Aufgabe 5 die Zahl hinter
`BONUS`. Die Lösungen stehen zugeklappt als Markdown.

Colab geht nicht: Die Übung braucht Ollama auf dem Laptop.

## Dateien

- `07-fragen-an-eigene-texte.ipynb`: das Notebook, ohne gespeicherte Ausgaben
- `texte.py`: die Texte zum Workshop, ein Text pro Thema, danach ein Text pro Übung
- `helfer.py`: Prüfung von Ollama, Suche (`Suche`), Anzeige der Ähnlichkeit, Antwort, Prüfungen von
  Aufgabe 3 (`pruefen`) und Aufgabe 5 (`nummern_pruefen`)

## Die Texte

Nur Fakten aus diesem Repo: Zeiten und Ablauf aus `struktur-zeitplan.md`, die drei Teile und ihre
Themen, Übungen mit Name, Inhalt, Zeitbox und Laufumgebung aus den READMEs der Übungen
(`notebooks/*/README.md`), Folien als PDF aus `AGENTS.md`. Nichts zu Raum, WLAN, Essen oder Kosten;
das sind die Fragen, deren Antwort fehlt.

Die Texte zu den Übungen beginnen je mit „Übung <Nummer> “. Die Prüfung von Aufgabe 5 liest die
Nummern aus diesen Texten (`uebungsnummern` in `helfer.py`) und stellt zu jeder vier Fragen; kommt
eine Übung dazu oder fällt eine weg, reicht die Änderung in `texte.py`. Es sind neun Texte: Übung 1
bis 8 und Übung 10. Eine Übung 9 gibt es nicht; das sagt der Text „Übungen“. Übung 3 „Auswendig
gelernt“ steht als Reserve zum Selbermachen im Text, ohne Zeitbox.

**Von anderen Dateien abhängig, nach jeder Änderung dort nachziehen und neu messen** (andere Texte
geben andere Embeddings):

- „Mittagessen“: 12:30–13:30 am ersten, 11:51–12:51 am zweiten Tag (`struktur-zeitplan.md`). Die
  Prüfzelle von Aufgabe 3 erwartet „12:30“ (`PRUEFFRAGEN` in `helfer.py`).
- „Ablauf erster Tag“ und „Ablauf zweiter Tag“: 9 bis 16 Uhr, Reihenfolge der Themen und Demos; der
  zweite Tag beginnt mit Rückblick, MCP und der Demo von Singularity
- „Fragerunden“: 10 Minuten nach den Grundlagen, eine nach AI Engineering, Fragen am Schluss
- „Kaffeepausen“: zwei pro Tag zu je 15 Minuten, bewusst ohne Uhrzeit; die Prüfzelle erwartet „15“
- „AI Engineering“ und „AI-assisted Software Engineering“: die Themen der Blöcke
- die Übungstexte: Name, Zeitbox (Übung 1, 2 und 5 je 15, Übung 4 10, Übung 6 22, Übung 7 25,
  Übung 8 30, Übung 10 20 Minuten) und wo die Übung läuft

## Suche

Embeddings mit `qwen3-embedding:0.6b` (639 MB, 1024 Zahlen pro Text). Die Frage bekommt die
Anweisung aus der Modellkarte vorangestellt (`Instruct: … Query: …`), die Texte nicht. Die Vektoren
sind normiert, die Ähnlichkeit ist ihr Skalarprodukt, also der Kosinus; im Notebook heisst sie nur
„Ähnlichkeit“. Das Modell bekommt die drei ähnlichsten Texte. Die Werte sind nur im Vergleich
brauchbar: Auch Texte ohne Bezug zur Frage haben eine Ähnlichkeit deutlich über null, und Fragen
ohne Antwort in den Texten erreichen oben ähnliche Werte wie „Um welche Zeit ist Lunch?“. Die Lösung
zu Aufgabe 3 (Schritt 1 und 2) sagt das.

Der Bonus in Aufgabe 5 prüft, ob die Übung aus der Frage wörtlich im Text steht (`uebung in text`).
„Übung 1“ steht auch in „Übung 10“; beide Texte bekommen den Bonus, und die Ähnlichkeit entscheidet.

## Messung

Gemessen auf Mac M3 Pro, Ollama 0.40.16, mit den 23 Texten, `qwen3-embedding:0.6b` und `qwen3:8b`
ohne Thinking, Temperatur 0.

**Suche nach dem Text zum Mittagessen:**

| Frage | Platz | Ähnlichkeit | nächster bzw. oberster Text |
|---|---|---|---|
| Wann gibt es Mittagessen? | 1 | 0,70 | 0,44 Kaffeepausen |
| Um welche Zeit ist Lunch? | 1 | 0,52 | 0,38 Ablauf zweiter Tag |
| Wann können wir essen? | 1 | 0,45 | 0,40 Ablauf zweiter Tag |
| Wann essen wir? | 1 | 0,47 | 0,40 Ablauf zweiter Tag |
| Wann machen wir die grosse Pause? | 11 | 0,38 | oben 0,47 Ablauf zweiter Tag, 0,45 Kaffeepausen, 0,44 Demos |
| Wann gibt es was zu futtern? | 17 | 0,28 | oben 0,39 Ablauf zweiter Tag |

Von 14 weiteren umgangssprachlichen Fragen zum Mittag stand der Text bei 9 auf Platz 1 (darunter
„Wann ist Zmittag?“, „Wann wird gegessen?“, „Wann ist Mittagspause?“) und fehlte bei 4 unter den
drei: „Wann ist die lange Pause?“ (Platz 12), „Wann können wir uns stärken?“ (14), „Wann ist die
einstündige Pause?“ (8), „Wann gibt es Znüni?“ (7). Fragen nach dem Essen findet die Suche fast
immer, Fragen nach der Pause oft nicht; darum gibt Aufgabe 4 die grosse Pause vor und verlangt von
der eigenen Frage nur zwei, drei Versuche.

Fragen ohne Antwort erreichen oben 0,47 (Zertifikat), 0,55 (Kosten) und 0,56 (Raum).

**Antworten (Aufgabe 3):** Mit dem Start-Prompt sind drei von sechs Prüffragen richtig. Beim
Zertifikat kommt „Nein, im Text wird nicht erwähnt, dass am Schluss ein Zertifikat verliehen wird.“,
bei Kosten und Raum je ein anderer Satz, dass die Texte dazu nichts sagen. Der Prompt aus der Lösung
besteht alle sechs, in drei Durchgängen jedes Mal.

**Antworten in Aufgabe 4:** „Wann machen wir die grosse Pause?“ beantwortet das Modell mit dem
Prompt aus der Lösung zu Aufgabe 3 mit „Weiss ich nicht.“. Mit dem Start-Prompt schliesst es aus dem
Text zu den Kaffeepausen, es gebe keine zusätzliche, längere Pause („Es wird keine "grosse Pause"
genannt, nur zwei Kaffeepausen von jeweils 15 Minuten.“). Bei „Wann gibt es was zu futtern?“ kommt
mit dem Lösungs-Prompt „Weiss ich nicht.“, mit dem Start-Prompt, die Texte nennten nicht, wann es
etwas zu futtern gebe. „Wann essen wir?“ beantworten beide Prompts richtig (12:30 bis 13:30 und
11:51 bis 12:51 Uhr).

**Übungsnummern (Aufgabe 5),** 36 Fragen zu neun Übungen (je „Was macht man in …“, „Worum geht es
in …“, „Was brauche ich für …“, „Läuft … in Colab?“): ohne Bonus steht bei 2 die richtige Übung auf
Platz 1, meist liegt der allgemeine Text „Übungen“ oben. Mit Bonus 0,1 sind es 28 (es scheitern alle vier
Fragen zu Übung 2, drei zu Übung 4 und „Läuft Übung 10 in Colab?“), mit 0,2 alle 36. Bei „Was macht man in
Übung 4?“ steht der Text zu Übung 4 ohne Bonus auf Platz 8 (0,48; oben „Übungen“ mit 0,59, dann
Übung 5 und 3 mit 0,55). Ohne Bonus antwortet das Modell mit dem Start-Prompt, die Texte sagten
nichts zu Übung 4, mit dem Lösungs-Prompt „Weiss ich nicht.“; mit Bonus 0,2 beschreibt es mit beiden
Prompts die Übung „Tokenizer“.

**Zeiten:** Einbetten der 23 Texte 1,3 s, eine Antwort 1 bis 6 s, das ganze Notebook mit *Run All*
35 s. Die Prüfzelle zum Prompt brauchte 25 bis 38 s; die sechs Antworten einzeln zusammen 14 s. Auf
dem Rechner liefen dabei andere Modellaufrufe, die Zeiten sind deshalb eine obere Grenze.

## Verworfen

Eine Seite in Absätze schneiden, sodass der Absatz zum Mittag seinen Tag verliert; ein veralteter
Text vom Vorjahr; Tabu (einen Text ohne seine Wörter auf Platz 1 bringen); in Aufgabe 5 zwei Zeilen
Python in `punkte` ergänzen lassen (die einzige Stelle mit Python-Syntax, jetzt nur noch ein Wert
für `BONUS`).

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab 07-fragen-an-eigene-texte.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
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
- Anthropic: „Introducing Contextual Retrieval“, September 2024,
  https://www.anthropic.com/news/contextual-retrieval (Embeddings und BM25 kombiniert, weil
  Embeddings genaue Bezeichner wie Fehlercodes verfehlen; Grundlage für Aufgabe 5, im Deck auf der
  Folie „Nicht jede Frage braucht eine Vektorsuche“)
