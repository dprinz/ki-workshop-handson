package workshop.abenteuer;

import java.util.Map;

import io.quarkiverse.mcp.server.Tool;
import io.quarkiverse.mcp.server.ToolArg;
import io.quarkiverse.mcp.server.WrapBusinessError;
import jakarta.inject.Inject;

/**
 * Die MCP-Tools zum Rucksack, neben denen zum Würfel: Ein MCP-Server sammelt die Tools aus allen Klassen ein.
 * Ein aufgebrauchter oder unbekannter Gegenstand geht als Tool-Fehler mit Meldung an den Client, nicht als Serverfehler.
 */
@WrapBusinessError(IllegalArgumentException.class)
public class RucksackTools {

    @Inject
    Rucksack rucksack;

    // Aufgabe 6: Hier kommen die Methoden gegenstandVerbrauchen(String gegenstand) und rucksackInhalt() hin.
    // Sie rufen rucksack.verbrauchen(...) und rucksack.inhalt() auf. Die Beschreibungen formuliert ihr selbst.
}
