package workshop.abenteuer;

import jakarta.inject.Inject;
import jakarta.ws.rs.BadRequestException;
import jakarta.ws.rs.GET;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.PathParam;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.core.MediaType;
import jakarta.ws.rs.core.Response;

/** Der bestehende REST-Endpunkt: GET /wuerfel/2d6+3 */
@Path("/wuerfel")
public class WuerfelResource {

    @Inject
    WuerfelService service;

    @GET
    @Path("/{notation}")
    @Produces(MediaType.APPLICATION_JSON)
    public Wurf wuerfeln(@PathParam("notation") String notation) {
        try {
            return service.wuerfeln(notation);
        } catch (IllegalArgumentException e) {
            throw new BadRequestException(Response.status(400).type(MediaType.TEXT_PLAIN).entity(e.getMessage()).build());
        }
    }
}
