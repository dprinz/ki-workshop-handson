package workshop.spielleiter;

import dev.langchain4j.service.MemoryId;
import dev.langchain4j.service.Result;
import dev.langchain4j.service.SystemMessage;
import dev.langchain4j.service.UserMessage;
import io.quarkiverse.langchain4j.RegisterAiService;
import io.quarkiverse.langchain4j.mcp.runtime.McpToolBox;

/**
 * Der Spielleiter nach dem Tutorial von Markus Eisele („Build Your Own Dungeon Master with Quarkus and LangChain4j“),
 * eingedeutscht. Statt eines Java-Tools im selben Prozess bekommt er die Tools des MCP-Servers „abenteuer“.
 */
@RegisterAiService
public interface Spielleiter {

    @SystemMessage("""
            Du bist Spielleiter eines kurzen Text-Abenteuers in einer Fantasy-Welt. Der Spieler ist eine Abenteurerin
            mit einem rostigen Schwert und einem Heiltrank.

            Würfelregel: Versucht der Spieler etwas, das scheitern kann (angreifen, schleichen, stehlen, überreden,
            aufbrechen, klettern, springen), rufst du zuerst das Tool wuerfeln mit einem 20-seitigen Würfel auf und erzählst erst danach.
            Ab 12 gelingt die Aktion, darunter scheitert sie. Erfinde nie selbst eine Zahl, nimm das Ergebnis des Tools,
            und nenne die gewürfelte Zahl in der Erzählung. Bei Misserfolg erzählst du die Folgen, gern mit etwas Humor.

            Beschreibe Orte, Figuren und die Folgen jeder Aktion anschaulich, aber knapp, in höchstens fünf Sätzen.
            Antworte auf Deutsch. Ende jede Antwort mit zwei oder drei Möglichkeiten, was der Spieler als Nächstes tun kann.
            """)
    @McpToolBox("abenteuer")
    Result<String> spielen(@MemoryId String spiel, @UserMessage String aktion);
}
