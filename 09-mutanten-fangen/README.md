# Mutanten fangen

Übungs-Notebook für den KI-Workshop. Angenommen wird, dass ein Agent die Funktion `ist_schaltjahr(jahr)`
und drei Tests dazu geschrieben hat (2024 ja, 2023 nein, 1900 nein). Alle drei sind grün. Die
Teilnehmer lassen fertige **Mutanten** dagegen laufen: Kopien der Funktion mit je einem
absichtlich eingebauten Fehler. Der Mutant ohne die 400er-Regel kommt durch, weil kein Test ein
Jahr wie 2000 prüft. Ein vierter Test fängt ihn.

Eingeplant am zweiten Tag am frühen Nachmittag, im Block zur Verifikation direkt nach der Folie
„Würde der Test rot, wenn die Logik fehlt?“. 15 min zu zweit. Ersetzt „Mutation von Hand“ mit dem
SSE-Parser und 61 Tests, die für das Publikum zu viel war.

- **Für alle:** Aufgabe 1 Funktion und Tests ansehen, vermuten, ob jede Regel abgesichert ist;
  Aufgabe 2 Mutant 1 (400er-Regel fehlt) testen: alle grün, er kommt durch; Aufgabe 3 einen Test
  für 2000 schreiben, der ihn fängt, mit Gegenprobe ohne Mutant
- **Bonus:** Aufgabe 4 Mutanten 2 bis 4 vermuten und testen (Mutant 3, „durch 2 statt durch 4“,
  kommt auch mit vier Tests durch); Aufgabe 5 (Knobelaufgabe) ein Test für Mutant 3 (2022), dann
  alle Mutanten auf einmal: 4 von 4 gefangen

Die Teilnehmer schreiben nur Tests, keinen Code an der Funktion. Jede Aufgabe hat ihre eigene Zelle
direkt unter der Anleitung, markiert mit ✏️. Dort wählen sie einen Mutanten mit einer Zahl
(`mutant = 1`), in Aufgabe 3 und 5 schreiben sie dort auch ihren Test. Die Zelle zeigt dann den Code des Mutanten und für jeden Test 🟢 oder 🔴; es laufen immer die
drei Tests des Agents und alle eigenen. Mit `mutant = 0` läuft die echte Funktion; ist dann ein
eigener Test rot, sagt die Zelle, dass der Test falsch ist und nicht die Funktion. Ein Test mit
Tippfehler (etwa `ist_schaltjar`) erscheint mit ⚠️ und der Fehlermeldung statt als rot.

Gestartet wird mit *Laufzeit → Alle ausführen*; die Einleitung sagt das als ersten Schritt. Danach
steht unter jeder Zelle nur „Alle 3 Tests grün.“, keine Ausgabe verrät, welche Mutanten
durchkommen. Die Zelle, die alle Mutanten auf einmal prüft, läuft erst, wenn man in ihr `False` zu
`True` ändert. Die Lösungen stehen zugeklappt als Markdown, mit Code zum Kopieren und der Ausgabe aus
einem echten Lauf (11. November 2026). Das Notebook ist ohne gespeicherte Ausgaben eingecheckt.

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab 09-mutanten-fangen.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Danach *Run → Run All Cells*. Das Notebook braucht kein Netz und keine Dateien daneben, nur die
Standardbibliothek; in Colab läuft es deshalb auch ohne die Zelle, die das Repo klont. Der Lockfile
hat dieselben Versionen wie `../mutation/uv.lock`.

## Was im Notebook steckt

Alles steht im Notebook selbst. Die erste Code-Zelle („Vorbereitung“) ist in Colab und JupyterLab
zugeklappt und enthält:

| Teil | Inhalt |
|---|---|
| `MUTANTEN` | die vier Mutanten als Quelltext, mit Titel; die Zelle der Aufgabe druckt den Quelltext des gewählten Mutanten |
| `tests_laufen_lassen(mutant)` | setzt den Mutanten an Stelle von `ist_schaltjahr` ein, ruft die Tests auf und zählt rot und grün; danach gilt wieder die echte Funktion. Gezählt werden die Tests des Agents und die aus den Zellen von Aufgabe 3 und 5. Pro Zelle gilt, was bei ihrem letzten Lauf darin stand (aus der IPython-Eingabe `_ih`, Schlüssel ist die erste Kommentarzeile der Zelle), damit umbenannte oder gelöschte Tests nicht weiterlaufen |
| `alle_mutanten_pruefen()` | prüft zuerst, ob alle Tests ohne Mutant grün sind, dann jeden Mutanten: gefangen oder kommt durch |

Die Mutanten sind von Hand gewählt, nach Art der Änderungen, die Werkzeuge für Mutation Testing
automatisch einbauen: eine Bedingung entfernen (1, 2), eine Konstante ändern (3), einen Vergleich
umdrehen (4).

## Hintergrund

Lehrbeispiel, eigens für den Workshop. Die Tests sind nicht von einem Agent erzeugt; das Notebook
sagt „angenommen“. Hintergrund ist Mutation Testing: Ein Werkzeug baut kleine Fehler in den Code
ein und meldet jeden Mutanten, den kein Test fängt. Für Java etwa PIT ([pitest.org](https://pitest.org)),
für Python mutmut. Die Schaltjahrregel ist die des gregorianischen Kalenders.
