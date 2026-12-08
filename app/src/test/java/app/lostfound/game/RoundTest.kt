package app.lostfound.game

import app.lostfound.data.Patch
import org.junit.Assert.assertTrue
import org.junit.Test
import kotlin.random.Random

class RoundTest {
    /** #2: a thing painted a few pixels wide is never on a tag, though it may still lie in the scene. */
    @Test fun tinySpotsAreNeverAskedFor() {
        val patches = (0 until 10).flatMap { i -> listOf(Patch("big$i", i * 100, 0, 60, 60, "b$i"), Patch("big$i", i * 100, 200, 60, 60, "c$i")) } +
            Patch("pen", 50, 500, 26, 34, "pen") + Patch("big0", 300, 500, 20, 20, "tiny")
        repeat(200) { seed ->
            val l = Rounds.make(patches, Random(seed))
            assertTrue(l.targets.none { it.item == "pen" })
            val asked = l.targets.map { it.item }.toSet()
            assertTrue(l.placed.filter { it.item in asked }.all { it.w * it.h >= Rounds.TINY })
        }
    }
}
