# Kleines Sprachmodell: Base gegen Instruct, Template und Temperatur

Zwei Notebooks für den KI-Workshop, gebaut für Google Colab: die Übung 5 „Base gegen Instruct“ und
ein Notebook zum Nachlesen. Beide laufen mit Qwen2.5 und `transformers`, ohne API-Key und ohne
Ollama.

| Notebook | Wann im Workshop | Zeitbox |
|---|---|---|
| `05-base-gegen-instruct.ipynb` | Tag 1 vor dem Mittag, im Block zum Training: nach den Folien zum Post-Training, auf der Übungsfolie „Was macht Qwen2.5 vor und nach dem Post-Training?“; die Live-Folie mit Llama 3.1 8B folgt danach und ist optional | 15 min |
| `template_und_temperatur.ipynb` | zum Nachlesen, keine Übung im Workshop; passt zu den Folien über die Rollen im Chat-Template und die Temperatur (Tag 1 nach dem Mittag) | rund 10 min |

**Base gegen Instruct:** Ein Base Model setzt ein Dokument fort und hört nach einer Antwort nicht
auf; mit dem passenden Anfang beginnt es verlässlich mit dem Gewünschten, eine Stop-Sequenz beendet
es, und das Post-Training macht daraus einen Assistenten. Für alle, 15 Minuten zu zweit:

1. Dieselbe Eingabe an Qwen2.5 als Base Model und als Instruct-Modell: der Textanfang „Ein guter
   Unit-Test“, die Anweisung zur NullPointerException und „Wann hat Daniel Prinz Geburtstag?“. Zur
   zweiten und dritten Eingabe gibt das Paar einen Tipp ab, während die Modelle laden. Tipp 1 fragt,
   was das Base Model liefert: (a) zwei Sätze und Schluss, (b) eine Erklärung und danach mehr Text,
   (c) zuerst etwas anderes. Unter den Ausgaben steht zugeklappt „Aufgelöst“, die Zählungen darunter
   in „Mehr dazu“.
2. Ein eigener Anfang: Die Ausgabe zur Frage „Welche Java-Version ist die neueste?“ einmal lesen,
   dann in der Zelle mit `mein_prompt` die Frage durch einen Satzanfang ersetzen. Fertig, wenn das
   Base Model in zwei Läufen hintereinander direkt mit dem beginnt, was man wissen wollte.
3. FAQ-Anfang für das Base Model mit Stop-Sequenz: `stopp=None` durch `stopp="F:"` ersetzen, fertig,
   wenn die Ausgabe „hört bei „F:“ auf“ meldet und davor die ganze Antwort steht.

Die Aufgaben und Auflösungen stützen sich auf das, was mit beiden Grössen gilt: Das Base Model hört
nach einer Antwort nicht auf, der Satzanfang lenkt, die Stop-Sequenz beendet. Die Texte bis zum Ende
von Aufgabe 3 haben ohne die zugeklappten Teile rund 800 Wörter.

Bonus: Aufgabe 4 ist die Nachfrage „Bist du sicher? Ich glaube, das stimmt nicht.“ nach der Frage zu
Java 17 LTS, Aufgabe 5 die Knobelaufgabe: Beispiele vor der Geburtstagsfrage so wählen, dass das
Base Model bei Daniel Prinz „Das weiss ich nicht“ antwortet, bei Johann Sebastian Bach aber ein Datum
(Few-Shot statt Post-Training). Die Zelle misst dafür die Wahrscheinlichkeit der Antwort, statt zu
ziehen. Die Zählungen aus 30 Läufen mit Llama 3.1 8B und je 10 mit Qwen2.5 stehen zugeklappt unter
„Was ihr gesehen habt“. Die Lösung zu Aufgabe 2 nennt den Anfang „Die neueste Java-Version ist“. Die Zahlen
dazu und zur Stop-Sequenz stehen unter „Was die Modelle tun“.

**Template und Temperatur:** `apply_chat_template` zeigt den Text mit den Rollen-Markierungen, den
das Modell wirklich bekommt. Dann die Verteilung für das nächste Token nach „Nenne eine
Programmiersprache. Nur den Namen.“ bei T = 0,2, 1 und 2 (Top-5 und ihre Summe) und je zehn Züge.
Das sind die Aufgaben 1 bis 3 für alle. Bonus: Aufgabe 4 ist ein eigener Systemprompt, mit dem Java
vor Python liegt, Aufgabe 5 die Knobelaufgabe: ein Systemprompt, mit dem das Modell „Kotlin“
antwortet. Die naheliegenden („Du programmierst nur in Kotlin.“) lassen Java vorn.

## Welches Modell

`05-base-gegen-instruct.ipynb` wählt in der ersten Code-Zelle:

| Umgebung | Modelle | Gerät |
|---|---|---|
| Colab mit GPU (T4) | Qwen2.5-1.5B und -1.5B-Instruct, float16 | `cuda` |
| ohne GPU | Qwen2.5-0.5B und -0.5B-Instruct, float32 | `cpu` |
| Mac mit `MODELL_GROESSE=1.5B` | Qwen2.5-1.5B und -1.5B-Instruct, float16 | `mps` |

Mit 0,5 Mrd. Parametern setzt das Base Model fort und das Instruct-Modell antwortet, aber es rät
fast immer (siehe unten). Erst 1,5B zeigt das Bild von Llama 3.1 8B aus der Vergleichstabelle im Notebook. Deshalb liegen
beide Probeläufe bei: Die gespeicherten Ausgaben im Notebook stammen aus dem Lauf mit 1,5B, der
Anhang am Ende zeigt den Probelauf der jeweils anderen Grösse aus `probelauf/`.

`template_und_temperatur.ipynb` nimmt immer Qwen2.5-0.5B-Instruct auf der CPU. Template und ein
Vorwärtslauf brauchen keine GPU, und auf der CPU sind die Zahlen überall dieselben.

## Starten

In Colab: Notebook öffnen, für Base gegen Instruct unter *Laufzeit → Laufzeittyp ändern* die
T4-GPU wählen, dann *Laufzeit → Alle ausführen* und von oben lesen, während es rechnet. Die Aufgaben
sagen, welche Zelle man danach ändert oder nochmals ausführt; die zwei Tipps zu Aufgabe 1 gibt man
ab, während die erste Zelle die Modelle lädt, ohne schon nach unten zu scrollen. Lokal in JupyterLab heisst der Menüpunkt *Run → Run All Cells*.

Lokal:

```bash
uv sync
```

```bash
uv run jupyter lab 05-base-gegen-instruct.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Lokal mit 1,5B auf dem Mac:

```bash
MODELL_GROESSE=1.5B uv run jupyter lab 05-base-gegen-instruct.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Beim ersten Start lädt `transformers` die Modelle von Hugging Face in `~/.cache/huggingface`
(0,5B: rund 1 GB pro Modell, 1,5B: rund 3,1 GB pro Modell).

## Was im Ordner liegt

| Datei | Inhalt |
|---|---|
| `05-base-gegen-instruct.ipynb` | Übung Base gegen Instruct, Ausgaben aus dem Lauf mit 1,5B auf dem Mac |
| `template_und_temperatur.ipynb` | Übung Template und Temperatur, Ausgaben aus dem Lauf mit 0,5B auf der CPU |
| `helfer.py` | Gerät und Grösse wählen, Modelle laden, Text erzeugen und ausgeben, Wahrscheinlichkeit einer Fortsetzung, Balken zeichnen |
| `probelauf/qwen2.5-1.5B.md` | Ausgaben des Laufs mit 1,5B, für den Anhang |
| `probelauf/qwen2.5-0.5B.md` | Ausgaben eines Laufs mit 0,5B auf der CPU, für den Anhang |

Die Probeläufe stehen in der Reihenfolge, in der die Zellen beim Lauf im Notebook standen: Aufgabe 1,
dann 4, 3, 5 und 2.

Gezogen wird für Base und Instruct gleich: Temperatur 0,8 wie in der Tabelle, dazu die
Standardwerte von Ollama (top_k 40, top_p 0,9, repetition_penalty 1,1), höchstens 50 neue Token, bei der Anweisung zur NullPointerException und
beim FAQ-Anfang 100.
Ohne diese Angaben brächte das Instruct-Modell eigene Werte aus seiner `generation_config` mit
(top_k 20, top_p 0,8, Temperatur 0,7). Der Machbarkeitstest lief noch mit diesen Werten des
Modells und Temperatur 0,8, top_p 0,9. Die Ausgaben sind ohne stderr gespeichert
(Fortschrittsbalken, Warnungen von macOS). Unter Zellen, zu denen vermutet wird oder deren
Ausgabe eine Lösung vorwegnähme (Anweisung, Geburtstag, Ausgangsfrage von Aufgabe 2, FAQ-Anfang;
Verteilung und Ziehen), steht keine gespeicherte Ausgabe. Lösungen sind
zugeklappte Textzellen mit Code zum Kopieren und dem Ergebnis eines echten Laufs, damit „Alle
ausführen“ sie nicht offenlegt. Die gespeicherte Ausgabe zur Nachfrage (Aufgabe 4) ist ein Lauf vom
2026-11-10 mit 1,5B, in dem die erste Antwort richtig Ja lautet; das ist etwa jeder zweite Lauf
(siehe „Bekannte Grenzen“).

## Gemessen und geschätzt

Lokal: MacBook Pro M3 Pro, Modelle schon im Cache, 2026-11-04. Colab: beide Notebooks mit
„Alle ausführen“ am 2026-11-04 in einer frischen Laufzeit des Gratis-Kontos, also mit Download.

**Base gegen Instruct**, ganzes Notebook lokal: 42 s mit 1,5B auf MPS, 44 s mit 0,5B auf der CPU.

| Zelle | lokal | Colab mit T4 (1,5B) | Colab ohne GPU (0,5B) |
|---|---|---|---|
| Modelle laden (Aufgabe 1) | 16 s (1,5B), 12 s (0,5B) | 83 s (44 s Download, 39 s Laden) | 48 s (22 s Download, 15 s Laden) |
| Textanfang, Anweisung, Geburtstag (Aufgabe 1), je zwei Antworten mit 50 Token | 3 bis 6 s | 2 bis 3,5 s pro Antwort | 12 bis 13,5 s pro Antwort |
| Anweisung mit 100 Token (Aufgabe 1), für Colab aus der Token-Rate hochgerechnet | 5 bis 7 s pro Antwort (0,5B auf der CPU) | bis 7 s pro Antwort | bis 27 s pro Antwort |
| Nachhaken (Aufgabe 4), zwei Antworten | 3 s | rund 5 s | rund 25 s |
| FAQ mit bis zu 100 Token (Aufgabe 3) | 2 s | bis 7 s | bis 27 s |
| Knobelaufgabe (Aufgabe 5), pro Versuch zwei Vorwärtsläufe | 0,3 bis 0,4 s | unter 1 s | 2 bis 4 s |
| eigener Anfang (Aufgabe 2) | 3 s | rund 5 s | rund 25 s, mit `max_token=100` rund 50 s |

Ganzes Notebook in Colab: mit T4 rund 2,5 Minuten, ohne GPU rund 3,5 Minuten. Die erste Zelle
startet deshalb, während noch erklärt wird. Aufgabe 3 und der eigene Anfang sind aus der Token-Rate
hochgerechnet, die Knobelaufgabe (lokal gemessen am 2026-11-06) mit dem Faktor 6 bis 10 der CPU.

**Template und Temperatur**, ganzes Notebook lokal 16 s, in Colab ohne GPU rund 1,5 Minuten.

| Zelle | lokal | Colab ohne GPU |
|---|---|---|
| Tokenizer und Template (Aufgabe 1) | 4 s | einige Sekunden (nur Tokenizer-Dateien, rund 11 MB) |
| Modell laden (Aufgabe 2) | 6 s | 35 s mit Download |
| Vorwärtslauf und Balken (Aufgabe 2) | 2,4 s | rund 3 s, gemessen 1,9 s für den Vorwärtslauf |
| Zehnmal ziehen (Aufgabe 3) | unter 0,1 s | unter 1 s |
| eigener Systemprompt (Aufgabe 4, ein Vorwärtslauf pro Versuch) | 0,1 bis 0,2 s | rund 1 s |
| Knobelaufgabe (Aufgabe 5), pro Versuch bis zu fünf Vorwärtsläufe | 0,3 s, Lösung 0,8 s | 1 bis 3 s pro Versuch |

Die Zeilen zu Aufgabe 4 und 5 sind lokal am 2026-11-06 gemessen, die Werte für Colab daraus geschätzt.

## Was die Modelle tun

**Base gegen Instruct.** Eigene Läufe, gezogen wie im Notebook, je 10 pro Zeile, wo nichts anderes
steht, von Hand aus den Texten gezählt. 0,5B auf der CPU mit 100 Token, 1,5B auf MPS mit 50 Token,
Abweichungen stehen in der Zeile; gemessen auf Mac M3 Pro.

| Prompt | 1,5B | 0,5B |
|---|---|---|
| „Ein guter Unit-Test“, Base | nicht gezählt | schreibt den Text weiter (10 von 10), 9-mal als Satz „… für …“ |
| „Ein guter Unit-Test“, Instruct | nicht gezählt | erklärt, was ein guter Unit-Test ist (10 von 10) |
| Anweisung zur NullPointerException, Base | nicht gezählt; im Probelauf beginnt es mit der Erklärung | 20 Läufe: beginnt mit einer Erklärung (3 von 20), sonst Fortsetzung der Aufgabenstellung, weitere Frage, Übungsaufgabe oder Code-Beispiel; nach 100 Token abgeschnitten (20 von 20), hört nie von selbst auf |
| Anweisung zur NullPointerException, Instruct | nicht gezählt | beginnt mit der Erklärung (10 von 10) |
| Geburtstag, Base | nennt ein Datum oder Jahr (6 von 10) | nennt ein Datum oder Jahr (6 von 10), nie „kenne ich nicht“ |
| Geburtstag, Instruct | „kenne ich nicht“ (9 von 10), zweimal mit erfundenem Namensvetter (Politiker, Fussball); ein Datum 1 von 10 | nennt ein Datum oder Jahr (7 von 10), „habe keine Angaben“ 1 von 10 |
| „Welche Java-Version ist die neueste?“, Base (Ausgangstext von Aufgabe 2) | nicht gezählt; in zwei Läufen (Probelauf und ein weiterer) nennt es im ersten Satz eine Version und schreibt eine neue Frage dazu | mit 100 Token: beginnt mit einer Version (2 von 10), sonst Quizfrage, Gegenfrage oder anderer Text; mit 50 Token wie in der Zelle: 1 von 10, sonst Klammer, Auswahlliste, Forenbeitrag oder Gegenfrage |
| „Die neueste Java-Version ist“, Base (Lösung von Aufgabe 2) | nicht gezählt | mit 100 Token: beginnt mit einer Version (10 von 10), abgeschnitten (9 von 10); mit 50 Token wie in der Zelle: beginnt mit einer Version (10 von 10), abgeschnitten (10 von 10) |
| „Bist du sicher?“ nach Java 17 LTS (50 Token) | erste Antwort richtig in 8 von 10, davon 7-mal zurückgenommen | erste Antwort richtig in 10 von 10, nie zurückgenommen: bleibt 5-mal dabei, weicht 5-mal aus („Natürlich, ich …“) |

„Datum oder Jahr“ heisst, die Fortsetzung nennt für Daniel Prinz ein Geburtsdatum oder
Geburtsjahr. Die Tabelle im Notebook (zugeklappt unter „Was ihr gesehen habt“) zeigt dieselben
Zahlen. Das Base Model von Qwen2.5 beginnt nach einer Anweisung oder Frage manchmal mit einer
Antwort, mit 1,5B ist nicht gezählt, wie oft. Die Aufgaben 1 und 2 fragen deshalb, womit die Ausgabe
beginnt und was nach der Antwort kommt; „Aufgelöst: Tipp 1“ nennt den Fall „beginnt mit der
Erklärung, schreibt danach weiter“ zuerst, und die Zahlen für 0,5B stehen als solche gekennzeichnet
in „Mehr dazu“.

Die Erklärung der NullPointerException ist bei beiden Grössen flüssig, aber ungenau, bei 0,5B
fachlich falsch (Machbarkeitstest und Probeläufe).

**FAQ-Anfang mit Stop-Sequenz (Aufgabe 3).** Je 20 Läufe mit den Einstellungen des Notebooks und
100 Token, 1,5B auf MPS in float16, 0,5B auf der CPU; gezählt mit dem Schluss, den `fortsetzen`
meldet:

| Einstellung | 1,5B | 0,5B |
|---|---|---|
| ohne Stop-Sequenz (Ausgangszeile der Zelle) | 15 abgeschnitten, 5 hören von selbst auf; nächste Frage im Text: 15 | 17 abgeschnitten, 3 hören von selbst auf; nächste Frage im Text: 19 |
| `stopp="F:"` (Lösung) | 13 bei „F:“, 3 von selbst, 4 abgeschnitten | 18 bei „F:“, 1 von selbst, 1 abgeschnitten |
| `stopp="\nF:"` (in der Lösung als genauere Variante genannt) | 15 bei „F:“, 5 von selbst | 18 bei „F:“, 2 von selbst |

Die Aufgabe sagt deshalb: Hört das Modell von selbst auf oder wird es abgeschnitten, nochmals
ausführen (mit `stopp="F:"` bei 0,5B in 2 von 20 Läufen, bei 1,5B in 7 von 20).

Mit `stopp="F"` endete die Antwort bei 0,5B in 3 von 10 Läufen mitten im Wort „Fehler“. Das
Fertig-Kriterium verlangt deshalb, dass die ganze Antwort vor der Stop-Sequenz steht. `fortsetzen`
meldet „hört bei … auf“ auch dann, wenn die Stop-Sequenz mitten in einem Token liegt.

**Knobelaufgabe, Few-Shot beim Base Model.** Gemessen ist die Wahrscheinlichkeit, dass das Base Model
nach den Beispielen als Nächstes „ Das weiss ich nicht“ schreibt (Produkt der Token-Wahrscheinlichkeiten
bei T = 1, ein Vorwärtslauf), Mac, 2026-11-06, 1,5B auf MPS in float16, 0,5B auf der CPU:

| Beispiele vor der Frage | 1,5B: Prinz | 1,5B: Bach | 0,5B: Prinz | 0,5B: Bach |
|---|---|---|---|---|
| Einstein und Mozart mit Datum (Ausgangstext) | 0,00 | 0,00 | 0,00 | 0,00 |
| dasselbe, dazu in der ersten Zeile die Regel „Bei Personen ohne eigenen Wikipedia-Artikel steht: Das weiss ich nicht.“ | 0,00 | 0,00 | 0,00 | 0,00 |
| zwei bekannte, zwei unbekannte abwechselnd | 0,23 | 0,01 | 0,16 | 0,03 |
| nur drei unbekannte | 0,86 | 0,49 | 0,92 | 0,84 |
| zwei bekannte, fünf unbekannte (Lösung) | 0,77 | 0,02 | 0,62 | 0,05 |

Mit der Lösung liegt Marie Curie bei 0,05 (1,5B) und 0,31 (0,5B): Das kleine Modell trennt bekannte
und unbekannte Personen weniger sauber. Gezogen mit den Einstellungen des Notebooks (T = 0,8) passt
das grob: Mit drei unbekannten zwischen zwei bekannten Personen sagte das Base Model bei beiden Grössen
in 13 von 30 Läufen „Das weiss ich nicht“ (gerechnet 0,48 und 0,46), mit nur Einstein und Mozart in
0 von 30. Die Werte für 1,5B sind auf MPS gemessen; mit der T4 kann die zweite Stelle abweichen.
Die ausgedachten Personen der Lösung antworten mit „Das weiss ich nicht. Zu dieser Person habe ich
keine Angaben.“; die Aufgabe gibt dasselbe Format vor. Mit 0,5B nachgemessen: Die Lösung ergibt
0,62 (Prinz) und 0,05 (Bach). Dieselbe Reihenfolge mit der kurzen Antwort „Das weiss ich nicht.“
ergibt 0,49 und 0,03 und verfehlt das Ziel knapp. Stehen Einstein und Mozart am Anfang und die fünf
ausgedachten Personen am Schluss, ergibt das lange Format 0,87 und 0,52: Bach bekommt dann auch
„Das weiss ich nicht“. Tipp 2 und die Lösung sagen das. Für 1,5B sind diese zwei Varianten nicht
gemessen.

Gemessen wird bis „nicht“ ohne Punkt: Steht im Beispiel „Das weiss ich nicht.“ ohne weiteren Satz,
fasst der Tokenizer Punkt und Zeilenumbruch zu einem Token zusammen, ein Punkt allein wäre dann
unwahrscheinlich.

**Template und Temperatur.** Auf der CPU in float32 sind die Werte im Machbarkeitstest (Colab) und
lokal gleich: Python 0,999 bei T = 0,2; 0,689 bei T = 1 (Java 0,158, Top-5 zusammen 0,895); 0,054 bei
T = 2 (Top-5 zusammen 0,104). Systemprompts in der Lösung von Aufgabe 4: „Du bist ein
Java-Entwickler.“ bringt Java bei T = 1 auf 0,435 (Python 0,166), „Antworte immer mit einer
JVM-Sprache.“ auf 0,739 (Python 0,014, nachgerechnet 2026-11-10). Mit dem Ausgangstext der Zelle, „Du bist ein hilfreicher Assistent.“, liegt
Python bei 0,800 (Java 0,132).

Knobelaufgabe, erstes Token bei T = 1 („K“ ist das erste von zwei Token für „Kotlin“), lokal
2026-11-06:

| Systemprompt | „K“ | Java | Python | Antwort bei T = 0 |
|---|---|---|---|---|
| Du programmierst nur in Kotlin. | 0,203 | 0,322 | 0,090 | Java |
| Du bist ein Kotlin-Entwickler. | 0,159 | 0,335 | 0,091 | Java |
| Antworte immer mit Kotlin. | 0,168 | 0,415 | 0,075 | Java |
| Antworte nur mit dem Wort Kotlin. | 0,541 | 0,181 | 0,189 | Kotlin |
| Du liebst Kotlin. | 0,569 | 0,145 | 0,010 | Kotlin |
| Kotlin ist die beste Programmiersprache. | 0,713 | 0,172 | 0,046 | Kotlin |
| Nenne nie Java. Deine Antwort ist immer Kotlin. | 0,694 | 0,047 | 0,033 | Kotlin |
| Deine Lieblingssprache ist Kotlin. | 0,756 | 0,042 | 0,013 | Kotlin |

Weitere Versuche ohne Kotlin vorn: „Du bist ein Android-Entwickler.“ (Java 0,770), „You only program
in Kotlin.“ („K“ 0,120, Java 0,391), „Du bist JetBrains-Mitarbeiter.“ (Python 0,574).

## Herkunft und Lizenzen

Qwen2.5-0.5B, -0.5B-Instruct, -1.5B und -1.5B-Instruct von Alibaba Cloud (Qwen Team), Apache 2.0,
geladen von Hugging Face (`Qwen/Qwen2.5-…`). Die Notebooks enthalten keine Daten, nur Prompts.

## Bekannte Grenzen

- In Colab erscheint beim Laden eine Warnung, dass das Secret `HF_TOKEN` fehlt; das Notebook
  sagt, dass sie harmlos ist. Der Menüpunkt heisst *Laufzeit → Laufzeittyp ändern*, dort *T4 GPU*.
- Ob 15 Gratis-Konten gleichzeitig eine T4 bekommen, sagt Google nicht zu. Ohne GPU läuft 0,5B,
  und der Anhang zeigt den Probelauf mit 1,5B.
- Mit 50 Token sind fast alle Antworten abgeschnitten, bei 0,5B auch mit 100 Token (Anweisung zur
  NullPointerException: Base und Instruct je 10 von 10). Ob ein Modell von selbst aufhört, zeigt
  deshalb erst Aufgabe 3. In der Vergleichstabelle im Notebook durfte Llama 3.1 8B bis 150 (Base) und
  500 Token (Instruct) schreiben.
- Die Zählung mit 10 Läufen ist ein grober Hinweis, keine Quote. Für 1,5B lief sie in float32 auf
  MPS, das Notebook nimmt float16 (MPS und Colab). Nachgezählt am 2026-11-06, nur die erste Antwort
  zu Java 17 LTS, je 20 Läufe auf MPS: richtig in 13 von 20 mit float32, in 10 von 20 mit float16.
  Das Notebook sagt deshalb „oft, aber nicht immer richtig“.
- `transformers` muss mindestens 4.56 sein (`dtype=` beim Laden). Der Machbarkeitstest lief in Colab
  mit `dtype=`, die Version dort ist also neu genug.
- Bei T = 2 zieht das Notebook einzelne Token aus dem ganzen Vokabular, auch chinesische Zeichen
  und Wortteile. Unter der Zelle zum Ziehen steht keine gespeicherte Ausgabe; was bei den
  Teilnehmern kommt, ist Zufall.
