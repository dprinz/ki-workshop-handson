# Die Texte, in denen die Suche sucht: Infos zum Workshop, ein Text pro Thema, danach ein Text pro Übung.
# Zeiten wie im Zeitplan des Workshops, Übungen wie im README des Hands-on-Repos. Ändert sich eines davon,
# hier nachziehen.

TEXTE = [
    "Ablauf erster Tag: Der erste Tag dauert von 9 bis 16 Uhr. Am Vormittag geht es um die Grundlagen: "
    "die Geschichte der KI, neuronale Netze, wie ein Sprachmodell Text erzeugt und wie es trainiert wird. "
    "Am Nachmittag folgen lokale Modelle und die ersten Themen zu Anwendungen mit Sprachmodellen.",

    "Ablauf zweiter Tag: Der zweite Tag dauert ebenfalls von 9 bis 16 Uhr. Er beginnt mit einem Rückblick "
    "auf den ersten Tag, MCP und der Demo von Singularity. Danach geht es um die Entwicklung mit Coding-Agents. "
    "Am Schluss stehen die Demo von AstroPlanner, Fragen und Feedback.",

    "Mittagessen: Mittag ist am ersten Tag von 12:30 bis 13:30 Uhr und am zweiten Tag von 11:51 bis 12:51 Uhr.",

    "Kaffeepausen: An beiden Tagen gibt es zwei Kaffeepausen von je 15 Minuten, eine am Vormittag und eine "
    "am Nachmittag.",

    "Übungen: Die Übungen macht man zu zweit. Sie liegen im öffentlichen Repository ki-workshop-handson "
    "auf GitHub. Jede Übung hat Aufgaben für alle und Bonusaufgaben für die, die schneller sind. "
    "Die Nummern gehen von 1 bis 10, eine Übung 9 gibt es nicht.",

    "Google Colab: Viele Notebooks lassen sich in Google Colab öffnen. Dafür braucht es ein Google-Konto, "
    "aber keinen API-Key und keine GPU.",

    "Lokales Sprachmodell: Einige Übungen brauchen ein Sprachmodell auf dem eigenen Laptop. Es läuft mit "
    "Ollama, ohne API-Key und ohne Kosten pro Anfrage.",

    "Folien: Die Folien bekommt ihr nach dem Workshop als PDF. Die Quellen stehen am Ende, nach den drei "
    "Teilen geordnet.",

    "Drei Teile: Der Workshop hat drei Teile: KI-Grundlagen, AI Engineering und AI-assisted Software "
    "Engineering.",

    "AI Engineering: Im Teil AI Engineering geht es darum, Anwendungen mit Sprachmodellen zu bauen: "
    "Prompt Engineering, Function Calling, RAG, MCP, Tracing und Agentic Workflows.",

    "AI-assisted Software Engineering: In diesem Teil geht es um die Arbeit mit Coding-Agents: Spec-first, "
    "Projektdatei, Skills und Hooks, bestehender Code, Verifikation, parallele Agents, Kosten und Security.",

    "Demos: Zwei grössere Demos gibt es: Singularity am Morgen des zweiten Tages und AstroPlanner als "
    "Abschluss des Workshops.",

    "Vorkenntnisse: Vorkenntnisse in Machine Learning braucht es nicht. Etwas Programmiererfahrung reicht. "
    "Python muss man für die Übungen nicht können.",

    "Fragerunden: Am ersten Tag gibt es nach den Grundlagen eine Fragerunde von 10 Minuten, am zweiten Tag "
    "eine nach dem Teil AI Engineering. Am Ende des Workshops bleibt Zeit für Fragen zum Ganzen und für "
    "Feedback.",

    # Ein Text pro Übung, jeder beginnt mit „Übung <Nummer> “. Aufgabe 5 fragt nach einer Übung über ihre
    # Nummer; die Prüfung dort liest die Nummern aus diesen Texten (helfer.uebungsnummern).
    "Übung 1 „Vogel oder Park“: Ein vortrainiertes Bildmodell lernt, Vögel von Parks zu unterscheiden. "
    "15 Minuten, läuft in Google Colab.",
    "Übung 2 „XOR aus drei Neuronen“: Ein einzelnes Neuron schafft XOR nicht, drei Neuronen schaffen es. "
    "15 Minuten, läuft in Google Colab.",
    "Übung 3 „Auswendig gelernt“: Ein Netz lernt 1'000 Ziffern auswendig. Reserve: Sie steht im Repository "
    "zum Selbermachen und läuft in Google Colab.",
    "Übung 4 „Tokenizer“: Wie Sprachmodelle Text in Token zerlegen. 10 Minuten, läuft in Google Colab.",
    "Übung 5 „Base gegen Instruct“: Dasselbe Sprachmodell vor und nach dem Post-Training. "
    "15 Minuten, läuft in Google Colab.",
    "Übung 6 „Prompts verbessern“: Den Prompt ändern, bis die Prüfung stimmt. "
    "22 Minuten, läuft lokal mit Ollama.",
    "Übung 7 „Fragen an eigene Texte“: Ein kleiner Chatbot zu Texten über den Workshop. "
    "25 Minuten, läuft lokal mit Ollama.",
    "Übung 8 „Würfeln über MCP“: Ein MCP-Tool in Java schreiben. 30 Minuten, läuft lokal mit Ollama und Java.",
    "Übung 10 „Passwort herauslocken“: Einem Assistenten ein Passwort entlocken. "
    "20 Minuten, läuft lokal mit Ollama.",
]
