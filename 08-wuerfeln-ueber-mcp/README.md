# Würfeln über MCP

Ein kleiner Quarkus-Service würfelt für Rollenspiele, bisher nur über REST. Ihr macht daraus
zusätzlich einen MCP-Server, testet ihn im MCP Inspector und lasst dann einen fertigen Spielleiter
darauf los: ein Sprachmodell, das ein Abenteuer erzählt und für riskante Aktionen euren Würfel
aufruft.

**Zu zweit, 35 Minuten.** Ihr braucht drei Terminals nebeneinander und einen Browser. Was ihr tun
sollt, steht bei ✏️.

**Für alle**

1. Den Würfel-Service starten *(Einstieg)*
2. Ein MCP-Tool schreiben
3. Das Tool im MCP Inspector testen
4. Den Spielleiter würfeln lassen
5. Warum überhaupt ein Tool?

**Bonus**

6. Ein zweites Tool: Probe auf ein Attribut
7. Ohne Thinking spielen

## Was wo läuft

| Teil | Port | Was es ist |
|---|---|---|
| `wuerfel-service` | 8080 | euer Service: REST-Endpunkt, ab Aufgabe 2 auch MCP-Server |
| MCP Inspector | 6274 | Testwerkzeug für MCP-Server, wie Postman für REST |
| `spielleiter` | 8081 | fertige Quarkus-App mit LangChain4j: Webseite, Sprachmodell, MCP-Client |
| Ollama | 11434 | das Sprachmodell `qwen3:8b` auf eurem Laptop |

Der Spielleiter fragt Ollama nach der nächsten Antwort. Will das Modell würfeln, ruft der
Spielleiter über MCP euer Tool im Würfel-Service auf und gibt das Ergebnis an das Modell zurück.

Vorher installiert: JDK 21 oder neuer, Node.js 22 oder neuer, Ollama mit `qwen3:8b`. Die Befehle
unten sind für macOS und Linux; unter Windows heisst es `.\gradlew.bat` statt `./gradlew`.

## ✏️ Aufgabe 1: Den Würfel-Service starten (Einstieg)

1. Im ersten Terminal den Service im Dev-Modus starten. Der erste Start dauert etwa eine halbe
   Minute; fertig ist er, wenn `Listening on: http://localhost:8080` erscheint.

   ```bash
   cd wuerfel-service && ./gradlew quarkusDev
   ```

2. Im Browser <http://localhost:8080/wuerfel/2d6+3> öffnen: zwei sechsseitige Würfel plus 3.
3. In `wuerfel-service/src/main/java/workshop/wuerfel/` die drei Klassen ansehen:
   `WuerfelService` würfelt, `WuerfelResource` ist der REST-Endpunkt, `WuerfelTools` ist noch leer.

**Fertig, wenn** der Browser ein JSON mit `augen` und `summe` zeigt.

Das Terminal bleibt offen, der Service läuft weiter. Im Dev-Modus übernimmt Quarkus jede
gespeicherte Änderung beim nächsten Aufruf, ohne Neustart von Hand.

## ✏️ Aufgabe 2: Ein MCP-Tool schreiben

Ein MCP-Tool ist eine Methode, die ein Sprachmodell aufrufen kann. Mit der Extension
`quarkus-mcp-server` (schon in `build.gradle.kts`) braucht es dafür zwei Annotationen.

1. `WuerfelTools.java` öffnen.
2. Eine Methode `wuerfeln(String notation)` schreiben, die `service.wuerfeln(notation)` zurückgibt.
3. Die Methode mit `@Tool(description = "…")` annotieren und den Parameter mit
   `@ToolArg(description = "…")`. Die Beschreibungen sind für das Modell: Was tut das Tool, und
   wie sieht eine Notation aus?
4. Speichern.

**Fertig, wenn** die Methode da ist. Ob sie funktioniert, zeigt Aufgabe 3.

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

## ✏️ Aufgabe 3: Das Tool im MCP Inspector testen

1. Im zweiten Terminal den Inspector starten. Er öffnet den Browser selbst; sonst die Adresse
   mit `MCP_INSPECTOR_API_TOKEN=…` aus dem Terminal kopieren.

   ```bash
   npx @modelcontextprotocol/inspector@2.11.0 --transport http --server-url http://localhost:8080/mcp
   ```

2. Beim Server `localhost:8080` den Schalter von *Disconnected* auf *Connected* stellen. Den
   grauen Hinweis „Read-only session“ darüber ignorieren.
3. Oben auf *Tools* wechseln und links `wuerfeln` anklicken. Unter dem Namen steht eure
   Beschreibung, genau das liest später das Modell.
4. Bei `notation` den Wert `2d6+3` eintragen und *Execute Tool* klicken.
5. Dasselbe mit `zwei Würfel`.

**Fertig, wenn** unter *Results* ein JSON mit `augen` und `summe` steht und ihr bei `zwei Würfel`
den roten *Tool Error* gesehen habt.

Der Fehler ist Absicht: `@WrapBusinessError` über der Klasse schickt die Meldung aus dem Service
als Tool-Fehler an den Client, statt als Serverfehler. So kann das Modell sie lesen und es mit
einer richtigen Notation nochmals versuchen.

Fehlt ein Tool oder meldet *Execute Tool* den Fehler *Error POSTing to endpoint*, hat Quarkus den
Service nach einer Änderung neu gestartet und die alte Verbindung gilt nicht mehr: oben *Servers*,
Schalter aus und wieder ein.

## ✏️ Aufgabe 4: Den Spielleiter würfeln lassen

1. Im dritten Terminal den Spielleiter starten; fertig ist er bei
   `Listening on: http://localhost:8081`.

   ```bash
   cd spielleiter && ./gradlew quarkusDev
   ```

2. Im Browser <http://localhost:8081> öffnen und *Neues Abenteuer* klicken. Jede Antwort dauert
   20 bis 40 Sekunden, auf langsameren Laptops länger.
3. Etwas Riskantes versuchen, zum Beispiel „Ich trete die Kellertür ein.“ oder „Ich schleiche mich
   an der Wache vorbei.“
4. Im ersten Terminal nachsehen: Die Zeile `Gewürfelt: 1d20 → …` kommt aus eurem Service.
5. In `spielleiter/src/main/java/workshop/spielleiter/Spielleiter.java` und
   `spielleiter/src/main/resources/application.properties` suchen: Woher weiss der Spielleiter,
   wo euer Würfel läuft?

**Fertig, wenn** im Verlauf eine grüne Zeile `🎲 wuerfeln({"notation":"1d20"}) → …` steht und ihr
die Stelle gefunden habt.

Bei „Ich bestelle ein Bier.“ würfelt der Spielleiter nicht. Ob ein Tool nötig ist, entscheidet das
Modell selbst, nach dem Systemprompt in `Spielleiter.java`.

<details><summary>Lösung zu Schritt 5</summary>

`@McpToolBox("wuerfel")` an der Methode `spielen` gibt dem Modell die Tools des MCP-Servers mit dem
Namen `wuerfel`. Wo der läuft, steht in `application.properties`:

```properties
quarkus.langchain4j.mcp.wuerfel.transport-type=streamable-http
quarkus.langchain4j.mcp.wuerfel.url=http://localhost:8080/mcp
```

Der Spielleiter kennt also weder die Klasse `WuerfelTools` noch die Methode, nur die Adresse. Welche
Tools es gibt und wie man sie aufruft, fragt er beim Server nach, genau wie der Inspector.

</details>

## ✏️ Aufgabe 5: Warum überhaupt ein Tool?

Ein Sprachmodell kann auch selbst Zahlen nennen. Der Knopf *Modell selbst würfeln lassen* bittet
es, zehnmal 1d20 zu würfeln, ohne Tool.

1. Vermuten: Sehen die Zahlen aus wie echte Würfe?
2. Den Knopf zwei- oder dreimal klicken und die Listen vergleichen.
3. Zum Vergleich in Aufgabe 3 im Inspector ein paarmal `1d20` würfeln.

**Fertig, wenn** ihr eine Auffälligkeit in den Listen des Modells gefunden habt.

<details><summary>Auflösung</summary>

Vier Listen von `qwen3:8b` aus einem Lauf vom 10. November 2026:

```text
17, 5, 12, 3, 19, 8, 14, 2, 16, 9
15, 7, 19, 3, 12, 18, 5, 14, 9, 20
15, 7, 20, 11, 3, 18, 1, 13, 9, 12
15, 7, 20, 3, 12, 19, 5, 1, 14, 9
```

Keine Liste enthält eine Zahl zweimal. Bei zehn echten Würfen mit einem d20 kommt das nur in
etwa 6 von 100 Fällen vor; meist ist mindestens eine Zahl doppelt. Drei von vier Listen beginnen
mit 15 und 7, und 3 und 9 stehen in allen vier. Das Modell schreibt Zahlen, die nach Zufall
aussehen sollen, und das ist etwas anderes als Zufall. Für alles, was exakt, zufällig oder aktuell
sein muss, bekommt das Modell deshalb ein Tool: Würfel, Rechner, Datenbank, Uhrzeit.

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

Im Inspector, Lauf vom 10. November 2026:

```text
probe staerke  → {"attribut":"staerke","wurf":4,"bonus":2,"ergebnis":6,"gelungen":false}
probe charisma → Tool Error: … Unbekanntes Attribut 'charisma'. Erlaubt sind staerke, geschick und klugheit.
```

Im Spielleiter, zwei Abenteuer vom 10. November 2026:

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

Gemessen auf einem MacBook Pro mit M3 Pro, je 11 riskante und 3 harmlose Aktionen pro Durchgang,
10. November 2026:

| | riskante Aktion gewürfelt | Zeit pro Zug |
|---|---|---|
| mit Thinking | 11 von 11 | 15 bis 38 s, im Mittel 28 s |
| ohne Thinking | 13 von 33 (drei Durchgänge) | 6 bis 16 s, im Mittel 8 bis 9 s |

Ohne Thinking ist der Spielleiter drei- bis viermal schneller, würfelt aber bei mehr als der
Hälfte der riskanten Aktionen nicht und erfindet den Ausgang. Harmlose Aktionen hat er in beiden
Fällen nie gewürfelt.

</details>

## Hintergrund

Der Spielleiter folgt dem Tutorial von Markus Eisele, „Mastering AI Tool-Calling with Java: Build
Your Own Dungeon Master with Quarkus and LangChain4j“
([dev.to](https://dev.to/myfear/mastering-ai-tool-calling-with-java-build-your-own-dungeon-master-with-quarkus-and-langchain4j-2faf),
Code unter [myfear/ejq_substack_articles](https://github.com/myfear/ejq_substack_articles/tree/main/ai-dungeon-master),
Apache-Lizenz 2.0). Geändert: eingedeutscht, Ollama statt OpenAI, und der Würfel ist ein MCP-Tool in
einem eigenen Service statt einer Java-Methode in derselben App.

Versionen: Quarkus 3.40.1, Quarkus MCP Server 2.0.1, Quarkus LangChain4j 1.13.3, Gradle 9.7.1,
MCP Inspector 2.11.0, Ollama mit `qwen3:8b`.
