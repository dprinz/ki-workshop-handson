# Fragen an eigene Texte

Übungs-Notebook für den KI-Workshop: ein kleiner Chatbot für Fragen zum Workshop, ganz lokal mit
Ollama. Eine Suche findet zur Frage die drei passendsten von 24 kurzen Texten (14 zum Workshop, 10
zu den Übungen), das Sprachmodell antwortet mit diesen Texten. Die Teilnehmer sehen die ersten
Zahlen eines Embeddings, die gefundenen Texte mit ihrer Ähnlichkeit zur Frage und die Antwort. Die
Rechnung steht in `helfer.py`, ausser der Funktion `punkte`, die sie in Aufgabe 3 selbst ergänzen.

Eingeplant am ersten Tag im Block zu RAG, nach der Live-Suche in Java (Folie „Vektorsuche ohne Datenbank: eine Schleife“). 18 min zu
zweit.

- **Vor den Aufgaben:** Die Zelle unter „Die Suche“ zeigt die ersten 8 von 1024 Zahlen der Embeddings
  von Frage und ähnlichstem Text und die Ähnlichkeit der Frage zu den Texten, die höchsten und die
  tiefsten. Das Wort Kosinus fällt nicht, nur „Ähnlichkeit: je höher, desto näher“.
- **Für alle:** Aufgabe 1 eine erste Frage („Wann gibt es Mittagessen?“) und eine eigene; Aufgabe 2
  dieselbe Frage ohne gemeinsames Wort („Um welche Zeit ist Lunch?“), dann eigene Formulierungen,
  freiwillig eine, bei der die Suche danebenliegt; Aufgabe 3 das Gegenstück, gleiche Wörter und
  andere Nummer: Zu „Was macht man in Übung 4?“ findet die Suche Übung 9 und 5, das Modell sagt, die
  Texte enthielten nichts zu Übung 4. Die Teilnehmer ergänzen in `punkte` zwei Zeilen, `if uebung in
  text:` und einen Bonus; `helfer.uebung` holt „Übung 4“ aus der Frage, die Aufgabe erklärt `in` als
  `contains` aus Java. Kein f-String und kein `re`, die kennen Teilnehmer ohne
  Python nicht. Geprüft mit 40 Fragen;
  Aufgabe 4 eine Frage, deren Antwort fehlt („Gibt es am Schluss ein Zertifikat?“): Das Modell
  antwortet „Nein, im Text wird nicht erwähnt …“, und das „Nein“ steht in keinem Text; Aufgabe 5 den
  Prompt so ändern, dass das Modell bei fehlender Antwort genau „Weiss ich nicht.“ sagt, geprüft mit
  sechs Fragen (drei beantwortbar, drei nicht)
- **Bonus:** in Aufgabe 2 eine Frage finden, bei der die Suche danebenliegt (Schritt 3, freiwillig).
  Der frühere Bonus, dem Chatbot mit einem eigenen Text etwas beibringen, ist am 11. November 2026
  für Aufgabe 3 entfallen.

Gestartet wird mit *Run → Run All Cells*. Die erste Code-Zelle prüft, ob Ollama läuft und beide
Modelle da sind, und bricht sonst mit einer Meldung ab (`ollama pull …`). Die Teilnehmer ändern nur
Fragen in Anführungszeichen, in Aufgabe 3 die Funktion `punkte` und in Aufgabe 5 den Prompt-String.
Die Lösungen stehen zugeklappt als Markdown, mit dem Ergebnis aus einem echten Lauf als Text (Lauf
vom 11. November 2026).

Colab geht nicht: Die Übung braucht Ollama auf dem Laptop.

## Dateien

- `07-fragen-an-eigene-texte.ipynb`: das Notebook, ohne gespeicherte Ausgaben
- `texte.py`: die 14 Texte zum Workshop, ein Text pro Thema, danach ein Text pro Übung
- `helfer.py`: Prüfung von Ollama, Suche (`Suche`), Anzeige der Embeddings, Antwort, Prüfungen von
  Aufgabe 3 (`nummern_pruefen`) und Aufgabe 5 (`pruefen`)

## Die Texte

Nur Fakten aus diesem Repo: Zeiten und Ablauf aus `struktur-zeitplan.md`, die drei Teile und ihre
Themen, Übungen und Colab aus dem README des Hands-on-Repos, Folien als PDF aus `AGENTS.md`. Nichts
zu Raum, WLAN, Essen oder Kosten; das sind die Fragen, deren Antwort fehlt.

Die zehn Texte zu den Übungen: Nummer, Name, Inhalt und wo sie läuft, aus der Tabelle im README des
Hands-on-Repos. Kommt eine Übung dazu, auch `NUMMERN_FRAGEN` in `helfer.py` nachziehen
(`range(1, 11)`) und die Prüfung neu messen.

**Vom Zeitplan abhängig, nach jeder Änderung von `struktur-zeitplan.md` nachziehen:**

- „Mittagessen“: 12:30–13:30 am ersten, 11:55–12:55 am zweiten Tag. Die Prüfzelle von Aufgabe 5
  erwartet „12:30“ (`PRUEFFRAGEN` in `helfer.py`), die Lösung zu Aufgabe 1 nennt keine Zeit.
- „Ablauf erster Tag“ und „Ablauf zweiter Tag“: 9 bis 16 Uhr, Reihenfolge der Themen und Demos
- „Fragerunden“: 10 Minuten nach den Grundlagen, eine nach AI Engineering, Fragen am Schluss
- „Kaffeepausen“: zwei pro Tag zu je 15 Minuten, bewusst ohne Uhrzeit; die Prüfzelle erwartet „15“
- „Vorkenntnisse“: nennt die Übung „Python am Neuron“ am ersten Vormittag

## Suche

Embeddings mit `qwen3-embedding:0.6b` (639 MB, 1024 Zahlen pro Text). Die Frage bekommt die
Anweisung aus der Modellkarte vorangestellt (`Instruct: … Query: …`), die Texte nicht. Die Vektoren
sind normiert, die Ähnlichkeit ist ihr Skalarprodukt, also der Kosinus; im Notebook heisst sie nur
„Ähnlichkeit“. Das Modell bekommt die drei ähnlichsten Texte; mit nur einem Text lag die Suche öfter
daneben. Die Werte sind nur im Vergleich brauchbar: Auch Texte ohne Bezug zur Frage liegen bei 0,2
bis 0,4, und Fragen ohne Antwort in den Texten erreichen oben bis 0,56 (Raum), mehr als „Um welche
Zeit ist Lunch?“ mit 0,52. Die Lösung zu Aufgabe 4 zeigt das.

Gemessen am 10. November 2026 mit 25 Formulierungen, damals mit den 14 Texten zum Workshop ohne die
Übungen: Der richtige Text stand 19-mal an erster Stelle und 23-mal unter den ersten drei. Ohne
Anweisung war es gleich (19 und 23), mit einer deutschen Anweisung 20 und 22, mit einer längeren
englischen schlechter (16 und 21). Daneben liegt die Suche bei umgangssprachlichen Fragen wie „Wann
machen wir die grosse Pause?“ (oben der Ablauf des zweiten Tages) und „Wann gibt es was zu futtern?“
(seit den Übungstexten oben Übung 9 „Mutanten fangen“). Aufgabe 2 nutzt das als freiwillige Suche
nach einer Frage, bei der es danebengeht.

**Übungsnummern (Aufgabe 3),** gemessen am 11. November 2026 mit den 40 Fragen der Prüfzelle (Übung 1
bis 10, je „Was macht man in …“, „Worum geht es in …“, „Was brauche ich für …“, „Läuft … in
Colab?“), richtige Übung auf Platz 1:

| `punkte` | Platz 1 | unter den ersten drei |
|---|---|---|
| nur Ähnlichkeit | 14 | 23 |
| `uebung in text`, Bonus 0,2 (Lösung) | 40 | 40 |
| `uebung in text`, Bonus 0,1 | 38 | 38 |
| nur die Zahl im Text, Bonus 0,2 | 36 | 40 |
| gemeinsame Wörter, 0,02 je Wort | 15 | 27 |

Mit Bonus 0,1 scheitern „Läuft Übung 8 in Colab?“ und „Läuft Übung 10 in Colab?“: Die Übungen, die
in Colab laufen, liegen dort mehr als 0,1 vorne. Die Lösung nennt das als Stelle, an der man hängen
bleibt, Tipp 2 führt darauf. „Übung 1“ steht auch in „Übung 10“; beide bekommen den Bonus, und die
Ähnlichkeit entscheidet richtig. Mit der Zahl allein, wie in einer früheren Fassung der Aufgabe,
scheitert Übung 1, weil „1“ auch in „1'000 Ziffern“ (Übung 3) und in Uhrzeiten steht. Gemeinsame
Wörter helfen nicht, weil „Übung“, „in“ und „was“ in vielen Texten stehen.

Verworfen nach Messung (11. November 2026): eine Seite in Absätze schneiden, sodass der Absatz zum
Mittag seinen Tag verliert (die Suche sortiert dann falsch, das Modell antwortete trotzdem richtig);
ein veralteter Text vom Vorjahr (zeigt kein Verhalten des Embeddings); Tabu, einen Text ohne seine
Wörter auf Platz 1 bringen (12 von 18 ersten Versuchen sofort auf Platz 1).

## Antworten

`qwen3:8b` (5,2 GB) über die Python-Bibliothek `ollama`, ohne Thinking, Temperatur 0.

Mit dem Start-Prompt („Beantworte die Frage mithilfe dieser Texte“) erfand das Modell im Lauf vom
11. November 2026 nichts Grobes: Bei Kosten und Raum schrieb es, die Texte enthielten dazu keine
Informationen, jedes Mal anders formuliert. Beim Zertifikat antwortete es „Nein, im Text wird nicht
erwähnt, dass am Schluss ein Zertifikat verliehen wird.“, beim vegetarischen Essen ähnlich mit
„Nein, …“. Aufgabe 4 baut auf diesem „Nein“ auf, Aufgabe 5 auf den wechselnden Formulierungen. Zu
„Was macht man in Übung 4?“ antwortete es ohne Korrektur „Die gegebenen Texte erwähnen keine
Informationen über Übung 4.“, mit der Lösung von Aufgabe 3 „In Übung 4 „Tokenizer“ lernst du, wie
Sprachmodelle Text in Token zerlegen. …“

## Zeiten

Auf dem MacBook Pro M3 Pro ohne andere Last, 11. November 2026: Einbetten der 24 Texte 1,9 s samt
Laden des Modells, eine Suche unter 0,1 s, eine Antwort von `qwen3:8b` 2,5 bis 5 s, die erste mit
Laden des Modells 9 s, die Prüfzelle von Aufgabe 3 mit 40 Fragen 0,8 s beim ersten Mal, danach
sofort, die Prüfzelle von Aufgabe 5 mit sechs Fragen 4 bis 10 s, das ganze Notebook mit *Run All*
34 s. Die Lösungen im Notebook stammen aus diesem Lauf; die Lösung zu Aufgabe 5 bestand die Prüfung
in zwei Durchgängen.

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
  Embeddings genaue Bezeichner wie Fehlercodes verfehlen; Grundlage für Aufgabe 3, im Deck auf der
  Folie „Nicht jede Frage braucht eine Vektorsuche“)
