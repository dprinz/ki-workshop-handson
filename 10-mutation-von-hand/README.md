# Mutation von Hand

Übungs-Notebook für den KI-Workshop: Ein kleiner Parser für Server-Sent Events hat 61 Tests, die
ein Agent test-first aus der Spezifikation geschrieben hat. Alle sind grün. Die Teilnehmer bauen
absichtlich Fehler in den Parser ein und prüfen, ob ein Test rot wird. Die Fehler an der
Obergrenze von 64 KiB fängt kein Test, weil die Grenze im Code steht, aber nicht in der
Spezifikation.

Eingeplant am zweiten Tag am frühen Nachmittag, im Block zur Verifikation direkt nach der Folie
„Würde der Test rot, wenn die Logik fehlt?“. Die folgende Folie „Ein grüner Test prüft nur, was
in der Spezifikation steht“ geht in der Übung auf. 15 min zu zweit.

- **Für alle:** Aufgabe 1 Spezifikation und Tests ansehen, Tests laufen lassen (61 grün); Aufgabe 2
  zum Aufwärmen Fehler 3 einbauen (rot, 48 von 61) und zurücknehmen; Aufgabe 3 Fehler 6 bis 8
  vermuten, einbauen, testen (alle grün) und für jeden die Regel in der Spezifikation suchen, die
  er bricht (keine)
- **Bonus:** Aufgabe 4 den Test schreiben, der Fehler 6 fängt, und den Satz, der dafür in der
  Spezifikation fehlt; Aufgabe 5 (Knobelaufgabe) Tests, die auch 7 und 8 fangen, freiwillig mit
  einem einzigen Test

Gestartet wird mit *Laufzeit → Alle ausführen*; die Einleitung des Notebooks sagt das als ersten
Schritt. Danach verrät keine Ausgabe, welche Fehler die Tests fangen: Die Fehler bauen die
Teilnehmer selbst in die Parser-Zelle ein und tragen in der Testzelle darunter die Nummer ein
(`fehler = 6`). Die Testzelle prüft zuerst, ob genau dieser Fehler im Parser steckt; wer die
Parser-Zelle nach der Änderung nicht ausgeführt hat, bekommt eine Meldung statt eines zufällig
richtigen Grüns. Die Lösungen stehen zugeklappt als Markdown, mit Code zum Kopieren und dem
Ergebnis aus einem echten Lauf als Text (Lauf vom 10. November 2026).

## Starten

```bash
uv sync
```

```bash
uv run jupyter lab mutation_von_hand.ipynb --LabApp.user_settings_dir=../einstellungen-jupyterlab
```

Die Schriftgrössen für den Beamer stehen in `../einstellungen-jupyterlab/`, gemeinsam für alle Workshop-Labs.

Danach *Run → Run All Cells*. Das Notebook braucht kein Netz, und ausser
JupyterLab nur die Standardbibliothek.

## Was im Ordner liegt

| Datei | Inhalt |
|---|---|
| `mutation_von_hand.ipynb` | das Notebook mit den Aufgaben 1–5 (drei für alle, zwei Bonus), Ausgaben aus einem echten Lauf, Lösungen als Markdown |
| `spezifikation.md` | die Spezifikation des Parsers, aus der der Agent die Tests geschrieben hat; keine Obergrenze |
| `sse_parser.py` | der Parser; das Notebook schreibt ihn mit `%%writefile` aus der Zelle, in der die Teilnehmer die Fehler einbauen |
| `test_sse_parser.py` | die 61 generierten Tests, unverändert aus dem Lauf unten |
| `helfer.py` | `parser_testen(fehler)` für die Testzelle: prüft, ob genau der Fehler mit dieser Nummer im Parser steckt (0 heisst keiner), lässt dann die 61 Tests in einem eigenen Prozess laufen (höchstens fünf rote Tests mit Meldung, der Rest gezählt) und führt die Liste „Bisher getestet“; `eigene_tests_pruefen(datei)` für die Bonusaufgaben: eigene Tests mit dem Original grün, dann Fehler 6 bis 8 in einer Kopie; `mutationen_pruefen()` probiert alle acht Mutationen automatisch durch (steht in der Lösung zu Aufgabe 3); `tests_laufen_lassen(ausfuehrlich=True)` zeigt alle Testnamen |

`test_grenze.py` entsteht beim Ausführen und steht in `.gitignore`.

## Woher die Tests stammen

Erzeugt am 2026-11-04 um 14:38 mit Claude Code 2.1.318, Modell `claude-opus-5-5`, in einem leeren
Ordner ohne Werkzeuge, also ohne Zugriff auf den Code:

```bash
claude -p --tools "" --model opus --no-session-persistence --output-format json "$(cat prompt.txt)"
```

Prompt (`prompt.txt`), darunter folgte wörtlich der Inhalt von `spezifikation.md`:

```text
Wir arbeiten test-first. Schreibe die Unit-Tests für das Python-Modul `sse_parser` nach der Spezifikation unten. Den Code gibt es noch nicht.

- Eine Datei `test_sse_parser.py`, nur `unittest` aus der Standardbibliothek, Python 3.12.
- Decke die Spezifikation vollständig ab, eine Testmethode pro Fall, sprechende Namen.
- Gib nur den Inhalt der Datei aus, ohne Erklärung und ohne Markdown-Zaun.
```

Laufzeit 3 min 23 s, 24'122 Output-Tokens (davon 17'326 Thinking). Die Antwort ist ohne Änderung
als `test_sse_parser.py` gespeichert.

Im ersten Lauf gegen den Parser waren 3 der 61 Tests rot: Kam ein `\r\n` genau zwischen zwei
Stücken getrennt an, blieb das `\r` in den Daten, weil der Parser nur das neue Stück umwandelte.
Korrigiert wurde der Parser (Umwandlung nach dem Zusammensetzen mit dem Puffer), nicht die Tests.

## Bezug zu AstroPlanner

Vorbild ist `frontend/src/app/assistant/sse-parser.ts` in AstroPlanner (Stand `6c16d1c`): gleiche
Zerlegung an Leerzeilen, gleicher Umgang mit `data:`, gleiche Grenze von 64 KiB pro Event,
geprüft für fertige Events und den wachsenden Rest. Laut `docs/block-2/veto-notiz.md` (Zeile 24)
waren dort alle generierten Parser-Tests grün, die Spezifikation kannte keine Obergrenze, und
der `security-reviewer` fand den unbegrenzten Puffer (SR-2). Danach kam die Regel „Antwort zu
lang“ (20'000 Zeichen, 64 KiB je Frame) in die Spezifikation, erst dann die Tests.

Unterschied zur Übung: In AstroPlanner fehlte die Grenze zuerst auch im Code. In der Übung steht
sie im Code, aber nicht in der Spezifikation, damit man sie löschen und dabei zusehen kann, dass
kein Test rot wird. Die Aussage ist dieselbe: Die Tests sind so gut wie die Spezifikation.

## Gemessen

MacBook Pro M3 Pro, `nbconvert --execute`: alle Zellen zusammen 1,3 s (mit Kernelstart 7 s).
Nach dem Umbau in Aufgaben 1–5 erneut am 2026-11-06: alle Zellen zusammen 1,1 s (mit Kernelstart
knapp 4 s); neue Zellen gibt es nur in Markdown. Seit dem 2026-11-10 laufen bei „Alle ausführen“
keine Mutationen mehr, nur die 61 Tests einmal; die Prüfzelle der Bonusaufgaben startet erst
Prozesse, wenn ein eigener Test dasteht. Geprüft am 2026-11-10 mit `nbconvert --execute` und mit
zweimal „Alle ausführen“ im selben Kernel, geliefert und mit eingebautem Fehler 6: keine
Fehlermeldung, `sse_parser.py` und `test_grenze.py` danach so, wie die Zellen sie schreiben.

| Zelle | lokal | Colab-CPU, geschätzt |
|---|---|---|
| Testzelle (eigener Python-Prozess) | 0,04 bis 0,1 s | unter 1 s |
| alle acht Mutationen (neun Prozesse) | 0,3 bis 0,4 s | 2 bis 10 s |
| Prüfzelle der Bonusaufgaben mit eigenem Test (fünf Prozesse, Fehler 6 bis 8) | 0,4 bis 0,6 s | 1 bis 5 s |

Die Zeit geht fast ganz in den Start der Python-Prozesse, nicht in die Tests. In Colab (frische Laufzeit, Gratis-CPU, „Alle ausführen“, 2026-11-04, Stand vor dem Umbau in Aufgaben 1–5) lief das Notebook ohne Fehler, die 61 Tests grün, die Mutationen wie in der Tabelle unten; pro Zelle nicht gemessen.

Ergebnis der Mutationen mit den generierten Tests:

| Nr | Mutation | Ergebnis |
|---|---|---|
| 1 | `\r\n` nicht mehr umwandeln | rot, 10 von 61 |
| 2 | Rest nicht im Puffer behalten | rot, 9 von 61 |
| 3 | Leerzeichen nach `data:` nicht entfernen | rot, 48 von 61 |
| 4 | Datenzeilen ohne Zeilenumbruch verbinden | rot, 11 von 61 |
| 5 | Puffer beim Abschliessen nicht leeren | rot, 2 von 61 |
| 6 | Grenze nicht durchsetzen (`raise` → `pass`) | grün |
| 7 | nur fertige Events prüfen, nicht den Rest | grün |
| 8 | Zeichen statt Bytes zählen | grün |

Mit den drei Tests der Lösung zum Bonus werden auch 6, 7 und 8 rot. Ein einzelner Test reicht auch:
ein Stück `"data: " + "ä" * 40_000` ohne abschliessende Leerzeile muss `EventZuGross` auslösen
(40'006 Zeichen, 80'006 Bytes, das Event wird nie fertig); er fängt 6, 7 und 8 zusammen, geprüft
am 2026-11-06 und am 2026-11-10 in `test_grenze.py` neben dem Mustertest (je „rot (1 von 63
Tests)“).

## Bekannte Grenzen

- `unittest` statt `pytest`: gehört zur Standardbibliothek, läuft also sicher in Colab, und sieht
  für Java-Entwickler aus wie JUnit. Ob `pytest` in Colab vorinstalliert ist, ist nicht geprüft.
- Die Tests laufen in einem eigenen Prozess, damit nach jeder Änderung die neue `sse_parser.py`
  gilt. Ein `import` im Kernel würde den alten Stand behalten.
- Zurücksetzen geht mit Cmd+Z bzw. Ctrl+Z in der Parser-Zelle. Die Zelle überschreibt
  `sse_parser.py`; wer den Stand ganz verliert, öffnet das Notebook neu aus dem Repo. Die Testzelle
  meldet, wenn der Parser an einer anderen Stelle der Tabelle verändert ist als an der Nummer bei
  `fehler`, und lässt dann keine Tests laufen; die Originalzeilen stehen in der Tabelle, die zwei
  Zeilen von Fehler 3 im Text von Aufgabe 2. Eine Funktion zum Zurücksetzen gibt es bewusst nicht:
  Sie setzte nur die Datei zurück, nicht die Zelle, und der nächste Lauf der Zelle schriebe den
  Fehler wieder hinein.
- Die Testzelle erkennt einen Fehler daran, dass seine Originalzeile fehlt, nicht am genauen
  Ersatz. Wer die Zeile anders ändert als die Tabelle, bekommt das Ergebnis seiner eigenen
  Änderung. „Bisher getestet“ lebt im Kernel und ist nach einem Neustart leer.
- Ein zweiter Lauf des Prompts schreibt andere Tests. Dass ein Test zur Grenze fehlt, folgt aus
  der Spezifikation; dass es genau 61 Tests sind und welche, gilt nur für diesen Lauf.
- Der Fehler mit `\r\n` über zwei Stücke steckt in derselben Form auch in `sse-parser.ts` von
  AstroPlanner (`chunk.replace` vor dem Anhängen an den Puffer). Ob der Server dort je `\r\n`
  sendet, ist nicht geprüft; AstroPlanner wurde nicht geändert.
