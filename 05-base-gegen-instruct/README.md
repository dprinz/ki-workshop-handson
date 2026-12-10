# Übung 5 · Base gegen Instruct

Übungs-Notebook für den KI-Workshop: Auf dem Laptop laufen mit Ollama zwei Fassungen von
Qwen2.5-Coder mit 1,5 Mrd. Parametern, das Base Model (`qwen2.5-coder:1.5b-base`) und das
Instruct-Modell (`qwen2.5-coder:1.5b-instruct`). Beide bekommen denselben angefangenen Code. Das
Base Model schreibt den Rumpf weiter wie die Autovervollständigung einer IDE, das Instruct-Modell
antwortet darauf wie in einem Chat. Zu zweit, 10 Minuten, am ersten Tag vor dem Mittag nach den
Folien zum Post-Training.

Das Aha: Das Base Model schreibt Code genau dort weiter, wo er aufhört, und das ist
Autovervollständigung. Auch eine Lücke füllt es durch Weiterschreiben: Drei Markierungen stellen den
Code nach dem Cursor nach vorn. Nach dem Post-Training behandelt dasselbe Modell den Code als
Nachricht im Chat und antwortet darauf.

Drei Aufgaben: (1) dieselbe angefangene Methode, `istGerade(int zahl)` mit Kommentar und Signatur,
an beide Modelle: Das Base Model schreibt `return zahl % 2 == 0;`, das Instruct-Modell antwortet
„Ja, das ist korrekt.“ (2) Eigene Methoden, Kommentar und Signatur in Java oder TypeScript, für das
Base Model. (3) Eine Lücke mitten im Code (Fill-in-the-Middle): Die Zelle zeigt, welchen Text das
Plugin für einen Cursor `█` in `auswerten(double[] werte)` schickt, mit den Markierungen
`<|fim_prefix|>`, `<|fim_suffix|>` und `<|fim_middle|>`, und dass das Base Model die Schleife für
`summe` einsetzt. Die Auflösung erklärt die Markierungen; danach eigene Lücken, etwa mit
`return max;` nach dem Cursor.

## Starten

Wie im Haupt-README unter „Lokal mit Ollama“, dazu die beiden Modelle (je rund 1 GB):

```bash
ollama pull qwen2.5-coder:1.5b-base && ollama pull qwen2.5-coder:1.5b-instruct
```

```bash
uv run jupyter lab 05-base-gegen-instruct/05-base-gegen-instruct.ipynb
```

In JupyterLab *Run → Run All Cells*. Die erste Zelle prüft, ob Ollama läuft und beide Modelle da
sind, und sagt sonst, was fehlt.

## Wie die Zellen rechnen

`helfer.py` ruft Ollama mit Temperatur 0 auf: Derselbe Text bringt dieselbe Antwort, die
gespeicherten Ausgaben sind die, die man selbst sieht.

- `base(code)` schickt den Code ohne Chat-Template (`raw=True`) und hört auf, sobald die Klammer
  kommt, die den zuletzt geöffneten Block schliesst, wie eine IDE am Ende der Methode; sonst
  schriebe das Modell die nächste Methode dazu. Das gilt auch für eine Methode in einer Klasse.
  Höchstens 150 Token.
- `instruct(code)` schickt den Code als Nachricht eines Nutzers über `ollama.chat`, also mit dem
  Chat-Template. Höchstens 200 Token.
- `luecke(code)` teilt den Code am Cursor `█` und gibt Ollama den Teil danach als `suffix`; Ollama
  setzt beides mit den drei Markierungen zusammen (Vorlage von `qwen2.5-coder:1.5b-base`), die Zelle
  zeigt diesen Text. Steht der Cursor allein auf seiner Zeile, fällt diese leere Zeile weg und die
  Lücke beginnt am Anfang der nächsten: Mit der leeren Zeile füllte das Modell bei `summe` und
  `auswerten` nur eine Zeile und liess die Schleife weg. Höchstens 150 Token.

## Geprüft

Mac M3 Pro, Ollama 0.40.16, rund 100 Token pro Sekunde, jede Zelle in 1 bis 3 Sekunden. Mit
Temperatur 0,8 je 20 Läufe: Das Base Model schrieb für `istGerade` in 19, für `maximum` in 18 einen
passenden Rumpf, für fünf weitere Methoden, wie man sie in Aufgabe 2 eintippen würde, ebenso. Das
Instruct-Modell antwortete jedes Mal als Chat, mit Markdown in 17 bis 20 von 20 Läufen. Lücken in
`maximum` und `einzahlen` füllte das Base Model in 21 von 22 Läufen passend. Mit Temperatur 0, wie
im Notebook: Ein Rohtext mit den drei Markierungen bringt in allen fünf geprüften Lücken genau
dieselbe Antwort wie Ollama über `suffix`, die Anzeige der Markierungen zeigt also den Text, den das
Modell bekommt. In `auswerten` setzt das Base Model für `return max;`, `return max - min;`,
`return anzahlNegative;` und `return summePositiv / anzahlPositiv;` die passende Schleife ein. Von
13 eigenen Lücken, wie man sie in Aufgabe 3 schreiben würde (Java und TypeScript, Cursor allein auf
einer Zeile, eingerückt, am Zeilenanfang und mitten in `return █;`), füllte es alle passend.

## Herkunft und Lizenzen

Qwen2.5-Coder-1.5B und -1.5B-Instruct von Alibaba Cloud (Qwen Team), Apache 2.0, über Ollama.
Die Empfehlung für die Autovervollständigung in der Auflösung von Aufgabe 1 stammt aus der Doku von
Continue: [Modelle für Autocomplete](https://docs.continue.dev/ide-extensions/autocomplete/model-setup)
und [Rolle Autocomplete](https://docs.continue.dev/customize/model-roles/autocomplete).

## Bekannte Grenzen

- Temperatur 0 heisst gleiche Antwort auf demselben Rechner. Auf anderer Hardware oder mit einer
  anderen Ollama-Version kann eine Antwort in Einzelheiten abweichen.
- Der Schnitt am Methodenende zählt geschweifte Klammern, auch solche in Strings und Kommentaren.
  Für angefangene Methoden reicht das.
- Wie schnell die Modelle auf einem Laptop ohne GPU laufen, ist nicht gemessen.
