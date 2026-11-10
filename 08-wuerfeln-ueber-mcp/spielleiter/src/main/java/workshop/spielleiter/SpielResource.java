package workshop.spielleiter;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

import dev.langchain4j.service.Result;
import dev.langchain4j.service.tool.ToolExecution;
import jakarta.inject.Inject;
import jakarta.ws.rs.POST;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.core.MediaType;

/** REST-Endpunkte für die Chat-Seite. Jedes neue Abenteuer bekommt einen eigenen Verlauf. */
@Path("/spiel")
@Produces(MediaType.APPLICATION_JSON)
public class SpielResource {

    /** Was das Modell an Tools aufgerufen hat: Name, Argumente als JSON, Ergebnis als Text. */
    public record Aufruf(String tool, String argumente, String ergebnis) {
    }

    public record Antwort(String spiel, String erzaehlung, List<Aufruf> aufrufe) {
    }

    @Inject
    Spielleiter spielleiter;

    @Inject
    Zufall zufall;

    @POST
    @Path("/start")
    public Antwort start() {
        String spiel = UUID.randomUUID().toString();
        return antwort(spiel, spielleiter.spielen(spiel,
                "Ein neues Spiel beginnt. Beschreibe die Anfangsszene in einer Taverne und biete die ersten Möglichkeiten an."));
    }

    @POST
    @Path("/{spiel}/aktion")
    public Antwort aktion(@jakarta.ws.rs.PathParam("spiel") String spiel, String aktion) {
        return antwort(spiel, spielleiter.spielen(spiel, aktion));
    }

    @POST
    @Path("/ohne-wuerfel")
    @Produces(MediaType.TEXT_PLAIN)
    public String ohneWuerfel() {
        return zufall.zehnmalWuerfeln();
    }

    private static Antwort antwort(String spiel, Result<String> ergebnis) {
        List<Aufruf> aufrufe = new ArrayList<>();
        for (ToolExecution t : ergebnis.toolExecutions()) {
            aufrufe.add(new Aufruf(t.request().name(), t.request().arguments(), t.result()));
        }
        return new Antwort(spiel, ergebnis.content(), aufrufe);
    }
}
