package app.lostfound.game

import app.lostfound.data.Patch
import kotlin.random.Random

/** How a tag asks for its item: by name, by silhouette, in the owner's words, or as a pair of the same thing. */
enum class Kind { NAME, SIL, RIDDLE, PAIR }

data class Target(val item: String, val kind: Kind, val need: Int)

/**
 * One order: the tags to fill and the painted-in layers on the scene this time.
 * [gold] is the index in [placed] of a golden variant, or -1.
 */
data class Layout(val targets: List<Target>, val placed: List<Patch>, val gold: Int)

object Rounds {
    /** Chance of a golden variant somewhere in a round. */
    const val GOLD_CHANCE = 0.06

    /**
     * Picks five single items and one pair and a free painted spot for each; the other items go wherever a
     * painted spot is still free. Layers never overlap, so each tap belongs to one thing. A spot painted too small to
     * make out (a pen a few pixels wide, #2) is never asked for; the thing may still lie there for the eye.
     */
    fun make(patches: List<Patch>, rnd: Random = Random.Default): Layout {
        val byItem = patches.groupBy { it.item }
        val seen = patches.filter { it.w * it.h >= TINY }.groupBy { it.item }
        repeat(120) {
            val items = byItem.keys.shuffled(rnd)
            val pairId = items.firstOrNull { id -> seen[id].orEmpty().let { ps -> ps.any { a -> ps.any { b -> a != b && !overlap(a, b) } } } }
            val singles = items.filter { it != pairId && it in seen }.take(5)
            if (singles.size < 5) return@repeat
            val placed = mutableListOf<Patch>()
            fun put(id: String, from: Map<String, List<Patch>> = seen): Boolean {
                val free = from.getValue(id).filter { p -> placed.none { overlap(it, p) } }
                if (free.isEmpty()) return false
                placed += free.random(rnd)
                return true
            }
            var ok = pairId == null || (put(pairId) && put(pairId))
            for (id in singles) if (ok) ok = put(id)
            if (!ok) return@repeat
            for (id in items) if (id != pairId && id !in singles) put(id, byItem)
            val kinds = listOf(Kind.NAME, Kind.NAME, Kind.SIL, Kind.SIL, Kind.RIDDLE).shuffled(rnd)
            val targets = singles.mapIndexed { i, id -> Target(id, kinds[i], 1) } + listOfNotNull(pairId?.let { Target(it, Kind.PAIR, 2) })
            val gold = if (rnd.nextDouble() < GOLD_CHANCE) rnd.nextInt(placed.size) else -1
            return Layout(targets.shuffled(rnd), placed, gold)
        }
        error("no layout for ${patches.size} patches")
    }

    /** Smallest painted spot, in scene pixels, that a tag may ask for. */
    const val TINY = 1500

    fun overlap(a: Patch, b: Patch) = !(a.x + a.w <= b.x || b.x + b.w <= a.x || a.y + a.h <= b.y || b.y + b.h <= a.y)
}

/** Stars for a finished order: all found, no hints, and quick. */
fun starsFor(seconds: Int, hints: Int): Int = 1 + (if (hints == 0) 1 else 0) + (if (seconds <= FAST_SECONDS) 1 else 0)

const val FAST_SECONDS = 90
