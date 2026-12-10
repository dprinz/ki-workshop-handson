package workshop.abenteuer;

import io.quarkiverse.mcp.server.Tool;
import io.quarkiverse.mcp.server.ToolArg;
import io.quarkiverse.mcp.server.WrapBusinessError;
import jakarta.inject.Inject;

/**
 * Der MCP-Adapter neben dem REST-Endpunkt: dieselbe Logik, ein anderer Eingang.
 * Eine falsche Notation geht als Tool-Fehler mit Meldung an den Client, nicht als Serverfehler.
 */
@WrapBusinessError(IllegalArgumentException.class)
public class WuerfelTools {

    @Inject
    WuerfelService service;

    // Aufgabe 2: Hier kommt die Methode wuerfeln(String notation) hin, die das Sprachmodell aufrufen kann.
    // Vorbild ist wuerfeln(...) in WuerfelResource: Dort macht @GET daraus einen REST-Endpunkt,
    // hier macht @Tool daraus ein MCP-Tool. Die Beschreibungen in @Tool und @ToolArg liest das Modell,
    // mehr sieht es von diesem Service nicht. Formuliert sie selbst.
    //
    // Welches @Tool? Das aus io.quarkiverse.mcp.server (Import oben), geschrieben @Tool(description = "...").
    // Das @Tool("...") von der Folie vor der Übung gehört zu LangChain4j und kompiliert hier nicht.
}
