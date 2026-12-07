package app.lostfound.data

import android.content.Context
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import org.json.JSONArray
import org.json.JSONObject

private val Context.store by preferencesDataStore("lostfound")

data class Settings(val haptics: Boolean = true)

/**
 * The clerk's record: best stars and time per scene, orders closed, and the golden things kept in the cabinet
 * ("scene:item").
 */
data class Profile(
    val stars: Map<String, Int> = emptyMap(),
    val best: Map<String, Int> = emptyMap(),
    val orders: Int = 0,
    val cabinet: List<String> = emptyList(),
    val greeted: Boolean = false,
    // the clerk's record, for the certificates
    val found: Int = 0,
    val clean: Int = 0,
    val solo: Int = 0,
    val hintsTotal: Int = 0,
    val nights: Int = 0,
    val bestCombo: Int = 0,
    val fastest: Int = 0,
    val days: List<Long> = emptyList(),
    val awards: List<String> = emptyList(),
) {
    val totalStars get() = stars.values.sum()
}

class Store(private val ctx: Context) {
    private val PROFILE = stringPreferencesKey("profile")
    private val SETTINGS = stringPreferencesKey("settings")

    val profile: Flow<Profile> = ctx.store.data.map { p -> p[PROFILE]?.let(::profileOf) ?: Profile() }
    val settings: Flow<Settings> = ctx.store.data.map { p -> p[SETTINGS]?.let { Settings(JSONObject(it).optBoolean("haptics", true)) } ?: Settings() }

    suspend fun setProfile(f: (Profile) -> Profile) { ctx.store.edit { it[PROFILE] = json(f(it[PROFILE]?.let(::profileOf) ?: Profile())) } }
    suspend fun setSettings(f: (Settings) -> Settings) {
        ctx.store.edit { val s = f(it[SETTINGS]?.let { j -> Settings(JSONObject(j).optBoolean("haptics", true)) } ?: Settings()); it[SETTINGS] = JSONObject().put("haptics", s.haptics).toString() }
    }

    /**
     * Records a closed order: keeps the best stars and time, a golden find if there was one, and the clerk's tallies;
     * returns the certificates this order earned.
     */
    suspend fun closeOrder(r: OrderResult, worlds: Worlds): List<Award> {
        var fresh = emptyList<Award>()
        setProfile { p0 ->
            val today = java.time.LocalDate.now().toEpochDay()
            val p = p0.copy(
                stars = p0.stars + (r.scene to maxOf(r.stars, p0.stars[r.scene] ?: 0)),
                best = p0.best + (r.scene to minOf(r.seconds, p0.best[r.scene] ?: Int.MAX_VALUE)),
                orders = p0.orders + 1,
                cabinet = if (r.gold != null && r.gold !in p0.cabinet) p0.cabinet + r.gold else p0.cabinet,
                found = p0.found + r.found,
                clean = p0.clean + if (r.misses == 0) 1 else 0,
                solo = p0.solo + if (r.hints == 0) 1 else 0,
                hintsTotal = p0.hintsTotal + r.hints,
                nights = p0.nights + if (r.night) 1 else 0,
                bestCombo = maxOf(p0.bestCombo, r.combo),
                fastest = if (p0.fastest == 0) r.seconds else minOf(p0.fastest, r.seconds),
                days = (p0.days + today).distinct().sorted().takeLast(60),
            )
            fresh = AWARDS.filter { it.id !in p.awards && it.earned(p, worlds) }
            p.copy(awards = p.awards + fresh.map { it.id })
        }
        return fresh
    }

    private fun profileOf(s: String) = JSONObject(s).run {
        fun ints(k: String) = optJSONObject(k)?.let { o -> o.keys().asSequence().associateWith { o.getInt(it) } } ?: emptyMap()
        Profile(
            stars = ints("stars"), best = ints("best"), orders = optInt("orders"),
            cabinet = optJSONArray("cabinet")?.let { a -> (0 until a.length()).map { a.getString(it) } } ?: emptyList(),
            greeted = optBoolean("greeted"),
            found = optInt("found"), clean = optInt("clean"), solo = optInt("solo"), hintsTotal = optInt("hintsTotal"),
            nights = optInt("nights"), bestCombo = optInt("bestCombo"), fastest = optInt("fastest"),
            days = optJSONArray("days")?.let { a -> (0 until a.length()).map { a.getLong(it) } } ?: emptyList(),
            awards = optJSONArray("awards")?.let { a -> (0 until a.length()).map { a.getString(it) } } ?: emptyList(),
        )
    }

    private fun json(p: Profile) = JSONObject().put("stars", JSONObject(p.stars)).put("best", JSONObject(p.best)).put("orders", p.orders)
        .put("cabinet", JSONArray(p.cabinet)).put("greeted", p.greeted)
        .put("found", p.found).put("clean", p.clean).put("solo", p.solo).put("hintsTotal", p.hintsTotal).put("nights", p.nights)
        .put("bestCombo", p.bestCombo).put("fastest", p.fastest).put("days", JSONArray(p.days)).put("awards", JSONArray(p.awards)).toString()
}

/** Ranks of a bureau clerk by stars earned. */
fun rankOf(stars: Int): Pair<String, Int?> {
    val ranks = listOf(0 to L("Стажёр", "Trainee"), 12 to L("Приёмщик", "Receiving clerk"), 40 to L("Смотритель", "Keeper"),
        90 to L("Старший смотритель", "Senior keeper"), 150 to L("Хранитель бюро", "Master of the bureau"))
    val i = ranks.indexOfLast { stars >= it.first }
    return ranks[i].second to ranks.getOrNull(i + 1)?.first
}
