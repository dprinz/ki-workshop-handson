package workshop.abenteuer;

import java.security.SecureRandom;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.jboss.logging.Logger;

import jakarta.enterprise.context.ApplicationScoped;

/**
 * Würfelt nach der Notation aus Rollenspielen: Anzahl, „d“ oder „W“, Seiten, optional ein Bonus.
 * Beispiele: 1d20, 2d6+3, 3W6, d8-1.
 */
@ApplicationScoped
public class WuerfelService {

    private static final Logger LOG = Logger.getLogger(WuerfelService.class);
    private static final Pattern NOTATION = Pattern.compile("(\\d*)[dDwW](\\d+)\\s*([+-]\\s*\\d+)?");

    private final Random zufall = new SecureRandom();

    public Wurf wuerfeln(String notation) {
        Matcher m = NOTATION.matcher(notation == null ? "" : notation.strip());
        if (!m.matches()) {
            throw new IllegalArgumentException(
                    "Unbekannte Notation '" + notation + "'. Erwartet wird zum Beispiel 1d20, 2d6+3 oder 3W6.");
        }
        int anzahl = m.group(1).isEmpty() ? 1 : Integer.parseInt(m.group(1));
        int seiten = Integer.parseInt(m.group(2));
        int bonus = m.group(3) == null ? 0 : Integer.parseInt(m.group(3).replace(" ", ""));
        if (anzahl < 1 || anzahl > 100) {
            throw new IllegalArgumentException("Es gehen 1 bis 100 Würfel auf einmal, nicht " + anzahl + ".");
        }
        if (seiten < 2 || seiten > 1000) {
            throw new IllegalArgumentException("Ein Würfel hat 2 bis 1000 Seiten, nicht " + seiten + ".");
        }

        List<Integer> augen = new ArrayList<>();
        for (int i = 0; i < anzahl; i++) {
            augen.add(zufall.nextInt(seiten) + 1);
        }
        int summe = augen.stream().mapToInt(Integer::intValue).sum() + bonus;
        Wurf wurf = new Wurf(notation.strip(), augen, bonus, summe);
        LOG.infof("Gewürfelt: %s → %s, Summe %d", wurf.notation(), augen, summe);
        return wurf;
    }
}
