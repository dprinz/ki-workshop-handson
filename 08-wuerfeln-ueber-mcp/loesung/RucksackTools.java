package workshop.abenteuer;

import java.util.Map;

import io.quarkiverse.mcp.server.Tool;
import io.quarkiverse.mcp.server.ToolArg;
import io.quarkiverse.mcp.server.WrapBusinessError;
import jakarta.inject.Inject;

/**
 * Lösung zu Aufgabe 6: Die MCP-Tools zum Rucksack, neben denen zum Würfel: Ein MCP-Server sammelt die Tools aus allen Klassen ein.
 * Ein aufgebrauchter oder unbekannter Gegenstand geht als Tool-Fehler mit Meldung an den Client, nicht als Serverfehler.
 * Zum Übernehmen die ganze Datei nach abenteuer-service/src/main/java/workshop/abenteuer/ kopieren.
 */
@WrapBusinessError(IllegalArgumentException.class)
public class RucksackTools {

    @Inject
    Rucksack rucksack;

    @Tool(description = "Verbraucht einen Gegenstand aus dem Rucksack der Abenteurerin, zum Beispiel wenn sie den "
            + "Heiltrank trinkt, eine Fackel anzündet oder ein Wurfmesser wirft. Immer zuerst aufrufen und erst danach "
            + "erzählen: Ist der Gegenstand aufgebraucht, kommt ein Fehler, und die Aktion ist nicht möglich. "
            + "Liefert, was danach noch im Rucksack ist.")
    Map<String, Integer> gegenstandVerbrauchen(
            @ToolArg(description = "Name des Gegenstands, zum Beispiel Heiltrank") String gegenstand) {
        return rucksack.verbrauchen(gegenstand);
    }

    @Tool(description = "Zeigt, welche Gegenstände noch im Rucksack der Abenteurerin sind und wie viele davon. "
            + "Aufrufen, wenn sie in den Rucksack schaut oder du nicht sicher bist, was sie noch hat.")
    Map<String, Integer> rucksackInhalt() {
        return rucksack.inhalt();
    }
}
