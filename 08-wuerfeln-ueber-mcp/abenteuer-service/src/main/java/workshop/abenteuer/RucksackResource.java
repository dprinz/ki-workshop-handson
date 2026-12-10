package workshop.abenteuer;

import java.util.Map;

import jakarta.inject.Inject;
import jakarta.ws.rs.GET;
import jakarta.ws.rs.POST;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.core.MediaType;

/** Der Rucksack über REST: GET /rucksack zeigt den Inhalt, POST /rucksack/neu packt ihn für ein neues Abenteuer. */
@Path("/rucksack")
@Produces(MediaType.APPLICATION_JSON)
public class RucksackResource {

    @Inject
    Rucksack rucksack;

    @GET
    public Map<String, Integer> inhalt() {
        return rucksack.inhalt();
    }

    @POST
    @Path("/neu")
    public Map<String, Integer> neuPacken() {
        rucksack.neuPacken();
        return rucksack.inhalt();
    }
}
