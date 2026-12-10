package workshop.abenteuer;

import java.util.List;

/** Ergebnis eines Wurfs: jeder einzelne Würfel, der Bonus und die Summe. */
public record Wurf(String notation, List<Integer> augen, int bonus, int summe) {
}
