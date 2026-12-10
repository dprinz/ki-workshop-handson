package workshop.abenteuer;

import java.util.LinkedHashMap;
import java.util.Map;
import java.util.stream.Collectors;

import org.jboss.logging.Logger;

import jakarta.enterprise.context.ApplicationScoped;

/**
 * Der Rucksack der Abenteurerin: Was drin ist, steht hier im Service, nicht im Chatverlauf des Modells.
 * Was verbraucht ist, ist weg, bis ein neues Abenteuer beginnt.
 */
@ApplicationScoped
public class Rucksack {

    private static final Logger LOG = Logger.getLogger(Rucksack.class);

    private final Map<String, Integer> inhalt = new LinkedHashMap<>();

    public Rucksack() {
        neuPacken();
    }

    public synchronized void neuPacken() {
        inhalt.clear();
        inhalt.put("Heiltrank", 1);
        inhalt.put("Fackel", 2);
        inhalt.put("Wurfmesser", 3);
    }

    /** Was noch drin ist: Gegenstand und Anzahl. Aufgebrauchtes kommt nicht mehr vor. */
    public synchronized Map<String, Integer> inhalt() {
        Map<String, Integer> rest = new LinkedHashMap<>(inhalt);
        rest.values().removeIf(anzahl -> anzahl == 0);
        return rest;
    }

    /**
     * Nimmt ein Stück des Gegenstands heraus und liefert, was danach noch drin ist.
     * Gibt es den Gegenstand nicht oder ist er aufgebraucht, kommt eine IllegalArgumentException mit Meldung.
     */
    public synchronized Map<String, Integer> verbrauchen(String gegenstand) {
        String gesucht = gegenstand == null ? "" : gegenstand.strip();
        String name = inhalt.keySet().stream().filter(k -> k.equalsIgnoreCase(gesucht)).findFirst()
                .orElseThrow(() -> new IllegalArgumentException(
                        "Im Rucksack ist kein Gegenstand '" + gesucht + "'. " + vorhanden()));
        if (inhalt.get(name) == 0) {
            throw new IllegalArgumentException("Aufgebraucht: Im Rucksack ist kein Stück '" + name + "' mehr. " + vorhanden());
        }
        inhalt.merge(name, -1, Integer::sum);
        LOG.infof("Verbraucht: %s → noch im Rucksack: %s", name, inhalt());
        return inhalt();
    }

    private String vorhanden() {
        String rest = inhalt.entrySet().stream().filter(e -> e.getValue() > 0)
                .map(e -> e.getKey() + " (" + e.getValue() + ")").collect(Collectors.joining(", "));
        return rest.isEmpty() ? "Der Rucksack ist leer." : "Vorhanden: " + rest + ".";
    }
}
