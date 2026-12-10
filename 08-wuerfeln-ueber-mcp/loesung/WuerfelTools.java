package workshop.abenteuer;

import io.quarkiverse.mcp.server.Tool;
import io.quarkiverse.mcp.server.ToolArg;
import io.quarkiverse.mcp.server.WrapBusinessError;
import jakarta.inject.Inject;

/**
 * Lösung: der MCP-Adapter neben dem REST-Endpunkt, dieselbe Logik, ein anderer Eingang.
 * Eine falsche Notation geht als Tool-Fehler mit Meldung an den Client, nicht als Serverfehler.
 * Zum Übernehmen die ganze Datei nach abenteuer-service/src/main/java/workshop/abenteuer/ kopieren.
 */
@WrapBusinessError(IllegalArgumentException.class)
public class WuerfelTools {

    @Inject
    WuerfelService service;

    // Aufgabe 2
    @Tool(description = "Würfelt mit Rollenspiel-Würfeln und liefert jeden Würfel und die Summe.")
    Wurf wuerfeln(
            @ToolArg(description = "Notation: Anzahl, d, Seiten, optional Bonus. Beispiele: 1d20 für einen 20-seitigen Würfel, "
                    + "2d6 für zwei sechsseitige Würfel, 2d8+3 für zwei achtseitige Würfel plus 3.")
            String notation) {
        return service.wuerfeln(notation);
    }
}
