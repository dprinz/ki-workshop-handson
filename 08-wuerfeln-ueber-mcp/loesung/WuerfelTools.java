package workshop.wuerfel;

import io.quarkiverse.mcp.server.Tool;
import io.quarkiverse.mcp.server.ToolArg;
import io.quarkiverse.mcp.server.WrapBusinessError;
import jakarta.inject.Inject;

/**
 * Lösung: der MCP-Adapter neben dem REST-Endpunkt, dieselbe Logik, ein anderer Eingang.
 * Eine falsche Notation geht als Tool-Fehler mit Meldung an den Client, nicht als Serverfehler.
 * Zum Übernehmen die ganze Datei nach wuerfel-service/src/main/java/workshop/wuerfel/ kopieren.
 */
@WrapBusinessError(IllegalArgumentException.class)
public class WuerfelTools {

    @Inject
    WuerfelService service;

    // Aufgabe 2
    @Tool(description = "Würfelt mit Rollenspiel-Würfeln und liefert jeden Würfel und die Summe. "
            + "Notation: Anzahl, d, Seiten, optional Bonus, zum Beispiel 1d20, 2d6+3 oder 3d6.")
    Wurf wuerfeln(@ToolArg(description = "Die Würfel in Notation, zum Beispiel 1d20 oder 2d6+3") String notation) {
        return service.wuerfeln(notation);
    }

    // Bonus: eine Probe auf ein Attribut der Abenteurerin, 1d20 plus Bonus, ab 12 gelingt sie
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
}
