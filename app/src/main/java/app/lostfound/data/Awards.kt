package app.lostfound.data

/** What one closed order adds to the clerk's record. */
data class OrderResult(
    val scene: String, val stars: Int, val seconds: Int, val gold: String?,
    val misses: Int, val hints: Int, val night: Boolean, val combo: Int, val found: Int,
)

/**
 * A bureau certificate («грамота»): earned once, for a deed in the clerk's record.
 * [progress] gives (have, need) for the ones that count up, so the wall can show how far along a blank one is.
 */
class Award(
    val id: String, private val ru: String, private val en: String, private val ruWhy: String, private val enWhy: String,
    val progress: (Profile, Worlds) -> Pair<Int, Int>,
) {
    val title get() = L(ru, en)
    val why get() = L(ruWhy, enWhy)
    fun earned(p: Profile, w: Worlds) = progress(p, w).let { (have, need) -> have >= need }
}

private fun count(n: Int, f: (Profile, Worlds) -> Int): (Profile, Worlds) -> Pair<Int, Int> = { p, w -> minOf(f(p, w), n) to n }
private fun flag(f: (Profile, Worlds) -> Boolean): (Profile, Worlds) -> Pair<Int, Int> = { p, w -> (if (f(p, w)) 1 else 0) to 1 }

/** Universes with every scene closed at least once. */
private fun doneUniverses(p: Profile, w: Worlds) = w.universes().count { u -> u.all { it.id in p.stars } }
private fun visitedUniverses(p: Profile, w: Worlds) = w.universes().count { u -> u.any { it.id in p.stars } }

/** Longest run of consecutive days with a closed order. */
fun streak(days: List<Long>): Int {
    var best = 0; var run = 0; var prev = Long.MIN_VALUE
    for (d in days.distinct().sorted()) { run = if (d == prev + 1) run + 1 else 1; best = maxOf(best, run); prev = d }
    return best
}

val AWARDS = listOf(
    Award("first", "Первый заказ", "First order", "Закрыть первый заказ", "Close your first order", count(1) { p, _ -> p.orders }),
    Award("orders10", "Своя рука", "Steady hand", "Закрыть 10 заказов", "Close 10 orders", count(10) { p, _ -> p.orders }),
    Award("orders50", "Старожил бюро", "Bureau old-timer", "Закрыть 50 заказов", "Close 50 orders", count(50) { p, _ -> p.orders }),
    Award("orders150", "Живая легенда", "Living legend", "Закрыть 150 заказов", "Close 150 orders", count(150) { p, _ -> p.orders }),
    Award("found100", "Сотня находок", "A hundred finds", "Найти 100 вещей", "Find 100 things", count(100) { p, _ -> p.found }),
    Award("found1000", "Тысяча находок", "A thousand finds", "Найти 1000 вещей", "Find 1000 things", count(1000) { p, _ -> p.found }),
    Award("three", "Отличник", "Top marks", "Получить три звезды за заказ", "Get three stars for an order", flag { p, _ -> p.stars.values.any { it >= 3 } }),
    Award("three10", "Доска почёта", "Honour board", "Три звезды в 10 разных местах", "Three stars in 10 different places", count(10) { p, _ -> p.stars.values.count { it >= 3 } }),
    Award("clean", "Ни одной ошибки", "Not a single slip", "Закрыть заказ без промахов", "Close an order without a miss", count(1) { p, _ -> p.clean }),
    Award("clean10", "Глаз-алмаз", "Eagle eye", "10 заказов без промахов", "10 orders without a miss", count(10) { p, _ -> p.clean }),
    Award("solo", "Сам с усами", "On my own", "Закрыть заказ без подсказок Барсука", "Close an order without Badger's help", count(1) { p, _ -> p.solo }),
    Award("solo25", "Барсук отдыхает", "Badger takes a nap", "25 заказов без подсказок", "25 orders without hints", count(25) { p, _ -> p.solo }),
    Award("friend", "Лучший друг Барсука", "Badger's best friend", "Попросить Барсука о помощи 30 раз", "Ask Badger for help 30 times", count(30) { p, _ -> p.hintsTotal }),
    Award("night", "Ночная смена", "Night shift", "Закрыть заказ с фонарём", "Close an order by lantern light", count(1) { p, _ -> p.nights }),
    Award("night10", "Сова", "Night owl", "10 заказов с фонарём", "10 orders by lantern light", count(10) { p, _ -> p.nights }),
    Award("combo5", "Пять подряд", "Five in a row", "Найти пять вещей подряд без пауз", "Find five things in a row without pausing", count(5) { p, _ -> p.bestCombo }),
    Award("combo8", "Как по нотам", "Like clockwork", "Серия из восьми находок", "A streak of eight finds", count(8) { p, _ -> p.bestCombo }),
    Award("fast", "Молния", "Lightning", "Закрыть заказ быстрее минуты", "Close an order in under a minute", flag { p, _ -> p.fastest in 1..59 }),
    Award("gold", "Первая редкость", "First rarity", "Отправить золотую вещь в кабинет", "Send a golden thing to the cabinet", count(1) { p, _ -> p.cabinet.size }),
    Award("gold10", "Коллекционер", "Collector", "10 редкостей в кабинете", "10 rarities in the cabinet", count(10) { p, _ -> p.cabinet.size }),
    Award("gold25", "Полные полки", "Full shelves", "25 редкостей в кабинете", "25 rarities in the cabinet", count(25) { p, _ -> p.cabinet.size }),
    Award("town", "Знаток города", "Knows the town", "Побывать во всех местах Города", "Visit every place in the town", flag { p, w -> w.all.filter { it.group == Group.TOWN }.all { it.id in p.stars } }),
    Award("travel5", "Путешественник", "Traveller", "Побывать в пяти мирах", "Visit five worlds", count(5) { p, w -> visitedUniverses(p, w) }),
    Award("world", "Весь свет", "The whole world", "Побывать во всех мирах", "Visit every world", { p, w -> visitedUniverses(p, w) to w.universes().size }),
    Award("complete5", "Ни одного висяка", "No cold cases", "Пройти все места в пяти мирах", "Clear every place in five worlds", count(5) { p, w -> doneUniverses(p, w) }),
    Award("week", "Без выходных", "No days off", "Закрывать заказы семь дней подряд", "Close orders seven days in a row", count(7) { p, _ -> streak(p.days) }),
)
