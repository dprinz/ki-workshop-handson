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
| für alle | 3 XOR mit einer Hidden Layer | Bias von h₂ und ein Gewicht des Ausgangs eintragen, bis 4 von 4; eine Grafik zeigt, was noch fehlt |
| Bonus | 4 Das Neuron selbst schreiben | Funktion `neuron` mit Schleife über `zip` |

Aufgabe 2 und 3 tragen die Aussage der Übung. Ganz unten steht zugeklappt „Python zum Nachlesen“
mit sechs Unterschieden zu Java (Variablen ohne Typ, Einrückung, Listen und Slices, `for` und
`range`, `def` mit Defaultwerten, f-Strings); nur Aufgabe 4 braucht es.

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

In Colab braucht es nichts ausser dem Notebook: NumPy und Matplotlib sind dort installiert, Daten gibt
es keine.

## Was im Ordner liegt

| Datei | Inhalt |
|---|---|
| `02-python-am-neuron.ipynb` | das Notebook |
| `pyproject.toml`, `uv.lock` | Python 3.12, JupyterLab, NumPy, Matplotlib |

Alle Prüfungen stehen in einer zugeklappten Zelle direkt unter Aufgabe 1; sie meldet „✓ Prüfungen
geladen“. Falsche Eingaben melden die Prüfungen als Satz statt als Traceback, etwa ein Komma
statt des Dezimalpunkts („h2 hat 4 Zahlen statt 3“) oder einen Text statt einer Zahl.

- `zeige_neuron` und `pruefe_vermutung` (Aufgabe 1) rechnen das Neuron Zeile für Zeile vor.
  Solange `vermutung = None` dasteht, verrät die Zelle das Ergebnis nicht.
- `pruefe_ein_neuron` (Aufgabe 2) setzt ✓ oder ✗ vor jede der vier XOR-Zeilen und zählt die
  eigenen Kombinationen. Nach der dritten rechnet sie alle Kombinationen von −5 bis 5 in
  Schritten von 0.5 durch und zeigt das beste Ergebnis; Anzahl und Ergebnis werden zur Laufzeit
  berechnet.
- `pruefe_netz` (Aufgabe 3) zeigt pro XOR-Zeile h₁, h₂ und y und gibt einen Hinweis, welche Zahl
  noch nicht stimmt. Sie prüft nur die vier Zeilen, andere passende Gewichte gelten auch.
  Darunter zeichnet sie zwei Felder, wie im XOR-Beispiel bei Goodfellow et al., *Deep Learning*,
  Abschnitt 6.1. Links die vier XOR-Zeilen als Punkte über x₁ und x₂ (petrol soll 1 geben,
  grün 0) mit den Grenzen von h₁ und h₂, rechts dieselben Punkte an den Werten von h₁ und h₂,
  also so, wie der Ausgang sie sieht, mit der Grenze von `y`. Grau ist in beiden die Fläche, auf
  der `y` eine 1 meldet, ein Ring markiert jeden falschen Punkt. Links sieht man, ob die Linie
  von h₂ schon richtig liegt, rechts, ob `y` h₂ schon nutzt.
- `pruefe_neuron` (Aufgabe 4) rechnet die Funktion `neuron` mit vier Fällen durch und meldet
  eine abstürzende Funktion als ✗-Zeile.

Gespeicherte Ausgabe hat nur die Zelle von Aufgabe 4; sie zeigt das unfertige Gerüst („2 von 4
Fällen richtig“). Die Zellen der Aufgaben 1 bis 3 sind leer, damit keine Ausgabe eine Vermutung
vorwegnimmt. Vor den Lösungen der Aufgaben 3 und 4 liegen zugeklappte Tipps.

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
