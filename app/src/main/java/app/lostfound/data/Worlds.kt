package app.lostfound.data

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import org.json.JSONArray
import org.json.JSONObject

/** The app's language: set once in MainActivity from the activity locale. */
object Lang {
    var ru = true
}

/** Picks the Russian or English text by the app language. */
fun L(ru: String, en: String) = if (Lang.ru) ru else en

enum class Group { TOWN, FILM, GAME }

/** A painted-in item: where its layer lies in the 1536×1024 scene and which file holds it. */
data class Patch(val item: String, val x: Int, val y: Int, val w: Int, val h: Int, val file: String)

data class Item(val id: String, val name: String, val riddle: String)

data class Client(val who: String, val letter: String)

/**
 * A scene of the game. Scenes of one universe (three each) share its name and its sixteen items;
 * each has its own place, clients and painted-in layers.
 */
data class World(
    val id: String,
    val universe: String,
    val group: Group,
    val name: String,
    val place: String,
    val clients: List<Client>,
    val items: Map<String, Item>,
    val patches: List<Patch>,
)

/**
 * Reads the assets made by tools/export_assets.py: index.json lists scenes in game order with their universe and group,
 * texts.json holds the words of every universe in both languages, scenes/<id>/ has scene.webp, patches.json and
 * patches/<file>, items/<universe>/<id>.webp are the item pictures for silhouettes, ui/ the screens' art.
 */
class Worlds(private val ctx: Context) {
    val all: List<World> by lazy { load() }

    fun byId(id: String) = all.firstOrNull { it.id == id } ?: all.first()
    fun universes(): List<List<World>> = all.groupBy { it.universe }.values.toList()

    fun scene(w: World): Bitmap = bitmap("scenes/${w.id}/scene.webp")
    fun thumb(w: World): Bitmap = bitmap("scenes/${w.id}/thumb.webp")
    fun patch(w: World, file: String): Bitmap = bitmap("scenes/${w.id}/patches/$file")
    fun itemPicture(w: World, item: String): Bitmap? = runCatching { bitmap("items/${w.universe}/$item.webp") }.getOrNull()
    fun ui(name: String): Bitmap = bitmap("ui/$name.webp")

    private fun bitmap(path: String): Bitmap = ctx.assets.open(path).use { BitmapFactory.decodeStream(it)!! }

    private fun load(): List<World> {
        val texts = JSONObject(read("texts.json"))
        val lang = if (Lang.ru) "ru" else "en"
        return JSONArray(read("index.json")).objects().map { o ->
            val id = o.getString("id")
            val u = o.getString("universe")
            val t = texts.getJSONObject(u).getJSONObject(lang)
            val itemsT = t.getJSONObject("items")
            val s = t.getJSONObject("scenes").getJSONObject(id)
            World(
                id = id, universe = u,
                group = Group.valueOf(o.getString("group").uppercase()),
                name = t.getString("name"),
                place = s.getString("place"),
                clients = s.getJSONArray("clients").let { a -> (0 until a.length()).map { a.getJSONArray(it) } }.map { Client(it.getString(0), it.getString(1)) },
                items = itemsT.keys().asSequence().associateWith { k -> itemsT.getJSONArray(k).let { Item(k, it.getString(0), it.getString(1)) } },
                patches = JSONArray(read("scenes/$id/patches.json")).objects()
                    .map { Patch(it.getString("id"), it.getInt("x"), it.getInt("y"), it.getInt("w"), it.getInt("h"), it.getString("file")) }
                    .filter { itemsT.has(it.item) },
            )
        }
    }

    private fun JSONArray.objects() = (0 until length()).map { getJSONObject(it) }
    private fun read(path: String) = ctx.assets.open(path).bufferedReader().use { it.readText() }
}
