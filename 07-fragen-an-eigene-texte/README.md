# Fragen an eigene Texte

Übungs-Notebook für den KI-Workshop: ein kleiner Chatbot für Fragen zum Workshop, ganz lokal mit
Ollama. Eine Suche findet zur Frage die drei passendsten der kurzen Texte aus `texte.py` (Infos zum
Workshop, danach ein Text pro Übung), das Sprachmodell antwortet mit diesen Texten. Die Teilnehmer
sehen die gefundenen Texte mit ihrer Ähnlichkeit zur Frage und die Antwort. Die Rechnung steht in
`helfer.py`.

Eingeplant am ersten Tag im Block zu RAG, nach der Folie „Was findet die Suche zur Milchstrasse?“.
25 min zu zweit.

Was die Teilnehmer mitnehmen: Der Chatbot weiss nur, was die Suche ihm in den Kontext legt. Findet
sie den richtigen Text, antwortet er richtig; findet sie keinen, muss der Prompt sagen, dass er
dann „Weiss ich nicht.“ antworten soll.

- **Vor den Aufgaben:** Die Zelle unter „Die Suche“ zeigt die Ähnlichkeit einer Frage zu den Texten,
  die höchsten und die tiefsten. Wie viele Texte es sind und wie viele Zahlen ein Embedding hat,
  meldet die erste Code-Zelle aus dem Lauf. Das Wort Kosinus fällt nicht.
- **Für alle:** Aufgabe 1 eine erste Frage („Wann gibt es Mittagessen?“) und eine eigene; Aufgabe 2
  dieselbe Frage mit anderen Wörtern („Um welche Zeit ist Lunch?“), erst vermuten, dann eine eigene
  Formulierung; Aufgabe 3 eine Frage, deren Antwort fehlt („Gibt es am Schluss ein Zertifikat?“),
  erst vermuten, dann den Prompt so ändern, dass das Modell bei fehlender Antwort genau „Weiss ich
  nicht.“ sagt, geprüft mit sechs Fragen (drei beantwortbar, drei nicht).
- **Bonus:** Aufgabe 4, gleiche Wörter und andere Nummer: „Was macht man in Übung 4?“. Die Funktion
  `punkte` ist vorgegeben; die Teilnehmer stellen nur `BONUS` ein (0, 0.1, 0.2) und sehen an den
  Prüffragen, wo die richtige Übung auf Platz 1 kommt. Kein Python zu schreiben.
- **Knobelaufgabe:** Aufgabe 5, eine Frage zum Mittagessen finden, bei der die Suche den Text zum
  Mittagessen nicht unter die drei bringt.

Gestartet wird mit *Run → Run All Cells*. Die erste Code-Zelle prüft, ob Ollama läuft und beide
Modelle da sind, und bricht sonst mit einer Meldung ab (`ollama pull …`). Die Teilnehmer ändern nur
Fragen in Anführungszeichen, in Aufgabe 3 den Prompt-String und in Aufgabe 4 die Zahl hinter
`BONUS`. Die Lösungen stehen zugeklappt als Markdown.

Colab geht nicht: Die Übung braucht Ollama auf dem Laptop.

## Dateien

- `07-fragen-an-eigene-texte.ipynb`: das Notebook, ohne gespeicherte Ausgaben
- `texte.py`: die Texte zum Workshop, ein Text pro Thema, danach ein Text pro Übung
- `helfer.py`: Prüfung von Ollama, Suche (`Suche`), Anzeige der Ähnlichkeit, Antwort, Prüfungen von
  Aufgabe 3 (`pruefen`) und Aufgabe 4 (`nummern_pruefen`)

## Die Texte

Nur Fakten aus diesem Repo: Zeiten und Ablauf aus `struktur-zeitplan.md`, die drei Teile und ihre
Themen, Übungen und Colab aus dem README des Hands-on-Repos, Folien als PDF aus `AGENTS.md`. Nichts
zu Raum, WLAN, Essen oder Kosten; das sind die Fragen, deren Antwort fehlt.

Die Texte zu den Übungen: Nummer, Name, Inhalt und wo sie läuft, aus der Tabelle im README des
Hands-on-Repos. Jeder beginnt mit „Übung <Nummer> “. Die Prüfung von Aufgabe 4 liest die Nummern aus
diesen Texten (`uebungsnummern` in `helfer.py`) und stellt zu jeder vier Fragen; kommt eine Übung
dazu oder fällt eine weg, reicht die Änderung in `texte.py`. Die Übung „Mutanten fangen“ (Nummer 9)
ist gestrichen und hat keinen Text mehr, die Nummern der übrigen bleiben.

**Vom Zeitplan abhängig, nach jeder Änderung von `struktur-zeitplan.md` nachziehen:**

- „Mittagessen“: 12:30–13:30 am ersten, 11:51–12:51 am zweiten Tag. Die Prüfzelle von Aufgabe 3
  erwartet „12:30“ (`PRUEFFRAGEN` in `helfer.py`).
- „Ablauf erster Tag“ und „Ablauf zweiter Tag“: 9 bis 16 Uhr, Reihenfolge der Themen und Demos; der
  zweite Tag beginnt mit Rückblick, MCP und der Demo von Singularity
- „Fragerunden“: 10 Minuten nach den Grundlagen, eine nach AI Engineering, Fragen am Schluss
- „Kaffeepausen“: zwei pro Tag zu je 15 Minuten, bewusst ohne Uhrzeit; die Prüfzelle erwartet „15“
- „Vorkenntnisse“: nennt die Übung „Python am Neuron“ am ersten Vormittag

## Suche

Embeddings mit `qwen3-embedding:0.6b` (639 MB, 1024 Zahlen pro Text). Die Frage bekommt die
Anweisung aus der Modellkarte vorangestellt (`Instruct: … Query: …`), die Texte nicht. Die Vektoren
sind normiert, die Ähnlichkeit ist ihr Skalarprodukt, also der Kosinus; im Notebook heisst sie nur
„Ähnlichkeit“. Das Modell bekommt die drei ähnlichsten Texte; mit nur einem Text lag die Suche öfter
daneben. Die Werte sind nur im Vergleich brauchbar: Auch Texte ohne Bezug zur Frage haben eine
Ähnlichkeit deutlich über null, und Fragen ohne Antwort in den Texten erreichen oben ähnliche Werte
wie „Um welche Zeit ist Lunch?“. Die Lösung zu Aufgabe 3 (Schritt 1 und 2) sagt das.

## Messung am heutigen Textbestand

Lauf vom 28. November 2026 (MacBook Pro M3 Pro) mit den 23 Texten, `qwen3-embedding:0.6b` und
`qwen3:8b` ohne Thinking, Temperatur 0.

**Suche:** „Wann gibt es Mittagessen?“ findet den Text zum Mittagessen mit 0,70 (nächster Text 0,44),
„Um welche Zeit ist Lunch?“ mit 0,52 (nächster 0,38), „Wann können wir essen?“ mit 0,45, jedes Mal
auf Platz 1. Bei „Wann machen wir die grosse Pause?“ steht er auf Platz 6 (oben der Ablauf des
zweiten Tages mit 0,47), bei „Wann gibt es was zu futtern?“ auf Platz 17. Fragen ohne Antwort
erreichen oben 0,47 (Zertifikat), 0,55 (Kosten) und 0,56 (Raum).

**Übungsnummern (Aufgabe 4),** 36 Fragen zu neun Übungen: ohne Bonus steht bei 10 die richtige Übung
auf Platz 1, mit Bonus 0,1 bei 34 (es scheitern „Läuft Übung 8 in Colab?“ und „Läuft Übung 10 in
Colab?“), mit 0,2 bei allen 36. Bei „Was macht man in Übung 4?“ steht der Text zu Übung 4 ohne Bonus
auf Platz 8.

**Antworten:** Mit dem Start-Prompt sind drei von sechs Prüffragen richtig. Beim Zertifikat kommt
„Nein, im Text wird nicht erwähnt, dass am Schluss ein Zertifikat verliehen wird.“, bei Kosten und
Raum je ein anderer Satz, dass die Texte dazu nichts sagen. Der Prompt aus der Lösung besteht alle
sechs im ersten Durchgang. Mit ihm antwortet das Modell auf „Was macht man in Übung 4?“ ohne Bonus
und auf „Wann machen wir die grosse Pause?“ mit „Weiss ich nicht.“.

**Zeiten:** Einbetten der 23 Texte 1,6 s, eine Antwort 1 bis 7 s (die erste mit Laden des Modells),
die Prüfzelle zum Prompt 5 bis 8 s, das ganze Notebook mit *Run All* 32 s.

## Messungen am früheren Textbestand

Alle Messungen stammen vom 10. und 11. November 2026 (MacBook Pro M3 Pro). Damals gab es 24 Texte,
darunter einen zur Übung 9 „Mutanten fangen“, und der Text zum Mittagessen nannte für den zweiten
Tag 11:55 bis 12:55. Seither ist der Text zu Übung 9 entfernt, das Mittagessen steht mit 11:51 bis
12:51, und „Ablauf zweiter Tag“ nennt MCP. Die Zahlen unten gelten für den früheren Bestand; das
Notebook nennt deshalb keine Ähnlichkeitswerte und keine Trefferzahlen mehr, sondern zeigt sie aus
dem Lauf.

**Formulierungen,** 10. November 2026, 25 Formulierungen, damals mit den 14 Texten zum Workshop ohne
die Übungen: Der richtige Text stand 19-mal an erster Stelle und 23-mal unter den ersten drei. Ohne
Anweisung war es gleich (19 und 23), mit einer deutschen Anweisung 20 und 22, mit einer längeren
englischen schlechter (16 und 21). Daneben lag die Suche bei umgangssprachlichen Fragen wie „Wann
machen wir die grosse Pause?“ (oben der Ablauf des zweiten Tages) und „Wann gibt es was zu futtern?“
(mit den Übungstexten oben der Text zu Übung 9). Aufgabe 5 nutzt das als Knobelaufgabe.
„Um welche Zeit ist Lunch?“ fand den Text zum Mittagessen mit 0,52 (Aufgabe 1: 0,71, nächster Text
0,39), „Wann können wir essen?“ mit 0,46. Fragen ohne Antwort erreichten oben 0,47 (Zertifikat),
0,55 (Kosten) und 0,56 (Raum).

**Übungsnummern (Aufgabe 4),** 11. November 2026, 40 Fragen (Übung 1 bis 10, je „Was macht man in
…“, „Worum geht es in …“, „Was brauche ich für …“, „Läuft … in Colab?“), richtige Übung auf Platz 1:

| `punkte` | Platz 1 | unter den ersten drei |
|---|---|---|
| nur Ähnlichkeit | 14 | 23 |
| `uebung in text`, Bonus 0,2 | 40 | 40 |
| `uebung in text`, Bonus 0,1 | 38 | 38 |
| nur die Zahl im Text, Bonus 0,2 | 36 | 40 |
| gemeinsame Wörter, 0,02 je Wort | 15 | 27 |

Mit Bonus 0,1 scheiterten „Läuft Übung 8 in Colab?“ und „Läuft Übung 10 in Colab?“: Die Übungen, die
in Colab laufen, lagen dort mehr als 0,1 vorne. „Übung 1“ steht auch in „Übung 10“; beide bekommen
den Bonus, und die Ähnlichkeit entscheidet richtig. Mit der Zahl allein scheiterte Übung 1, weil
„1“ auch in „1'000 Ziffern“ (Übung 3) und in Uhrzeiten steht. Gemeinsame Wörter helfen nicht, weil
„Übung“, „in“ und „was“ in vielen Texten stehen. Heute sind es 36 Fragen zu neun Übungen, die Werte dazu stehen oben.

Verworfen nach Messung (11. November 2026): eine Seite in Absätze schneiden, sodass der Absatz zum
Mittag seinen Tag verliert (die Suche sortiert dann falsch, das Modell antwortete trotzdem richtig);
ein veralteter Text vom Vorjahr (zeigt kein Verhalten des Embeddings); Tabu, einen Text ohne seine
Wörter auf Platz 1 bringen (12 von 18 ersten Versuchen sofort auf Platz 1). Am 28. November 2026 ist
die Aufgabe, zwei Zeilen Python in `punkte` zu ergänzen, in den Bonus gewandert und verlangt nur noch
einen Wert für `BONUS`: Sie war die einzige Stelle mit Python-Syntax, und hybride Suche kommt im
Block erst am Ende.

**Antworten:** `qwen3:8b` (5,2 GB) über die Python-Bibliothek `ollama`, ohne Thinking, Temperatur 0.
Mit dem Start-Prompt („Beantworte die Frage mithilfe dieser Texte“) erfand das Modell im Lauf vom
11. November 2026 nichts Grobes: Bei Kosten und Raum schrieb es, die Texte enthielten dazu keine
Informationen, jedes Mal anders formuliert. Beim Zertifikat antwortete es „Nein, im Text wird nicht
erwähnt, dass am Schluss ein Zertifikat verliehen wird.“, beim vegetarischen Essen ähnlich mit
„Nein, …“. Aufgabe 3 baut auf diesem „Nein“ und auf den wechselnden Formulierungen auf. Zu „Was
macht man in Übung 4?“ antwortete es ohne Bonus „Die gegebenen Texte erwähnen keine Informationen
über Übung 4.“ (gefunden: Übung 9 und 5), mit Bonus 0,2 „In Übung 4 „Tokenizer“ lernst du, wie
Sprachmodelle Text in Token zerlegen. …“ Die Lösung zum Prompt bestand die Prüfung in zwei
Durchgängen.

**Zeiten:** Einbetten der 24 Texte 1,9 s samt Laden des Modells, eine Suche unter 0,1 s, eine
Antwort von `qwen3:8b` 2,5 bis 5 s, die erste mit Laden des Modells 9 s, die Prüfzelle zu den
Übungsnummern mit 40 Fragen 0,8 s beim ersten Mal, danach sofort, die Prüfzelle zum Prompt mit sechs
Fragen 4 bis 10 s, das ganze Notebook mit *Run All* 34 s.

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
  Embeddings genaue Bezeichner wie Fehlercodes verfehlen; Grundlage für Aufgabe 4, im Deck auf der
  Folie „Nicht jede Frage braucht eine Vektorsuche“)
