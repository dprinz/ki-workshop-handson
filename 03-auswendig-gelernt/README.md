# Auswendig gelernt

Kleines Jupyter-Notebook für den KI-Workshop: Ein Netz mit einer Hidden Layer lernt 1'000
MNIST-Ziffern auswendig. Es zeigt Overfitting als Live-Lauf, die Probe mit zufälligen Labels und
was dagegen hilft.

Geplant als Übung zur Wahl am ersten Tag, nach der Folie zum Gradienten, 15 min zu zweit in
Colab. Die vier Aufgaben stehen im Notebook an der Stelle, an der man sie macht, und werden
von der ersten zur letzten etwas schwieriger; eine Knobelaufgabe gibt es hier nicht, weil sie in
15 Minuten niemand erreicht. Für alle (Aufgaben 1 bis 3): Grundfall und
zufällige Labels, jeweils zuerst vermuten, dann ablesen; die gemischten Labels sieht man vor dem
Training an zwölf Bildern. Danach vermutet jedes Paar, welche von drei Varianten gegen das
Auswendiglernen am meisten bringt (mehr Daten, Dropout, Weight Decay), und eine Zelle trainiert
alle drei nacheinander. Bonus: herausfinden, ab wie vielen Trainingsbildern das Netz 95 %
schafft (Aufgabe 4, Variable `ANZAHL_BILDER`). `ANZAHL_BILDER` steht auf `None`, damit „Alle
ausführen“ keinen Lauf startet, den niemand gewählt hat.

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab 03-auswendig-gelernt.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Die Schriftgrössen für den Beamer stehen in `../einstellungen-jupyterlab/`, gemeinsam für alle Workshop-Labs.

Danach im Menü *Kernel → Restart Kernel and Run All Cells*. Ein Lauf mit 150 Epochen dauert auf
dem MacBook Pro mit M3 Pro rund 7 Sekunden, die drei Varianten in Aufgabe 3 zusammen rund 12
Sekunden, alle Zellen zusammen rund 30 Sekunden. In Colab auf der Gratis-CPU dauert ein Lauf
mit 150 Epochen 46 bis 62 Sekunden (gemessen am 4. November 2026). Mit mehr Bildern und weniger
Epochen geht ein Lauf schneller, weil seltener gemessen wird; lokal braucht der Lauf mit
10'000 Bildern rund halb so lang. Für Aufgabe 3 in Colab sind deshalb zwei bis drei Minuten
geschätzt, nicht gemessen, für das ganze Notebook vier bis fünf. Das Notebook rechnet auf der
CPU: Das kleine Netz ist dort so schnell wie auf der GPU, und der Lauf ist reproduzierbar. Es
braucht kein Netz.

## Was im Ordner liegt

| Datei | Inhalt |
|---|---|
| `03-auswendig-gelernt.ipynb` | das Notebook mit vier Aufgaben, jede ein eigener Abschnitt; gespeicherte Ausgaben aus einem echten Lauf nur dort, wo sie nichts vorwegnehmen: Ziffern, gemischte Labels, der Hinweis der noch leeren Zelle in Aufgabe 4 |
| `helfer.py` | Ziffern, Kurven und Endwerte zeigen, damit das Notebook das Training zeigt und nicht Matplotlib |
| `daten/mnist-auszug.npz` | die ersten 10'000 Trainingsbilder und die letzten 10'000 als Validierung, aus dem MNIST-Trainingsset |

MNIST: Yann LeCun, Corinna Cortes, Christopher J. C. Burges, CC BY-SA 3.0.

## Gemessen

Mittelwerte über fünf Seeds, 150 Epochen mit 1'000 Bildern oder 15 Epochen mit 10'000, also gleich
viele gesehene Bilder. Im Notebook steht ein Seed, die Zahlen weichen dort leicht ab. Grundfall,
die drei Varianten aus Aufgabe 3 und ihre Accuracy und ihr Loss am Ende stehen auch in der
Auflösung zu Aufgabe 3.

| Lauf | Loss-Minimum | Loss am Ende | Accuracy am Ende |
|---|---|---|---|
| 1'000 Bilder | 0.365 | 0.570 | 90,0 % |
| Dropout 0.5 | 0.347 | 0.590 | 90,3 % |
| Weight Decay 0.1 | 0.364 | 0.468 | 90,2 % |
| Weight Decay 1.0 | 0.332 | 0.381 | 90,2 % |
| 10'000 Bilder | 0.138 | 0.151 | 96,5 % |
| 1'000 Bilder, Labels zufällig | 2.316 | 7.146 | 10,6 % |

Der Lauf mit zufälligen Labels erreicht im Training 100 %, nach 41 bis 51 Epochen, der Grundfall
nach 9 bis 10 (Seeds 0 bis 4, gemessen am 10. November 2026). Die Auflösung zu Aufgabe 2 nennt
das als „rund 40 bis 50“ gegen „rund 10“.

Für Aufgabe 4: Accuracy auf der Validierung am Ende, je nach Zahl der Trainingsbilder, Epochen so
gewählt, dass jeder Lauf rund 150'000 Bilder sieht (150'000 geteilt durch die Bilder, abgerundet),
Mittel über die Seeds 0 bis 4, gemessen am 10. November 2026 auf dem MacBook Pro. 95 % erreicht
das Netz ab rund 5'000 bis 6'000 Bildern (5'000: 94,8 bis 95,0 %, 6'000: 95,3 bis 95,5 %).

| Trainingsbilder | 1'000 | 2'000 | 3'000 | 4'000 | 5'000 | 6'000 | 7'000 | 8'000 | 10'000 |
|---|---|---|---|---|---|---|---|---|---|
| Epochen | 150 | 75 | 50 | 37 | 30 | 25 | 21 | 18 | 15 |
| Accuracy | 90,0 % | 92,2 % | 93,7 % | 94,5 % | 94,9 % | 95,4 % | 95,6 % | 95,8 % | 96,5 % |

Early Stopping mit Geduld 5 auf den Kurven des Grundfalls, Seeds 0 bis 4, nachgerechnet am
6. November 2026 (für die Rückfrage auf der Übungsfolie, das Notebook hat dazu keine Aufgabe mehr): Das Minimum des Validierungs-Loss liegt in Epoche 5 bis 10, abgebrochen wird in
Epoche 10 bis 15, also nach höchstens einem Zehntel der 150 Epochen. Die behaltene Epoche ist
jedes Mal das Minimum über alle 150 Epochen. Ihre Accuracy liegt jedes Mal 0,7 bis 1,1
Prozentpunkte unter der nach 150 Epochen (88,6 bis 89,5 % gegen 89,7 bis 90,5 %); die höchste
Accuracy erreichen die Läufe erst in Epoche 109 bis 149: Early Stopping auf den Loss hält nicht
bei der besten Accuracy an.

## Bekannte Grenzen

- Die Varianten sind mit je einer Einstellung geprüft. Dass Dropout hier kaum hilft, gilt für
  dieses Netz und diesen Wert, nicht allgemein.
- Die Folie im Deck zeigt einen Lauf mit Keras (Batch-Grösse 128, Minimum in Epoche 13). Hier ist
  die Batch-Grösse 32, das Minimum liegt bei Epoche 5 bis 10 (Seeds 0 bis 4); die Aussage bleibt
  dieselbe.
- Die Gegenprobe mit zufälligen Labels stammt aus Zhang et al. 2017, „Understanding deep learning
  requires rethinking generalization“.
