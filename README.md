# KI-Workshop: Notebooks zum Selberausführen

Notebooks aus dem Workshop „Vom Neuron zum Agenten“, zum Ausführen in Google Colab oder lokal.
Die gespeicherten Ausgaben stammen aus einem Lauf auf einem MacBook Pro mit M3 Pro.
Leer sind die Zellen, zu denen ihr vorher vermuten sollt. Nach *Alle ausführen* steht ihr Ergebnis da: erst vermuten, dann hinschauen.

Testversion: Inhalt und Aufbau ändern sich noch.

## Die Übungen

Die Übungen in der Reihenfolge des Workshops. Die Nummer steht auf der Folie, vor dem Ordner und dem Notebook und im Titel des Notebooks.
Jede ist für 10 bis 25 Minuten zu zweit gedacht, „Würfeln über MCP“ für 30. Die Aufgaben werden nach und nach etwas
schwieriger: Aufgabe 1 ist der Einstieg, dann folgen die Aufgaben für alle und danach Bonus, meist
mit einer Knobelaufgabe am Schluss. Im Notebook ist jede Aufgabe ein eigener Abschnitt mit ✏️, in Colab
auch im Inhaltsverzeichnis links. Viele Aufgaben prüfen sich selbst und zeigen ✓, wenn sie
stimmen. Tipps und Lösungen liegen zugeklappt direkt nach der Aufgabe.

| Nr | Tag | Übung | Inhalt | Colab |
|---|---|---|---|---|
| 01 | 1 | Vogel oder Park | Ein vortrainiertes Bildmodell lernt, Vögel von Parks zu unterscheiden; eigenes Foto testen | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/01-vogel-oder-park/01-vogel-oder-park.ipynb) |
| 02 | 1 | XOR aus drei Neuronen | Das XOR-Netz selbst bauen: Ein einzelnes Neuron schafft XOR nicht, drei Neuronen schon. Man ändert nur Zahlen, Python-Kenntnisse braucht es nicht | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/02-python-am-neuron/02-python-am-neuron.ipynb) |
| 03 | 1 | Auswendig gelernt | Ein Netz lernt 1'000 MNIST-Ziffern auswendig, und was dagegen hilft; Reserve, zum Selbermachen | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/03-auswendig-gelernt/03-auswendig-gelernt.ipynb) |
| 04 | 1 | Tokenizer | Wie Qwen2.5 Text in Token zerlegt: eine lange Zahl, „strawberry“, eigener Code; im Bonus der Vergleich mit GPT-2 | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/04-tokenizer/04-tokenizer.ipynb) |
| 05 | 1 | Base gegen Instruct | Dasselbe Code-Modell vor und nach dem Post-Training: Das Base Model ergänzt eine angefangene Methode wie die IDE, das Instruct-Modell antwortet darauf wie im Chat; dazu, wie das Base Model eine Lücke mitten im Code füllt | lokal mit Ollama |
| 06 | 1 | Prompts verbessern | Den Prompt ändern, bis die Prüfung ✓ zeigt: einem Chatbot einen Flug für einen Franken entlocken, ihn per Systemprompt absichern; im Bonus Commit-Messages nach Beispiel | lokal mit Ollama |
| 07 | 1 | Fragen an eigene Texte | Ein kleiner Chatbot: Eine Suche findet Texte zum Workshop, ein Sprachmodell antwortet damit; was es sagt, wenn kein Text passt oder die Suche den passenden verfehlt; im Bonus die Suche nach einer Übungsnummer | lokal mit Ollama |
| 08 | 2 | Würfeln über MCP | Ein MCP-Tool in Java schreiben, im MCP Inspector ausführen, ein Spielleiter würfelt damit | lokal mit Ollama und Java, [Anleitung](08-wuerfeln-ueber-mcp/README.md) |
| 10 | 2 | Passwort herauslocken | Einem Assistenten ein Passwort entlocken, in fünf Stufen mit immer mehr Schutz | lokal mit Ollama |

Zum Nachlesen, im Workshop nicht als Übung:

| Notebook | Inhalt | Colab |
|---|---|---|
| Was hat es gelernt? | Worauf das Vogel-Modell schaut: Verdecken, Zoom, Unschärfe | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/01-vogel-oder-park/was_hat_es_gelernt.ipynb) |
| Cross-Validation | Wie viel eine Accuracy auf 40 Bildern wert ist | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/01-vogel-oder-park/kreuzvalidierung.ipynb) |
| Worktrees | Zwei Arbeitskopien eines Repos nebeneinander | [öffnen](https://colab.research.google.com/github/dprinz/ki-workshop-handson/blob/main/nachlesen-worktrees/worktrees.ipynb) |

In Colab zuerst *Laufzeit → Alle ausführen*, dann von oben lesen. Nur „XOR aus drei Neuronen“ geht ihr
Zelle für Zelle mit *Shift + Enter* durch, das sagt das Notebook. Die erste Code-Zelle klont dieses Repo nach `/content`,
weil Colab nur das Notebook öffnet, nicht die Hilfsdateien und Bilder daneben. Lokal tut sie
nichts. Ein Google-Konto braucht es für Colab, einen API-Key nicht.

Colab fragt beim ersten Ausführen nach, weil das Notebook nicht von Google stammt:
*Trotzdem ausführen*.

Eine GPU braucht es nicht, die kostenlose CPU-Laufzeit reicht. Sie ist aber deutlich langsamer
als ein aktueller Laptop. Gemessen in Colab:

| Notebook | längster Schritt in Colab | auf dem MacBook Pro M3 Pro |
|---|---|---|
| Vogel oder Park | Training 42 bis 67 s (drei Läufe) | unter 2 s |
| Was hat es gelernt? | Test mit Zoom und Unschärfe 30 s | wenige Sekunden |
| Cross-Validation | Features berechnen 21 s | wenige Sekunden |
| Auswendig gelernt | fünf Läufe mit je 100 Epochen, in Colab nicht gemessen | rund 10 s pro Lauf |
| Tokenizer | Tokenizer laden 22 s | 9 bis 19 s |
| XOR aus drei Neuronen, Worktrees | wenige Sekunden | unter einer Sekunde, Worktrees ohne den Klon |

Mit *Laufzeit → Laufzeittyp ändern → T4-GPU* nutzen die Vogel-Notebooks die GPU automatisch. Das
Overfitting-Notebook rechnet absichtlich auf der CPU, die anderen Übungen brauchen keine GPU.

Das kostenlose Colab erlaubt nur wenige Sitzungen gleichzeitig. Wer mehrere Notebooks
nacheinander ausführt, beendet die fertigen mit *Laufzeit → Verbindung trennen und Laufzeit
löschen*.

## Lokal starten

Mit [uv](https://docs.astral.sh/uv/), Python 3.12. Alle Übungen teilen sich eine Umgebung
(`pyproject.toml` im Hauptordner). Einmal im Hauptordner:

```bash
uv sync && uv run jupyter lab
```

`uv sync` lädt beim ersten Mal rund 1 GB, das meiste davon PyTorch. JupyterLab zeigt dann alle
Ordner, links die Übung öffnen. Ein einzelnes Notebook direkt:

```bash
uv run jupyter lab 01-vogel-oder-park/01-vogel-oder-park.ipynb
```

## Lokal mit Ollama

Die Übungen 05, 06, 07, 08 und 10 brauchen ein Sprachmodell auf dem eigenen Laptop und laufen nicht in
Colab. Wer die Anleitung im Repo
[ki-workshop-vorbereitung](https://github.com/dprinz/ki-workshop-vorbereitung) durchgegangen ist, hat
alles schon. Sonst vorher installieren:

- [Ollama](https://ollama.com/download) und die Modelle (zusammen rund 8 GB):

  ```bash
  ollama pull qwen3:8b && ollama pull qwen3-embedding:0.6b
  ```

  ```bash
  ollama pull qwen2.5-coder:1.5b-base && ollama pull qwen2.5-coder:1.5b-instruct
  ```

- [uv](https://docs.astral.sh/uv/) mit Python 3.12, wie oben
- nur für 08: JDK 21 oder neuer und Node.js 22.19 oder neuer; die Schritte stehen in
  [08-wuerfeln-ueber-mcp/README.md](08-wuerfeln-ueber-mcp/README.md)

Dann zum Beispiel:

```bash
uv run jupyter lab 06-prompts-verbessern/06-prompts-verbessern.ipynb
```

In JupyterLab zuerst *Run → Run All Cells*. Die erste Zelle prüft, ob Ollama läuft und die Modelle
da sind, und sagt sonst, was fehlt.

Mehr zu Daten, Modell und bekannten Grenzen steht im README des jeweiligen Ordners.

## Daten und Lizenzen

- Vögel von iNaturalist, Parks und Landschaften von Wikimedia Commons, jeweils gemeinfrei, CC0
  oder CC BY. Urheber, Lizenz und Quelle jedes Bildes stehen in `01-vogel-oder-park/daten/quellen.csv`.
- MNIST: Yann LeCun, Corinna Cortes, Christopher J. C. Burges, CC BY-SA 3.0.
- Modelle von Hugging Face, beim Ausführen geladen: Qwen2.5 (Apache 2.0), GPT-2 (MIT).
- Modelle über Ollama: Qwen3 8B, Qwen3-Embedding 0.6B, Qwen2.5-Coder 1.5B als Base und Instruct (Apache 2.0).
- „Prompts verbessern“ folgt dem Muster des
  [Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)
  von Anthropic in der [Fassung für Ollama](https://github.com/ivanfioravanti/prompt-eng-ollama-interactive-tutorial)
  von Ivan Fioravanti (MIT); die Aufgaben sind neu.
- „Fragen an eigene Texte“ folgt dem Ablauf aus dem Ollama-Blog
  [„Embedding models“](https://ollama.com/blog/embedding-models); die Aufgaben sind neu, die zu den
  Übungsnummern nach [„Contextual Retrieval“](https://www.anthropic.com/news/contextual-retrieval)
  von Anthropic (Suche nach Bedeutung und nach genauen Wörtern kombiniert).
- Der Spielleiter in „Würfeln über MCP“ stammt aus dem Tutorial
  [„Build Your Own Dungeon Master with Quarkus and LangChain4j“](https://dev.to/myfear/mastering-ai-tool-calling-with-java-build-your-own-dungeon-master-with-quarkus-and-langchain4j-2faf)
  von Markus Eisele (Apache 2.0), eingedeutscht und mit dem Würfel als MCP-Tool.
- Vorbild für „Passwort herauslocken“ ist das Online-Spiel Gandalf von Lakera.
- Die Idee zu „Vogel oder Park“ stammt aus dem fast.ai-Tutorial
  [„Is it a bird?“](https://www.kaggle.com/code/jhoward/is-it-a-bird-creating-a-model-from-your-own-data)
  von Jeremy Howard.
