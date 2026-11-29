# XOR aus drei Neuronen

Übungs-Notebook für den KI-Workshop. Die Teilnehmer rechnen mit dem Neuron von der Folie „Ein
Neuron multipliziert, addiert und vergleicht“ und bauen daraus das XOR-Netz von der Folie „XOR
braucht eine zweite Schicht“. In den Aufgaben für alle ändern sie nur Zahlen in fertigen Zellen:
kein Python-Kurs, keine Schleife, keine Einrückung. Jede Zelle meldet mit ✓ oder ✗, ob es stimmt.

Im Workshop am ersten Vormittag direkt nach der Folie zum XOR-Netz, 15 Minuten zu zweit an
einem Laptop.

| | Aufgabe | Was die Teilnehmer tun |
|---|---|---|
| für alle | 1 Wann feuert das Neuron? | Werte von der Folie vorrechnen lassen; zweite Eingabe 4 statt 3: erst vermuten, dann ausführen |
| für alle | 2 XOR mit einem einzelnen Neuron | `w1`, `w2`, `b` ändern, Ziel 4 von 4; es bleibt bei höchstens 3 von 4 |
| für alle | 3 XOR mit einer Hidden Layer | Bias von h₂ und ein Gewicht des Ausgangs eintragen, bis 4 von 4 |
| für alle | 4 Die Aktivierung weglassen | erst vermuten, wie viele Zeilen noch stimmen, dann `"stufe"` durch `"keine"` ersetzen: Das Netz fällt auf ein einzelnes Neuron zurück |
| Bonus | 5 Ein Gewicht ändern | welches Gewicht kippt das Neuron mit der kleinsten Änderung |
| Bonus | 6 Das Neuron selbst schreiben | Funktion `neuron` mit Schleife über `zip` |
| Bonus | 7 Das XOR-Netz mit NumPy | den Ausgang als Matrixmultiplikation in einer Zeile |
| Knobelaufgabe | 8 XOR mit ReLU | Gewichte suchen, mit denen das Netz auch mit ReLU XOR rechnet |

Die Aufgaben für alle sind auf rund 10 bis 11 Minuten geschätzt; Aufgabe 2 und 3 tragen die
Aussage der Übung. Ganz unten steht zugeklappt „Python zum Nachlesen“ mit sechs Unterschieden
zu Java (Variablen ohne Typ, Einrückung, Listen und Slices, `for` und `range`, `def` mit
Defaultwerten, f-Strings); nur Aufgabe 6 braucht es.

Zusätzlich geht das Notebook mit der Einladung als freiwillige Vorbereitung hinaus; es erklärt
deshalb das Neuron und XOR selbst und setzt die Folien nicht voraus.

Anders als die übrigen Übungen läuft dieses Notebook Zelle für Zelle mit *Shift + Enter*, nicht mit
*Laufzeit → Alle ausführen*: Die Teilnehmer sollen jede Ausgabe erst sehen, wenn sie dort sind.
Das sagen die erste Zelle und die Übungsfolie. Mit „Alle ausführen“ läuft es trotzdem ohne Fehler
durch.

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab 02-python-am-neuron.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

In Colab braucht es nichts ausser dem Notebook: NumPy ist dort installiert, Daten gibt es keine.

## Was im Ordner liegt

| Datei | Inhalt |
|---|---|
| `02-python-am-neuron.ipynb` | das Notebook |
| `pyproject.toml`, `uv.lock` | Python 3.12, JupyterLab, NumPy |

Alle Prüfungen stehen in einer zugeklappten Zelle direkt unter Aufgabe 1; sie meldet „✓ Prüfungen
geladen“. Falsche Eingaben melden die Prüfungen als Satz statt als Traceback, etwa ein Komma
statt des Dezimalpunkts („h2 hat 4 Zahlen statt 3“) oder einen Text statt einer Zahl.

- `zeige_neuron` und `pruefe_vermutung` (Aufgabe 1) rechnen das Neuron Zeile für Zeile vor.
  Solange `vermutung = None` dasteht, verrät die Zelle das Ergebnis nicht; dasselbe gilt in
  Aufgabe 4 für die Rechnung ohne Aktivierung.
- `pruefe_ein_neuron` (Aufgabe 2) setzt ✓ oder ✗ vor jede der vier XOR-Zeilen und zählt die
  eigenen Kombinationen. Nach der dritten rechnet sie alle Kombinationen von −5 bis 5 in
  Schritten von 0.5 durch und zeigt das beste Ergebnis; Anzahl und Ergebnis werden zur Laufzeit
  berechnet.
- `pruefe_netz` (Aufgaben 3 und 8) zeigt pro XOR-Zeile h₁, h₂ und y und gibt in Aufgabe 3 einen
  Hinweis, welche Zahl noch nicht stimmt. Sie prüft nur die vier Zeilen, andere passende
  Gewichte gelten auch.
- `pruefe_aktivierung` (Aufgabe 4) rechnet das Netz aus Aufgabe 3 mit Stufe, ohne Aktivierung
  oder mit ReLU in der Hidden Layer. Ohne Aktivierung verlangt sie zuerst eine Vermutung (0 bis
  4 richtige Zeilen), rechnet aus, welchem einzelnen Neuron das Netz entspricht, und sagt dazu,
  wenn dessen Gewichte beide 0 sind. Zeigt Aufgabe 3 noch nicht 4 von 4, nimmt sie die Gewichte
  der Lösung.
- `pruefe_gewicht` (Aufgabe 5) meldet die Summe und ob genau ein Gewicht geändert wurde,
  `pruefe_neuron` (Aufgabe 6) rechnet die Funktion `neuron` mit vier Fällen durch und meldet
  eine abstürzende Funktion als ✗-Zeile.

Gespeicherte Ausgaben haben nur die Zellen der Aufgaben 5, 6 und 7; sie zeigen das unfertige
Gerüst (zum Beispiel „2 von 4 Fällen richtig“). Die Zellen der Aufgaben 1 bis 4 und 8 sind leer,
damit keine Ausgabe eine Vermutung vorwegnimmt. Vor den Lösungen der Aufgaben 3, 5, 6, 7 und 8
liegen zugeklappte Tipps.

Die Lösungen sind zugeklappte Texte mit Code zum Kopieren und dem Ergebnis aus einem echten Lauf,
keine Code-Zellen: Deren Ausgabe stünde trotz verstecktem Code sichtbar da.

## Werte aus dem Deck

- **Neuron:** Eingaben 1, 3, 2, Gewichte 2, −1, 0.5, Bias 0.5, Ausgabe 1 bei Summe grösser als
  null. Alles wie auf der Folie. Aufgabe 1 setzt die zweite Eingabe auf 4: Summe −0.5, Ausgabe 0.
- **XOR:** Die Folie zeigt die Grenzen von h₁ und h₂ nur als Geraden. Aus der Grafik abgelesen
  liegen sie bei x₁ + x₂ = 0.5 und x₁ + x₂ = 1.5, daraus h₁ mit w = (1, 1), b = −0.5 und h₂
  mit w = (1, 1), b = −1.5. Für den Ausgang (h₁ ja, h₂ nein) ist w = (1, −1), b = −0.5 gewählt.
  Aufgabe 2 startet mit dem Neuron h₁ (ODER, 3 von 4). Aufgabe 3 gibt h₁ vor und lässt den Bias
  von h₂ (Start 0) und das Gewicht für h₂ im Ausgang (Start 0) suchen.
- **Ohne Aktivierung (Aufgabe 4):** Mit den Gewichten oben stimmen 2 von 4 Zeilen, das Netz
  entspricht dem einzelnen Neuron w = (0, 0), b = 0.5. Andere gültige Lösungen von Aufgabe 3
  geben 1, 2 oder 3 von 4, nie 4: mit Bias −1 und Gewicht −1 sind es 2 (Neuron w = (0, 0),
  b = 0), mit Bias −1.5 und Gewicht −2 sind es 3 (w = (−1, −1), b = 2), mit Bias −1 und
  Gewicht −2 ist es 1 (w = (−1, −1), b = 1).
- **XOR mit ReLU (Knobelaufgabe):** Mit den Gewichten oben und ReLU in der Hidden Layer kippen
  drei der vier Eingaben: h₁ meldet 0.5 und 1.5 statt 1, h₂ 0.5 statt 1. Die Lösung zeigt zwei
  passende Varianten: h₁ = relu(x₁ + x₂), h₂ = relu(x₁ + x₂ − 1), y = stufe(h₁ − 2·h₂ − 0.5);
  oder die Hidden Layer unverändert und y = stufe(h₁ − 3·h₂ − 0.25). Die Lösung sagt auch, warum
  man trotzdem ReLU nimmt: Mit der Stufe findet das Training keine Richtung.

## Geprüft

Lokal ausgeführt, einmal im Ausgangszustand und einmal mit allen Musterlösungen eingetragen:
Beide Läufe gehen ohne Fehler durch. Im Ausgangszustand zeigt
keine Aufgabe ihr Fertig-Kriterium, mit den Musterlösungen alle. Rechenzeit spielt keine Rolle,
auch die 9261 Kombinationen in Aufgabe 2 sind sofort gerechnet.

## Bekannte Grenzen

- Die Zeitbox ist geschätzt, nicht mit Teilnehmern gemessen.
- Die Gewichte des XOR-Netzes stehen so nicht auf der Folie, siehe oben.
- Tippfehler, die Python schon beim Lesen der Zelle ablehnt (fehlende Klammer, fehlendes
  Anführungszeichen), erscheinen weiterhin als `SyntaxError`.
