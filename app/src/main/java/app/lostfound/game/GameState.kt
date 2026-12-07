package app.lostfound.game

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.Paint
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import app.lostfound.data.Patch
import app.lostfound.data.World
import kotlin.math.roundToInt

const val SCENE_W = 1536
const val SCENE_H = 1024

/**
 * One order being played: the layout, what is found, the scene picture with the remaining painted-in layers,
 * and the clerk's tallies (misses, hints, combo) that make the stars.
 */
class GameState(val world: World, val layout: Layout, private val scene: Bitmap, val layers: List<Bitmap>) {
    val found = mutableStateListOf<Boolean>().apply { repeat(layout.placed.size) { add(false) } }
    val got = mutableStateListOf<Int>().apply { repeat(layout.targets.size) { add(0) } }
    var version by mutableIntStateOf(0)
        private set
    var picture: Bitmap = compose()
        private set

    var started = 0L
    var finishedAt by mutableStateOf(0L)
    var hints by mutableIntStateOf(2)
    var hintsUsed = 0
    var misses = 0
    var combo by mutableIntStateOf(0)
    var maxCombo = 0
    var lastFind = 0L
    var goldFound: String? = null

    val done get() = layout.targets.indices.all { got[it] >= layout.targets[it].need }

    fun targetDone(i: Int) = got[i] >= layout.targets[i].need

    private fun compose(): Bitmap {
        val out = scene.copy(Bitmap.Config.ARGB_8888, true)
        val c = Canvas(out)
        val plain = Paint(Paint.FILTER_BITMAP_FLAG)
        val gold = Paint(Paint.FILTER_BITMAP_FLAG).apply { colorFilter = ColorMatrixColorFilter(goldMatrix()) }
        layout.placed.forEachIndexed { i, p ->
            if (!found[i]) c.drawBitmap(layers[i], p.x.toFloat(), p.y.toFloat(), if (i == layout.gold) gold else plain)
        }
        return out
    }

    /** Which placed layer a tap at scene point (x, y) belongs to, forgiving by [tol] scene pixels; -1 for none. */
    fun hit(x: Float, y: Float, tol: Float): Int {
        val offsets = listOf(0f to 0f, tol to 0f, -tol to 0f, 0f to tol, 0f to -tol, .7f * tol to .7f * tol, -.7f * tol to -.7f * tol, .7f * tol to -.7f * tol, -.7f * tol to .7f * tol)
        for (i in layout.placed.indices.reversed()) {
            if (found[i]) continue
            val p = layout.placed[i]
            if (x < p.x - tol || y < p.y - tol || x > p.x + p.w + tol || y > p.y + p.h + tol) continue
            for ((ox, oy) in offsets) {
                val lx = (x + ox - p.x).roundToInt(); val ly = (y + oy - p.y).roundToInt()
                if (lx !in 0 until layers[i].width || ly !in 0 until layers[i].height) continue
                if ((layers[i].getPixel(lx, ly) ushr 24) > 110) return i
            }
        }
        return -1
    }

    /** The open tag a placed layer fills, or -1 if it is a decoy (or its tag is already full). */
    fun targetOf(i: Int): Int = layout.targets.indices.firstOrNull { layout.targets[it].item == layout.placed[i].item && !targetDone(it) } ?: -1

    /** Takes a found layer off the scene; returns the tag it filled (or -1) and updates the combo. */
    fun collect(i: Int, now: Long): Int {
        val t = targetOf(i)
        found[i] = true
        if (i == layout.gold) goldFound = "${world.id}:${layout.placed[i].item}"
        combo = if (lastFind > 0 && now - lastFind < 6000) combo + 1 else 1
        maxCombo = maxOf(maxCombo, combo)
        lastFind = now
        if (combo == 3) hints++
        if (t >= 0) got[t] = got[t] + 1
        picture = compose(); version++
        return t
    }

    fun miss() { misses++; combo = 0 }

    /** A layer to sniff out: one of an open tag's items still on the scene. */
    fun hintTarget(): Patch? {
        val open = layout.targets.indices.filter { !targetDone(it) }.map { layout.targets[it].item }.toSet()
        return layout.placed.indices.filter { !found[it] && layout.placed[it].item in open }.randomOrNull()?.let { layout.placed[it] }
    }

    companion object {
        fun goldMatrix() = ColorMatrix().apply {
            setSaturation(0f)
            postConcat(ColorMatrix(floatArrayOf(1.25f, 0f, 0f, 0f, 38f, 0f, 1.0f, 0f, 0f, 18f, 0f, 0f, .45f, 0f, -10f, 0f, 0f, 0f, 1f, 0f)))
        }
    }
}
