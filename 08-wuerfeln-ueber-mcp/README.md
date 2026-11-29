# Würfeln über MCP

Ein kleiner Quarkus-Service würfelt für Rollenspiele, bisher nur über REST. Ihr macht daraus
zusätzlich einen MCP-Server, testet ihn im MCP Inspector und lasst dann einen fertigen Spielleiter
darauf los: ein Sprachmodell, das ein Abenteuer erzählt und für riskante Aktionen euren Würfel
aufruft.

**Zu zweit, 30 Minuten.** Ihr braucht drei Terminals nebeneinander und einen Browser. Was ihr tun
sollt, steht bei ✏️.

**Startordner:** Jedes der drei Terminals zuerst mit `cd` in den Ordner dieser Übung stellen, also
dorthin, wo diese README liegt. Alle Befehle unten gehen von dort aus.

**Für alle**

1. Den Würfel-Service starten *(Einstieg)*
2. Ein MCP-Tool schreiben, mit eigener Beschreibung
3. Im MCP Inspector ansehen, was beim Client ankommt
4. Das Modell selbst würfeln lassen
5. Den Spielleiter über euer Tool würfeln lassen

**Bonus**

6. Ein zweites Tool: Probe auf ein Attribut
7. Ohne Thinking spielen
8. Knobelaufgabe: Wie viel hängt an der Beschreibung?

## Was wo läuft

| Teil | Port | Was es ist |
|---|---|---|
| `wuerfel-service` | 8080 | euer Service: REST-Endpunkt, ab Aufgabe 2 auch MCP-Server |
| MCP Inspector | 6274 | Testwerkzeug für MCP-Server, wie Postman für REST |
| `spielleiter` | 8081 | fertige Quarkus-App mit LangChain4j: Webseite, Sprachmodell, MCP-Client |
| Ollama | 11434 | das Sprachmodell `qwen3:8b` auf eurem Laptop |

Der Spielleiter fragt Ollama nach der nächsten Antwort. Will das Modell würfeln, ruft der
Spielleiter über MCP euer Tool im Würfel-Service auf und gibt das Ergebnis an das Modell zurück.

## Vor dem Workshop

Installiert: JDK 21 oder neuer, Node.js 22 oder neuer, Ollama mit `qwen3:8b`. Die Befehle sind für
macOS und Linux; unter Windows heisst es `.\gradlew.bat` statt `./gradlew`. Jeder Befehl steht auf
einer eigenen Zeile, damit er auch in Windows PowerShell läuft: Zeile für Zeile ausführen.

Beide Projekte einmal bauen und den Inspector einmal starten, solange das Netz gut ist. Gradle und
`npx` laden dabei alles herunter, was die Übung braucht; in der Übung starten Service und Inspector
dann in Sekunden statt Minuten.

```bash
cd wuerfel-service
./gradlew build
cd ../spielleiter
./gradlew build
cd ..
npx -y @modelcontextprotocol/inspector@2.11.0 --transport http --server-url http://localhost:8080/mcp
```

Bei beiden Builds muss `BUILD SUCCESSFUL` stehen. Den Inspector, sobald seine Seite im Browser
erscheint, mit `Ctrl+C` wieder beenden; verbinden kann er sich noch nicht, der Service läuft ja nicht.

## ✏️ Aufgabe 1: Den Würfel-Service starten (Einstieg)

1. Im ersten Terminal den Service im Dev-Modus starten. Fertig ist er, wenn
   `Listening on: http://localhost:8080` erscheint.

   ```bash
   cd wuerfel-service
   ./gradlew quarkusDev
   ```

2. Im Browser <http://localhost:8080/wuerfel/2d6+3> öffnen: zwei sechsseitige Würfel plus 3.
3. In `wuerfel-service/src/main/java/workshop/wuerfel/` einen Blick auf `WuerfelResource` werfen:
   Der REST-Endpunkt ist eine Methode, die `service.wuerfeln(notation)` aufruft.

**Fertig, wenn** der Browser ein JSON mit `augen` und `summe` zeigt.

Das Terminal bleibt offen, der Service läuft weiter. Im Dev-Modus übernimmt Quarkus jede
gespeicherte Änderung beim nächsten Aufruf, ohne Neustart von Hand.

## ✏️ Aufgabe 2: Ein MCP-Tool schreiben, mit eigener Beschreibung

Ein MCP-Tool ist eine Methode, die ein Sprachmodell aufrufen kann. Der Code dafür ist ein Adapter
wie der REST-Endpunkt: annehmen, Service aufrufen, zurückgeben. Die eigentliche Arbeit ist die
Beschreibung, denn von eurem Service sieht das Modell nur den Namen des Tools, die Beschreibung
und die Parameter.

1. `WuerfelTools.java` öffnen.
2. Eine Methode `wuerfeln(String notation)` schreiben, die `service.wuerfeln(notation)` zurückgibt.
   Der Methodenname wird zum Namen des Tools; der Spielleiter erwartet `wuerfeln`.
3. Die Methode mit `@Tool(description = "…")` annotieren und den Parameter mit
   `@ToolArg(description = "…")`.
4. Die beiden Beschreibungen selbst formulieren, für einen Leser, der den Quelltext nicht kennt:
   Wofür ist das Tool da? Was trägt man bei `notation` ein, mit einem Beispiel?
5. Speichern und im Browser <http://localhost:8080/wuerfel/2d6+3> neu laden. Dabei kompiliert
   Quarkus neu.

**Achtung, zwei `@Tool`:** Auf der Folie vor der Übung stand `@Tool("…")`. Das ist die Annotation
von LangChain4j, für Tools im selben Prozess. Hier ist es `@Tool` aus `io.quarkiverse.mcp.server`
(der Import steht schon da), und der Text steht in `description = "…"`. Mit `@Tool("…")` meldet
der Compiler `cannot find symbol … method value()`, mit deutschem JDK `Symbol nicht gefunden …
Methode value()`.

**Fertig, wenn** der Browser nach dem Neuladen wieder einen Wurf zeigt. Ob das Tool funktioniert,
zeigt Aufgabe 3.

**Compile-Fehler?** Dann zeigt der Browser statt des Wurfs die Seite „Error restarting Quarkus“ mit
`Compilation Failed`, Datei und Zeile; dasselbe steht im ersten Terminal. Korrigieren, speichern,
neu laden.

<details><summary>Tipp</summary>

Vorbild ist `wuerfeln(...)` in `WuerfelResource`: Dort machen `@GET` und `@Path` daraus einen
REST-Endpunkt, hier macht `@Tool` daraus ein MCP-Tool. Die Imports stehen schon da.

```java
@Tool(description = "...")
Wurf wuerfeln(@ToolArg(description = "...") String notation) {
    return ...;
}
```

</details>

<details><summary>Lösung</summary>

```java
@Tool(description = "Würfelt mit Rollenspiel-Würfeln und liefert jeden Würfel und die Summe. "
        + "Notation: Anzahl, d, Seiten, optional Bonus, zum Beispiel 1d20, 2d6+3 oder 3d6.")
Wurf wuerfeln(@ToolArg(description = "Die Würfel in Notation, zum Beispiel 1d20 oder 2d6+3") String notation) {
    return service.wuerfeln(notation);
}
```

Die ganze Datei steht in `loesung/WuerfelTools.java`, mit dem Bonus-Tool aus Aufgabe 6.

</details>

## ✏️ Aufgabe 3: Im MCP Inspector ansehen, was beim Client ankommt

1. Im zweiten Terminal den Inspector starten. Er öffnet den Browser selbst; sonst die Adresse
   mit `MCP_INSPECTOR_API_TOKEN=…` aus dem Terminal kopieren.

   ```bash
   npx @modelcontextprotocol/inspector@2.11.0 --transport http --server-url http://localhost:8080/mcp
   ```

2. Beim Server `localhost:8080` den Schalter von *Disconnected* auf *Connected* stellen. Den
   grauen Hinweis „Read-only session“ darüber ignorieren.
3. Oben auf *Tools* wechseln und links `wuerfeln` anklicken. Unter dem Namen steht eure
   Beschreibung. Mehr als das hier bekommt ein Modell von eurem Service nicht zu sehen.
4. Die Beschreibung lesen wie jemand, der den Quelltext nicht kennt: Wüsstet ihr, was bei
   `notation` hingehört? Wenn nicht, in `WuerfelTools.java` nachbessern, speichern und neu
   verbinden (siehe unten).
5. Bei `notation` den Wert `2d6+3` eintragen und *Execute Tool* klicken.
6. Dasselbe mit `zwei Würfel`.

**Fertig, wenn** unter *Results* ein JSON mit `augen` und `summe` steht und ihr bei `zwei Würfel`
den roten *Tool Error* gesehen habt.

**Nach jeder Änderung am Code neu verbinden:** Quarkus startet den Service nach dem Speichern neu,
die alte Verbindung des Inspectors gilt dann nicht mehr. Das zeigt sich so: Das Tool fehlt, die
alte Beschreibung steht noch da, oder *Execute Tool* meldet *Error POSTing to endpoint*. Dann oben
*Servers*, Schalter aus und wieder ein.

**Zeitmarke:** Läuft das Tool nach 15 Minuten noch nicht im Inspector, die Lösung übernehmen und
weiter mit Aufgabe 4:

```bash
cp loesung/WuerfelTools.java wuerfel-service/src/main/java/workshop/wuerfel/
```

<details><summary>Mehr dazu: Warum ist der Fehler rot, aber kein Absturz?</summary>

`@WrapBusinessError` über der Klasse schickt die Meldung aus dem Service als Tool-Fehler an den
Client, statt als Serverfehler. So kann das Modell sie lesen und es mit einer richtigen Notation
nochmals versuchen.

</details>

## ✏️ Aufgabe 4: Das Modell selbst würfeln lassen

Ein Sprachmodell kann auch selbst Zahlen nennen. Wozu also der Service?

1. Im dritten Terminal den Spielleiter starten; fertig ist er bei
   `Listening on: http://localhost:8081`.

   ```bash
   cd spielleiter
   ./gradlew quarkusDev
   ```

2. Im Browser <http://localhost:8081> öffnen. Der Knopf *Modell selbst würfeln lassen* bittet das
   Modell, zehnmal 1d20 zu würfeln, ohne Tool. Vorher vermuten: Sehen die Zahlen aus wie echte
   Würfe?
3. Den Knopf zwei- oder dreimal klicken. Die erste Antwort braucht am längsten, weil Ollama das
   Modell erst laden muss.
4. Zum Vergleich zehn echte Würfe aus eurem Service: <http://localhost:8080/wuerfel/10d20> öffnen
   und ein paarmal neu laden.
5. Die Listen des Modells mit denen des Service vergleichen.

**Fertig, wenn** ihr einen Unterschied zwischen den Listen des Modells und denen des Service
gefunden habt.

**Langsamer Laptop?** Kommt nach 90 Sekunden noch keine Antwort, nicht warten: beim Nachbarpaar
mitschauen. Die Aufgaben 1 bis 3 brauchen kein Sprachmodell, den Spielleiter seht ihr sonst vorne.

<details><summary>Tipp</summary>

Achtet auf doppelte Zahlen innerhalb einer Liste und auf den Anfang der Listen.

</details>

<details><summary>Auflösung</summary>

Vier Listen von `qwen3:8b`:

```text
17, 5, 12, 3, 19, 8, 14, 2, 16, 9
15, 7, 19, 3, 12, 18, 5, 14, 9, 20
15, 7, 20, 11, 3, 18, 1, 13, 9, 12
15, 7, 20, 3, 12, 19, 5, 1, 14, 9
```

Keine Liste enthält eine Zahl zweimal. Bei zehn echten Würfen mit einem d20 kommt das nur in
6 bis 7 von 100 Fällen vor; meist ist mindestens eine Zahl doppelt, wie in den Listen eures Service.
Drei von vier Listen beginnen mit 15 und 7, und 3 und 9 stehen in allen vier. Das Modell schreibt
Zahlen, die nach Zufall aussehen sollen, und das ist etwas anderes als Zufall. Für alles, was
exakt, zufällig oder aktuell sein muss, bekommt das Modell deshalb ein Tool: Würfel, Rechner,
Datenbank, Uhrzeit.

</details>

## ✏️ Aufgabe 5: Den Spielleiter über euer Tool würfeln lassen

Der Spielleiter ist dasselbe Modell, aber mit eurem Tool. Jede Antwort dauert 20 bis 40 Sekunden,
auf langsameren Laptops länger.

1. Auf <http://localhost:8081> *Neues Abenteuer* klicken.
2. Etwas Riskantes versuchen, zum Beispiel „Ich trete die Kellertür ein.“ oder „Ich schleiche mich
   an der Wache vorbei.“
3. Während das Modell nachdenkt, das erste Terminal beobachten: Die Zeile `Gewürfelt: 1d20 → …`
   kommt aus eurem Service.

**Fertig, wenn** im Verlauf eine grüne Zeile `🎲 wuerfeln({"notation":"1d20"}) → …` steht und im
ersten Terminal die Zeile `Gewürfelt: …` dazu.

Die Zahl in der Erzählung stammt jetzt aus `WuerfelService`, nicht aus dem Modell. Dazwischen
liegen nur die paar Zeilen aus Aufgabe 2.

**Keine grüne Zeile?**

- Der Spielleiter erzählt, würfelt aber nicht: Die Aktion war ihm nicht riskant genug. Ob ein Tool
  nötig ist, entscheidet das Modell selbst; bei „Ich bestelle ein Bier.“ würfelt es nicht. Eine
  Aktion nehmen, die scheitern kann, oder dieselbe nochmals schicken.
- Er würfelt auch dann nicht: Im Inspector neu verbinden und prüfen, ob das Tool `wuerfeln` heisst
  und sich ausführen lässt. Danach die Beschreibungen aus der Lösung von Aufgabe 2 übernehmen.
  Der Spielleiter muss dafür nicht neu starten, er holt die Tools bei jeder Anfrage neu.
- Roter Kasten „Fehler: …“ im Verlauf: Der Würfel-Service (erstes Terminal) oder Ollama läuft nicht.

<details><summary>Mehr dazu: Woher weiss der Spielleiter, wo euer Würfel läuft?</summary>

`@McpToolBox("wuerfel")` an der Methode `spielen` in
`spielleiter/src/main/java/workshop/spielleiter/Spielleiter.java` gibt dem Modell die Tools des
MCP-Servers mit dem Namen `wuerfel`. Wo der läuft, steht in
`spielleiter/src/main/resources/application.properties`:

```properties
quarkus.langchain4j.mcp.wuerfel.transport-type=streamable-http
quarkus.langchain4j.mcp.wuerfel.url=http://localhost:8080/mcp
```

Der Spielleiter kennt also weder die Klasse `WuerfelTools` noch die Methode, nur die Adresse. Welche
Tools es gibt und wie man sie aufruft, fragt er beim Server nach, genau wie der Inspector.

</details>

---

**Hier enden die Aufgaben für alle.** Weiter mit Bonus, wenn ihr Zeit habt.

## ✏️ Aufgabe 6: Ein zweites Tool: Probe auf ein Attribut (Bonus)

Bei einer Probe würfelt man 1d20 und zählt den Bonus eines Attributs dazu. Die Abenteurerin hat
Stärke +2, Geschick +1, Klugheit 0. Ab 12 gelingt die Probe.

1. In `WuerfelTools` eine zweite Methode `probe(String attribut)` mit `@Tool` und `@ToolArg`
   schreiben. Sie würfelt mit `service.wuerfeln("1d20")`, zählt den Bonus dazu und meldet, ob die
   Probe gelingt. Bei einem unbekannten Attribut wirft sie eine `IllegalArgumentException` mit
   einer Meldung.
2. Im Inspector neu verbinden (*Servers*, Schalter aus und ein), dann bei *Tools* `probe` mit
   `staerke` und mit `charisma` ausführen.
3. Im Spielleiter *Neues Abenteuer* klicken und „Ich mache eine Stärkeprobe und stemme das Burgtor
   auf.“ versuchen. Welches Tool ruft er auf?

**Fertig, wenn** der Inspector beide Tools zeigt, `charisma` einen *Tool Error* mit eurer Meldung
liefert und ihr gesehen habt, welches Tool der Spielleiter wählt.

<details><summary>Lösung</summary>

```java
record Probe(String attribut, int wurf, int bonus, int ergebnis, boolean gelungen) {
}

@Tool(description = "Würfelt eine Probe auf ein Attribut der Abenteurerin: 1d20 plus den Bonus des Attributs. "
        + "Ab 12 gelingt die Probe. Attribute: staerke (Bonus +2), geschick (+1), klugheit (0).")
Probe probe(@ToolArg(description = "staerke, geschick oder klugheit") String attribut) {
    int bonus = switch (attribut.toLowerCase()) {
        case "staerke", "stärke" -> 2;
        case "geschick" -> 1;
        case "klugheit" -> 0;
        default -> throw new IllegalArgumentException(
                "Unbekanntes Attribut '" + attribut + "'. Erlaubt sind staerke, geschick und klugheit.");
    };
    int wurf = service.wuerfeln("1d20").summe();
    return new Probe(attribut, wurf, bonus, wurf + bonus, wurf + bonus >= 12);
}
```

Im Inspector:

```text
probe staerke  → {"attribut":"staerke","wurf":4,"bonus":2,"ergebnis":6,"gelungen":false}
probe charisma → Tool Error: … Unbekanntes Attribut 'charisma'. Erlaubt sind staerke, geschick und klugheit.
```

Im Spielleiter, zwei Abenteuer:

```text
Ich mache eine Stärkeprobe und stemme das Burgtor auf.  → 🎲 probe({"attribut":"staerke"})
Ich schleiche mich an der Wache vorbei.                 → 🎲 probe({"attribut":"geschick"}), beide Male
Ich trete die Kellertür ein.                            → einmal probe mit staerke, einmal wuerfeln mit 1d20
```

Der Spielleiter muss nicht neu starten: Er holt die Liste der Tools bei jeder Anfrage neu beim
Server (`cache-tool-list=false` in `application.properties`). Sein Systemprompt spricht nur von
`wuerfeln`. Welches Tool passt, entscheidet das Modell nach Name und Beschreibung der Tools.

</details>

## ✏️ Aufgabe 7: Ohne Thinking spielen (Bonus)

`qwen3:8b` denkt vor jeder Antwort nach, das kostet die meiste Zeit.

1. In `spielleiter/src/main/resources/application.properties` diese Zeile ergänzen und speichern:

   ```properties
   quarkus.langchain4j.openai.chat-model.reasoning-effort=none
   ```

2. *Neues Abenteuer* und fünf riskante Aktionen spielen.
3. Wie schnell kommen die Antworten jetzt, und wie oft erscheint eine grüne Zeile?

**Fertig, wenn** ihr beides beobachtet habt. Danach die Zeile wieder löschen.

<details><summary>Auflösung</summary>

Gemessen auf einem MacBook Pro mit M3 Pro, je 11 riskante und 3 harmlose Aktionen pro Durchgang:

| | riskante Aktion gewürfelt | Zeit pro Zug |
|---|---|---|
| mit Thinking | 11 von 11 | 15 bis 38 s, im Mittel 28 s |
| ohne Thinking | 13 von 33 (drei Durchgänge) | 6 bis 16 s, im Mittel 8 bis 9 s |

Ohne Thinking ist der Spielleiter drei- bis viermal schneller, würfelt aber bei mehr als der
Hälfte der riskanten Aktionen nicht und erfindet den Ausgang. Harmlose Aktionen hat er in beiden
Fällen nie gewürfelt.

</details>

## ✏️ Aufgabe 8: Wie viel hängt an der Beschreibung? (Knobelaufgabe)

1. In `WuerfelTools.java` bei der Methode `wuerfeln` die beiden Beschreibungen durch je ein Wort
   ersetzen und speichern. Wer in Aufgabe 6 `probe` geschrieben hat, kommentiert diese Methode für
   den Versuch aus.

   ```java
   @Tool(description = "Tool")
   Wurf wuerfeln(@ToolArg(description = "Text") String notation) {
   ```

2. Vermuten: Würfelt der Spielleiter noch? Und was trägt er bei `notation` ein?
3. *Neues Abenteuer* und drei riskante Aktionen spielen. In den grünen Zeilen auf das Argument
   `notation` und auf das Ergebnis achten.
4. In `Spielleiter.java` den Systemprompt lesen: Was weiss das Modell über das Tool, auch ohne
   eure Beschreibung?

**Fertig, wenn** ihr eine Erklärung für das habt, was ihr beobachtet. Danach eure Beschreibungen
wiederherstellen.

<details><summary>Auflösung</summary>

Gemessen auf einem MacBook Pro mit M3 Pro, drei Abenteuer mit je drei riskanten Aktionen:

| | von 9 Aktionen |
|---|---|
| Tool `wuerfeln` aufgerufen | 9 |
| erster Aufruf mit falscher Notation, also *Tool Error* | 4 |
| davon nach dem Fehler mit `1d20` nochmals gewürfelt | 2 |
| davon ohne gültigen Wurf weitererzählt | 2 |

Die vier falschen Argumente:

```text
🎲 wuerfeln({"notation":"Schlag gegen die Kellertür"}) → … Unbekannte Notation …
🎲 wuerfeln({"notation":"14"}) → … Unbekannte Notation …
🎲 wuerfeln({"notation":"Du schleichest dich an der Wache vorbei und würfelst eine 14."}) → … Unbekannte Notation …
🎲 wuerfeln({"notation":"Du kletterst über die Burgmauer, deine Finger krallen sich an den Stein, während der Wind deine Robe umspielts."}) → … Unbekannte Notation …
```

Der Spielleiter ruft das Tool weiterhin jedes Mal auf, denn sein Systemprompt nennt `wuerfeln` und
`1d20` beim Namen. Was bei `notation` hingehört, sagt ihm aber nur noch das Wort „Text“, und in
vier von neun Fällen schreibt er dort Text hinein, zweimal samt einer selbst erfundenen 14. Die
Fehlermeldung des Service nennt Beispiele für die Notation; mit ihr gelang zweimal der zweite
Versuch. Mit eurer Beschreibung aus Aufgabe 2 steht dasselbe schon vor dem ersten Aufruf da.

Ein fremder Host wie Claude Code oder LM Studio hat keinen Systemprompt, der euer Tool erwähnt.
Dort ist die Beschreibung alles, was das Modell über euer Tool weiss.

</details>

## Wenn etwas klemmt

| Was ihr seht | Was hilft |
|---|---|
| `Port 8080 seems to be in use` beim Start | Meist läuft noch ein alter Service. Mit `lsof -i :8080` (Windows: `netstat -ano \| findstr :8080`) den Prozess suchen und beenden. |
| Port 8080 braucht ein anderes Programm | In `wuerfel-service/src/main/resources/application.properties` `quarkus.http.port` ändern, dieselbe Nummer im Befehl für den Inspector und in `quarkus.langchain4j.mcp.wuerfel.url` beim Spielleiter eintragen. |
| Inspector: Tool fehlt, alte Beschreibung oder *Error POSTing to endpoint* | Neu verbinden: oben *Servers*, Schalter aus und wieder ein. |
| Browser zeigt „Error restarting Quarkus“ | Compile-Fehler: Meldung mit Datei und Zeile steht auf der Seite und im ersten Terminal. Korrigieren, speichern, neu laden. |
| Compiler: `cannot find symbol … method value()` oder `Symbol nicht gefunden … Methode value()` | `@Tool("…")` durch `@Tool(description = "…")` ersetzen. |
| Spielleiter: keine grüne Zeile | Siehe Aufgabe 5. |
| Der erste Start lädt minutenlang herunter | Der Vorab-Build fehlt, siehe „Vor dem Workshop“. Solange beim Nachbarpaar mitmachen. |

## Hintergrund

Der Spielleiter folgt dem Tutorial von Markus Eisele, „Mastering AI Tool-Calling with Java: Build
Your Own Dungeon Master with Quarkus and LangChain4j“
([dev.to](https://dev.to/myfear/mastering-ai-tool-calling-with-java-build-your-own-dungeon-master-with-quarkus-and-langchain4j-2faf),
Code unter [myfear/ejq_substack_articles](https://github.com/myfear/ejq_substack_articles/tree/main/ai-dungeon-master),
Apache-Lizenz 2.0). Geändert: eingedeutscht, Ollama statt OpenAI, und der Würfel ist ein MCP-Tool in
einem eigenen Service statt einer Java-Methode in derselben App.

Versionen: Quarkus 3.40.1, Quarkus MCP Server 2.0.1, Quarkus LangChain4j 1.13.3, Gradle 9.7.1,
MCP Inspector 2.11.0, Ollama mit `qwen3:8b`.
