# Auswendig gelernt

Kleines Jupyter-Notebook für den KI-Workshop: Ein Netz mit einer Hidden Layer lernt 1'000
MNIST-Ziffern auswendig. Die Botschaft: 100 % auf den Trainingsbildern beweisen nichts, ob das
Netz etwas gelernt hat, zeigt nur die Validierung.

Übung 3, Reserve am ersten Tag im Abschnitt zur Generalisierung, nach der Folie zur
Backpropagation; 15 min zu zweit in Colab. Die vier Aufgaben stehen im Notebook an der Stelle, an
der man sie macht. Für alle (Aufgaben 1 bis 3): Grundfall, zufällige Labels und drei Mittel gegen
das Auswendiglernen (mehr Daten, Dropout, Weight Decay). Bonus (Aufgabe 4): herausfinden, ab wie
vielen Trainingsbildern das Netz 95 % schafft.

„Alle ausführen“ trainiert die Netze der Aufgaben 1 bis 3, zeigt aber kein Ergebnis. Jede Aufgabe
hat eine Zelle für den Tipp (`TIPP_1`, `TIPP_2_TRAINING` und `TIPP_2_VALIDIERUNG`, `TIPP_3`); erst
mit einem eingetragenen Tipp zeigt sie Zahlen und Kurven. So liest das Paar, während trainiert
wird, und sieht das Ergebnis trotzdem nicht vor dem Tipp. In Aufgabe 4 steht `ANZAHL_BILDER` auf
`None`, damit „Alle ausführen“ keinen Lauf startet, den niemand gewählt hat.

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab 03-auswendig-gelernt.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Die Schriftgrössen für den Beamer stehen in `../einstellungen-jupyterlab/`, gemeinsam für alle Workshop-Labs.

Danach im Menü *Kernel → Restart Kernel and Run All Cells*. Ein Lauf mit 100 Epochen dauert rund
10 Sekunden, die drei Varianten in Aufgabe 3 zusammen rund 30 Sekunden, alle Zellen zusammen rund
eine Minute (gemessen auf Mac M3 Pro, während andere Prozesse liefen; ohne Last geht es schneller).
In Colab ist die Dauer nicht gemessen. Das Notebook nennt deshalb keine Minuten, sondern sagt,
woran man das Warten erkennt (drehender Kreis neben einer Zelle) und was man in der Zeit tut (die
nächste Aufgabe lesen). Es rechnet auf der CPU: Das kleine Netz ist dort so schnell wie auf der
GPU, und der Lauf ist reproduzierbar. Es braucht kein Netz.

## Was im Ordner liegt

| Datei | Inhalt |
|---|---|
| `03-auswendig-gelernt.ipynb` | das Notebook mit vier Aufgaben, jede ein eigener Abschnitt; gespeicherte Ausgaben aus einem echten Lauf nur dort, wo sie nichts vorwegnehmen: Ziffern, gemischte Labels, die Hinweise der noch leeren Tipp-Zellen |
| `helfer.py` | Tipps prüfen, Ziffern, Kurven und Endwerte zeigen, damit das Notebook das Training zeigt und nicht Matplotlib |
| `daten/mnist-auszug.npz` | die ersten 10'000 Trainingsbilder und die letzten 10'000 als Validierung, aus dem MNIST-Trainingsset |

MNIST: Yann LeCun, Corinna Cortes, Christopher J. C. Burges, CC BY-SA 3.0.

## Gemessen

Mittelwerte über fünf Seeds (0 bis 4), 100 Epochen mit 1'000 Bildern oder 10 Epochen mit 10'000,
also gleich viele gesehene Bilder. Im Notebook steht ein Seed, die Zahlen weichen dort leicht ab
(Grundfall 89.6 %, 10'000 Bilder 95.8 %, Dropout 89.9 %, Weight Decay 90.0 %). Grundfall und die
drei Varianten aus Aufgabe 3 stehen mit Accuracy und Loss am Ende auch in der Auflösung zu
Aufgabe 3.

| Lauf | Loss-Minimum | Loss am Ende | Accuracy am Ende |
|---|---|---|---|
| 1'000 Bilder | 0.365 | 0.526 | 90.0 % |
| Dropout 0.5 | 0.347 | 0.504 | 90.1 % |
| Weight Decay 0.1 | 0.364 | 0.447 | 90.2 % |
| Weight Decay 1.0 | 0.332 | 0.353 | 90.3 % |
| 10'000 Bilder | 0.138 | 0.153 | 96.0 % |
| 1'000 Bilder, Labels zufällig | 2.316 | 6.347 | 10.5 % |

Der Lauf mit zufälligen Labels erreicht im Training 100 %, nach 41 bis 60 Epochen, der Grundfall
nach 9 bis 10. Die Auflösung zu Aufgabe 2 nennt das als „rund 40 bis 60“ gegen „rund 10“.

Für Aufgabe 4: Accuracy auf der Validierung am Ende, je nach Zahl der Trainingsbilder, Epochen so
gewählt, dass jeder Lauf rund 100'000 Bilder sieht (100'000 geteilt durch die Bilder, abgerundet).
95 % erreicht das Netz ab rund 5'000 bis 6'000 Bildern (5'000: 94.7 bis 95.0 %, 6'000: 95.2 bis
95.5 %).

| Trainingsbilder | 1'000 | 2'000 | 3'000 | 4'000 | 5'000 | 6'000 | 7'000 | 8'000 | 10'000 |
|---|---|---|---|---|---|---|---|---|---|
| Epochen | 100 | 50 | 33 | 25 | 20 | 16 | 14 | 12 | 10 |
| Accuracy | 90.0 % | 92.2 % | 93.7 % | 94.4 % | 94.9 % | 95.3 % | 95.6 % | 95.8 % | 96.0 % |

Early Stopping mit Geduld 5, nachgerechnet auf den Kurven des Grundfalls (für die Rückfrage auf
der Übungsfolie, das Notebook hat dazu keine Aufgabe): Das Minimum des Validierungs-Loss liegt in
Epoche 5 bis 10, abgebrochen wird in Epoche 10 bis 15 von 100. Die behaltene Epoche ist jedes Mal
das Minimum über alle 100 Epochen. Ihre Accuracy liegt 0.7 bis 1.1 Prozentpunkte unter der nach
100 Epochen (88.6 bis 89.5 % gegen 89.7 bis 90.3 %); die höchste Accuracy erreichen die Läufe erst
in Epoche 70 bis 97: Early Stopping auf den Loss hält nicht bei der besten Accuracy an.

## Bekannte Grenzen

- Die Varianten sind mit je einer Einstellung geprüft. Dass Dropout hier kaum hilft, gilt für
  dieses Netz und diesen Wert, nicht allgemein.
- Die Folie nach der Übung zeigt einen Lauf mit Keras (Batch-Grösse 128, 150 Epochen, Minimum in
  Epoche 13). Hier ist die Batch-Grösse 32, das Netz trainiert 100 Epochen, und das Minimum liegt
  bei Epoche 5 bis 10; die Aussage bleibt dieselbe.
- Die Gegenprobe mit zufälligen Labels stammt aus Zhang et al. 2017, „Understanding deep learning
  requires rethinking generalization“.
