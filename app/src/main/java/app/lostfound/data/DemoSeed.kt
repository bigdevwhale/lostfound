package app.lostfound.data

/** `-Pdemo`: a clerk a few weeks in, for screenshots. */
object DemoSeed {
    suspend fun run(store: Store, worlds: Worlds) {
        val scenes = worlds.all.map { it.id }
        store.setProfile {
            Profile(
                stars = scenes.take(14).mapIndexed { i, s -> s to (3 - i % 3) }.toMap(),
                best = scenes.take(14).associateWith { 70 + it.length * 5 },
                orders = 41,
                cabinet = worlds.all.take(30).filterIndexed { i, _ -> i % 3 == 0 || i < 3 }.take(9).mapIndexedNotNull { i, w -> w.items.keys.elementAtOrNull((i * 5) % w.items.size)?.let { "${w.id}:$it" } },
                greeted = true,
                found = 312, clean = 9, solo = 14, hintsTotal = 23, nights = 4, bestCombo = 6, fastest = 74,
                days = (0L..5L).map { java.time.LocalDate.now().toEpochDay() - it },
                awards = listOf("first", "orders10", "found100", "three", "clean", "solo", "night", "combo5", "gold", "town", "travel5"),
            )
        }
    }
}
