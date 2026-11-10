package workshop.spielleiter;

import dev.langchain4j.service.UserMessage;
import io.quarkiverse.langchain4j.RegisterAiService;

/** Dasselbe Modell ohne Tools: Es soll selbst würfeln. Für die Bonusaufgabe. */
@RegisterAiService
public interface Zufall {

    @UserMessage("""
            Würfle zehnmal mit einem zwanzigseitigen Würfel (1d20). Antworte nur mit den zehn Zahlen,
            durch Komma getrennt, ohne weiteren Text.
            """)
    String zehnmalWuerfeln();
}
