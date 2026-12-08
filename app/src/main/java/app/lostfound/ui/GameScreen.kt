package app.lostfound.ui

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
import androidx.compose.foundation.gestures.calculateCentroid
import androidx.compose.foundation.gestures.calculatePan
import androidx.compose.foundation.gestures.calculateZoom
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.draw.scale
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ColorFilter
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.input.pointer.positionChanged
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.lostfound.data.L
import app.lostfound.data.Patch
import app.lostfound.data.World
import app.lostfound.data.Worlds
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.navigationBars
import app.lostfound.data.Award
import app.lostfound.data.OrderResult
import app.lostfound.game.FAST_SECONDS
import app.lostfound.game.GameState
import app.lostfound.game.Kind
import app.lostfound.game.Rounds
import app.lostfound.game.SCENE_H
import app.lostfound.game.SCENE_W
import app.lostfound.game.starsFor
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlin.math.hypot
import kotlin.math.max
import kotlin.math.min

/** A miss puff or a floating word at a screen point. */
private data class Puff(val at: Offset, val word: String?, val born: Long)

/** A found thing flying from the scene to its tag. */
private data class Fly(val bmp: ImageBitmap, val from: Offset, val size: Float, val to: Offset, val id: Long)

/** The sniffed-out area, in scene pixels. */
private data class Ring(val x: Float, val y: Float, val born: Long)

@Composable
fun GameScreen(
    world: World, worlds: Worlds, order: Int, skipIntro: Boolean,
    onClose: suspend (OrderResult) -> List<Award>,
    onLeave: () -> Unit,
) {
    var round by remember { mutableStateOf(0) }
    key(world.id, round) {
        val state = remember {
            val layout = Rounds.make(world.patches)
            GameState(world, layout, worlds.scene(world), layout.placed.map { worlds.patch(world, it.file) })
        }
        GameBoard(state, worlds, order, skipIntro && round == 0,
            onClose = onClose,
            onAgain = { round++ },
            onLeave = onLeave)
    }
}

@Composable
private fun GameBoard(state: GameState, worlds: Worlds, order: Int, skipIntro: Boolean, onClose: suspend (OrderResult) -> List<Award>, onAgain: () -> Unit, onLeave: () -> Unit) {
    val world = state.world
    val haptic = LocalHapticFeedback.current
    val scope = rememberCoroutineScope()
    val density = LocalDensity.current
    val tags = remember { (0..5).map { worlds.ui("tag_$it").asImageBitmap() }.shuffled() }
    val stampFrame = remember { worlds.ui("stamp_0").asImageBitmap() }
    val dogs = remember { (0..5).map { worlds.ui("dog_$it").asImageBitmap() } }
    val client = remember { world.clients.random() }
    val silhouettes = remember { state.layout.targets.associate { it.item to worlds.itemPicture(world, it.item)?.asImageBitmap() } }

    var intro by remember { mutableStateOf(!skipIntro) }
    var night by remember { mutableStateOf(false) }
    var fogUntil by remember { mutableLongStateOf(0L) }
    var now by remember { mutableLongStateOf(System.currentTimeMillis()) }
    var ring by remember { mutableStateOf<Ring?>(null) }
    var say by remember { mutableStateOf<String?>(null) }
    var note by remember { mutableStateOf<Int?>(null) }
    var comboShown by remember { mutableStateOf(0) }
    val puffs = remember { mutableStateListOf<Puff>() }
    val flies = remember { mutableStateListOf<Fly>() }
    val missTimes = remember { mutableStateListOf<Long>() }
    var result by remember { mutableStateOf<Triple<Int, Int, String?>?>(null) }
    var earned by remember { mutableStateOf<List<Award>>(emptyList()) }

    LaunchedEffect(Unit) { while (true) { now = System.currentTimeMillis(); delay(100) } }
    LaunchedEffect(say) { if (say != null) { delay(3000); say = null } }
    LaunchedEffect(note) { if (note != null) { delay(2800); note = null } }

    BoxWithConstraints(Modifier.fillMaxSize().background(C.dusk)) {
        val vw = constraints.maxWidth.toFloat()
        val vh = constraints.maxHeight.toFloat()
        // the receipt covers the top and the tags the bottom: the scene starts fitted between them and may slide that far,
        // so nothing stays hidden under them; pinching in goes up to 3.4x of a full-height scene
        val topPad = WindowInsets.statusBars.getTop(density) + with(density) { 92.dp.toPx() }
        // the phone's own buttons at the bottom (#2, #3): the tags and all above them stand over them, not under
        val navPx = WindowInsets.navigationBars.getBottom(density).toFloat()
        val nav = with(density) { navPx.toDp() }
        val botPad = with(density) { 200.dp.toPx() } + navPx
        val minScale = (vh - topPad - botPad) / SCENE_H
        val maxScale = vh / SCENE_H * 3.4f
        var s by remember { mutableStateOf(minScale) }
        var ox by remember { mutableStateOf(-(SCENE_W * minScale - vw) / 2) }
        var oy by remember { mutableStateOf(topPad) }
        var light by remember { mutableStateOf(Offset(vw / 2, vh / 2 - 60f)) }
        fun clamp() {
            ox = ox.coerceIn(min(0f, vw - SCENE_W * s), 0f)
            oy = oy.coerceIn(min(topPad, vh - botPad - SCENE_H * s), topPad)
        }
        fun zoomAt(c: Offset, ns0: Float) {
            val ns = ns0.coerceIn(minScale, maxScale)
            val wx = (c.x - ox) / s; val wy = (c.y - oy) / s
            s = ns; ox = c.x - wx * ns; oy = c.y - wy * ns; clamp()
        }
        // tag geometry, shared by the tag strip and the flying finds
        val stripH = with(density) { 210.dp.toPx() } + navPx
        val side = with(density) { 6.dp.toPx() }
        val tagW = (vw - side * 2 - with(density) { 12.dp.toPx() }) / 3
        val tagH = tagW * 282f / 300f
        val row2 = tagH * .655f
        fun tagCenter(i: Int): Offset {
            val col = i % 3; val row = i / 3
            return Offset(side + col * (tagW + with(density) { 6.dp.toPx() }) + tagW / 2, vh - stripH + with(density) { 4.dp.toPx() } + row * row2 + tagH * .68f)
        }

        fun tap(p: Offset) {
            if (intro || result != null || now < fogUntil) return
            if (state.started == 0L) state.started = now
            if (night && hypot(p.x - light.x, p.y - light.y) > with(density) { 100.dp.toPx() }) { puffs += Puff(p, L("темно…", "too dark…"), now); return }
            val wx = (p.x - ox) / s; val wy = (p.y - oy) / s
            val i = state.hit(wx, wy, 10f / s * 1.2f + 6f)
            val t = if (i >= 0) state.targetOf(i) else -1
            if (i >= 0 && (t >= 0 || i == state.layout.gold)) {
                val placed = state.layout.placed[i]
                val bmp = state.layers[i].asImageBitmap()
                val from = Offset(ox + (placed.x + placed.w / 2f) * s, oy + (placed.y + placed.h / 2f) * s)
                val tagIdx = state.collect(i, now)
                haptic.performHapticFeedback(HapticFeedbackType.LongPress)
                ring = null
                if (state.combo >= 2) comboShown = state.combo
                if (state.combo == 3) say = L("Три подряд! Нюх отдохнул: +1 подсказка.", "Three in a row! My nose is rested: +1 hint.")
                if (i == state.layout.gold) puffs += Puff(p, L("золотая вещь – в кабинет!", "a golden one! for the cabinet"), now)
                flies += Fly(bmp, from, max(placed.w, placed.h) * s, if (tagIdx >= 0) tagCenter(tagIdx) else Offset(vw / 2, with(density) { 70.dp.toPx() }), now)
                if (state.done) scope.launch {
                    delay(900)
                    val secs = ((System.currentTimeMillis() - state.started) / 1000).toInt()
                    state.finishedAt = System.currentTimeMillis()
                    val stars = starsFor(secs, state.hintsUsed)
                    result = Triple(stars, secs, state.goldFound)
                    // the order is filed the moment it closes, so leaving the slip any way keeps it
                    earned = onClose(OrderResult(world.id, stars, secs, state.goldFound, state.misses, state.hintsUsed, night, state.maxCombo, state.found.count { it }))
                }
            } else {
                if (i >= 0) puffs += Puff(p, L("не то", "not this"), now) else puffs += Puff(p, null, now)
                state.miss()
                missTimes.removeAll { now - it > 2500 }; missTimes += now
                if (missTimes.size >= 3) { missTimes.clear(); fogUntil = now + 2000 }
            }
        }

        // ---------- the scene ----------
        val shimmer = rememberInfiniteTransition(label = "shimmer")
        val phase by shimmer.animateFloat(0f, 1f, infiniteRepeatable(tween(3500, easing = LinearEasing)), label = "phase")
        val picture = remember(state.version) { state.picture.asImageBitmap() }
        Canvas(
            Modifier.fillMaxSize().pointerInput(night) {
                awaitEachGesture {
                    val down = awaitFirstDown(requireUnconsumed = false)
                    var moved = 0f; var multi = false
                    if (night) light = down.position
                    do {
                        val ev = awaitPointerEvent()
                        if (ev.changes.count { it.pressed } >= 2) multi = true
                        val pan = ev.calculatePan(); val zoom = ev.calculateZoom()
                        moved += pan.getDistance()
                        if (moved > viewConfiguration.touchSlop || multi) {
                            if (night && !multi) light = ev.changes.first().position
                            else { if (zoom != 1f) zoomAt(ev.calculateCentroid(), s * zoom); ox += pan.x; oy += pan.y; clamp() }
                            ev.changes.forEach { if (it.positionChanged()) it.consume() }
                        }
                    } while (ev.changes.any { it.pressed })
                    if (!multi && moved <= viewConfiguration.touchSlop) tap(down.position)
                }
            }
        ) {
            drawImage(picture, dstOffset = IntOffset(ox.toInt(), oy.toInt()), dstSize = IntSize((SCENE_W * s).toInt(), (SCENE_H * s).toInt()), filterQuality = FilterQuality.Medium)
            // a glint on a golden thing every few seconds
            if (state.layout.gold >= 0 && !state.found[state.layout.gold] && phase < .16f) {
                val g = state.layout.placed[state.layout.gold]
                val a = kotlin.math.sin(phase / .16f * Math.PI).toFloat()
                val c = Offset(ox + (g.x + g.w * .65f) * s, oy + (g.y + g.h * .3f) * s); val r = g.w * .3f * s
                drawLine(Color(0xFFFFF6D0).copy(alpha = a), c - Offset(r, 0f), c + Offset(r, 0f), 2.5f, StrokeCap.Round)
                drawLine(Color(0xFFFFF6D0).copy(alpha = a), c - Offset(0f, r), c + Offset(0f, r), 2.5f, StrokeCap.Round)
            }
            ring?.let { r ->
                val k = min((now - r.born) / 1400f, 1f)
                val rad = (190f + (120f - 190f) * (1 - (1 - k) * (1 - k) * (1 - k))) * s
                drawCircle(Color(0xFFFFECBE).copy(alpha = .55f + .4f * kotlin.math.sin(now / 180.0).toFloat()), rad, Offset(ox + r.x * s, oy + r.y * s),
                    style = Stroke(4.dp.toPx(), pathEffect = PathEffect.dashPathEffect(floatArrayOf(14.dp.toPx(), 10.dp.toPx()), -now / 30f)))
            }
            if (night) {
                drawRect(Brush.radialGradient(listOf(Color(0x000C1020), Color(0x8C0C1020), Color(0xF0080A16)), light, 125.dp.toPx()))
                drawCircle(Brush.radialGradient(listOf(Color(0x29FFC878), Color(0x00FFC878)), light, 95.dp.toPx()), 95.dp.toPx(), light)
            }
            for (p in puffs) {
                val k = (now - p.born) / 500f
                if (k <= 1f && p.word == null) drawCircle(Color.White.copy(alpha = 1 - k), 23.dp.toPx() * (.3f + k), p.at, style = Stroke(2.dp.toPx()))
            }
        }
        LaunchedEffect(Unit) { while (true) { delay(1000); puffs.removeAll { System.currentTimeMillis() - it.born > 1000 }; ring?.let { if (System.currentTimeMillis() - it.born > 9000) ring = null } } }

        // floating words
        for (p in puffs) if (p.word != null) {
            val k = ((now - p.born) / 900f).coerceIn(0f, 1f)
            Text(p.word, Modifier.offset { IntOffset(p.at.x.toInt() - 60, (p.at.y - 40 - 50 * k).toInt()) }.width(120.dp).graphicsLayer { alpha = 1 - k },
                fontFamily = Hand, fontSize = 24.sp, color = Color.White, textAlign = TextAlign.Center)
        }

        // ---------- receipt ----------
        PaperSlip(Modifier.statusBarsPadding().padding(horizontal = 10.dp).padding(top = 6.dp).fillMaxWidth()) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Label(L("Квитанция № ", "Receipt No. ") + (142 + order))
                val secs = if (state.started == 0L) 0 else (((if (state.finishedAt > 0) state.finishedAt else now) - state.started) / 1000).toInt()
                Label("%d:%02d".format(secs / 60, secs % 60))
            }
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Label(world.place, Modifier.weight(1f))
                Label(if (night) L("ночь", "night") else L("день", "day"))
            }
            HandText(client.who, 22)
        }

        // ---------- the dog and the lantern ----------
        Column(Modifier.align(Alignment.BottomEnd).padding(end = 10.dp, bottom = 222.dp + nav), verticalArrangement = Arrangement.spacedBy(12.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Box(Modifier.size(64.dp)
                .graphicsLayer { alpha = if (state.hints > 0) 1f else .55f }
                .tap {
                    if (intro || result != null) return@tap
                    if (state.hints <= 0) { say = L("Нюх кончился. Найди три вещи подряд, и я отдохну.", "My nose is tired. Find three in a row and I'll rest."); return@tap }
                    val p = state.hintTarget() ?: return@tap
                    state.hints--; state.hintsUsed++
                    val a = Math.random() * Math.PI * 2; val off = 30 + Math.random() * 50
                    ring = Ring((p.x + p.w / 2 + Math.cos(a) * off).toFloat(), (p.y + p.h / 2 + Math.sin(a) * off).toFloat(), now)
                    val item = world.items[p.item]
                    val kind = state.layout.targets.firstOrNull { it.item == p.item }?.kind
                    say = if (kind == Kind.RIDDLE || item == null) L("Чую… это где-то здесь.", "I smell it… somewhere here.") else L("Чую… ${item.name} где-то тут!", "I smell it… the ${item.name} is around here!")
                    // glide the camera there
                    scope.launch {
                        val r = ring ?: return@launch
                        val sx = ox; val sy = oy; val tx = vw / 2 - r.x * s; val ty = (vh - stripH) / 2 - r.y * s
                        val an = Animatable(0f); an.animateTo(1f, tween(500, easing = FastOutSlowInEasing)) { ox = sx + (tx - sx) * value; oy = sy + (ty - sy) * value; clamp() }
                    }
                }, contentAlignment = Alignment.Center) {
                // a round mat; Badger sits on it whole, his cap and tail free to stick out over the rim
                Box(Modifier.size(58.dp).shadow(4.dp, CircleShape).background(Brush.radialGradient(listOf(Color(0xFFF4EAD6), Color(0xFFD9C49C))), CircleShape))
                Image(dogs[0], L("Барсук, ищи!", "Badger, find it!"), Modifier.size(70.dp).offset(y = (-5).dp), contentScale = ContentScale.Fit)
                Box(Modifier.align(Alignment.BottomStart).offset((-4).dp, 2.dp).size(22.dp).shadow(2.dp, CircleShape).background(C.red, CircleShape), contentAlignment = Alignment.Center) {
                    Text("${state.hints}", fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 12.sp, color = Color.White)
                }
            }
            Box(Modifier.size(58.dp).shadow(4.dp, CircleShape).clip(CircleShape)
                .background(Brush.radialGradient(if (night) listOf(Color(0xFFFFE9A8), Color(0xFFE0B552)) else listOf(Color(0xFFF4EAD6), Color(0xFFD9C49C))))
                .tap { night = !night; light = Offset(vw / 2, vh / 2 - 60f); if (night) say = L("Ночная смена. Води пальцем – это фонарь. Сцену двигай двумя пальцами.", "Night shift. Move a finger, it's the lantern. Two fingers move the room.") },
                contentAlignment = Alignment.Center) { LanternGlyph() }
        }
        if (comboShown >= 2) key(state.lastFind) {
            val sc = remember { Animatable(2.2f) }
            LaunchedEffect(Unit) { sc.animateTo(1f, spring(.45f, 600f)) }
            Stamp(stampFrame, "×$comboShown", Modifier.align(Alignment.BottomEnd).padding(end = 80.dp, bottom = 300.dp + nav).size(86.dp, 42.dp).rotate(-12f).scale(sc.value), 22)
        }

        // ---------- Badger speaking ----------
        AnimatedVisibility(say != null, Modifier.align(Alignment.BottomStart).padding(bottom = 206.dp + nav), enter = slideInHorizontally { -it } + fadeIn(), exit = slideOutHorizontally { -it } + fadeOut()) {
            Row(verticalAlignment = Alignment.Bottom) {
                Image(dogs[if (ring != null) 2 else 3], null, Modifier.size(118.dp))
                Box(Modifier.padding(bottom = 70.dp).widthIn(max = 210.dp).shadow(3.dp, RoundedCornerShape(12.dp)).background(C.paper, RoundedCornerShape(12.dp)).padding(horizontal = 10.dp, vertical = 6.dp)) {
                    HandText(say ?: "", 18, ruled = false)
                }
            }
        }

        // ---------- tag strip ----------
        Box(Modifier.align(Alignment.BottomCenter).fillMaxWidth().height(210.dp + nav)
            .background(Brush.verticalGradient(listOf(Color(0x001E1812), Color(0x991E1812), Color(0xE01E1812))))) {
            Canvas(Modifier.fillMaxWidth().height(26.dp)) {
                val p = Path().apply { moveTo(-5f, 4.dp.toPx()); quadraticTo(size.width * .25f, 16.dp.toPx(), size.width / 2, 9.dp.toPx()); quadraticTo(size.width * .75f, 2.dp.toPx(), size.width + 5, 4.dp.toPx()) }
                drawPath(p, Color(0xFFA88A5C), style = Stroke(2.dp.toPx()))
            }
            state.layout.targets.forEachIndexed { i, t ->
                val col = i % 3; val row = i / 3
                TagView(
                    paper = tags[i], target = t, world = world, done = state.targetDone(i), got = state.got[i], stampFrame = stampFrame, silhouette = silhouettes[t.item],
                    modifier = Modifier.offset { IntOffset((side + col * (tagW + 6.dp.toPx())).toInt(), (4.dp.toPx() + row * row2).toInt()) }
                        .size(with(density) { tagW.toDp() }, with(density) { tagH.toDp() })
                        .graphicsLayer { rotationZ = listOf(-2.5f, 1.5f, -1f, 2.5f, -2f, 1f)[i]; transformOrigin = androidx.compose.ui.graphics.TransformOrigin(.5f, .04f) }
                        .tap { note = i },
                )
            }
        }

        // ---------- flying finds ----------
        for (f in flies) key(f.id) {
            val k = remember { Animatable(0f) }
            LaunchedEffect(Unit) { k.animateTo(1f, tween(700, easing = FastOutSlowInEasing)); flies.remove(f) }
            val v = k.value
            val lift = -kotlin.math.sin(v * Math.PI).toFloat() * 80f
            val pos = Offset(f.from.x + (f.to.x - f.from.x) * v, f.from.y + (f.to.y - f.from.y) * v + lift)
            val sz = f.size * (1f + .25f * kotlin.math.sin(v * Math.PI).toFloat()) * (1 - .6f * v)
            Image(f.bmp, null, Modifier.offset { IntOffset((pos.x - sz / 2).toInt(), (pos.y - sz / 2).toInt()) }.size(with(density) { sz.toDp() })
                .graphicsLayer { alpha = 1 - v * .7f; rotationZ = v * 20f }, contentScale = ContentScale.Fit)
        }

        // ---------- the note of a tag ----------
        AnimatedVisibility(note != null, Modifier.align(Alignment.BottomCenter).padding(bottom = 218.dp, start = 24.dp, end = 24.dp), enter = fadeIn(), exit = fadeOut()) {
            val t = note?.let { state.layout.targets[it] }
            if (t != null) {
                val item = world.items[t.item]
                Column(Modifier.fillMaxWidth().shadow(8.dp, RoundedCornerShape(3.dp)).background(C.paper, RoundedCornerShape(3.dp)).padding(14.dp)) {
                    Label(when (t.kind) { Kind.NAME -> L("Ищем вещь", "Looking for"); Kind.SIL -> L("Ищем по силуэту", "By its outline"); Kind.RIDDLE -> L("Со слов владельца", "In the owner's words"); Kind.PAIR -> L("Нужна пара", "A pair") })
                    HandText(when {
                        note?.let { state.targetDone(it) } == true -> L("Уже найдено ✓", "Found already ✓")
                        t.kind == Kind.RIDDLE -> "«${item?.riddle}»"
                        t.kind == Kind.SIL -> L("Узнаешь по очертаниям: тёмный контур на бирке.", "Know it by the dark outline on the tag.")
                        t.kind == Kind.PAIR -> L("Ищем две одинаковые вещи: ${item?.name}.", "Two of the same: ${item?.name}. Find both.")
                        else -> L("Это ${item?.name}.", "It's the ${item?.name}.")
                    }, 22)
                }
            }
        }

        // ---------- fogged lens ----------
        if (now < fogUntil) Box(Modifier.fillMaxSize().background(Color(0x66E6EBF0)), contentAlignment = Alignment.Center) {
            HandText(L("запотело…", "fogged up…"), 32, Color.White, ruled = false)
        }

        // ---------- the order letter ----------
        if (intro) Overlay {
            PaperSlip(Modifier.width(320.dp), tilt = -1.2f) {
                Label(L("Бюро находок", "Lost & Found"), Modifier.fillMaxWidth())
                Spacer(Modifier.height(6.dp))
                Heading(L("Новый заказ", "New order"), 26)
                Spacer(Modifier.height(4.dp))
                Label(world.name + " · " + world.place)
                HandText("«${client.letter}»", 21, modifier = Modifier.padding(vertical = 10.dp))
                HandText("– ${client.who}", 20, modifier = Modifier.fillMaxWidth(), align = TextAlign.End)
                Spacer(Modifier.height(12.dp))
                SlipButton(L("Принять заказ", "Take the order")) { intro = false; state.started = System.currentTimeMillis() }
                Spacer(Modifier.height(8.dp))
                SlipButton(L("В бюро", "Back to the bureau"), color = Color(0xFF6B5A48)) { onLeave() }
            }
        }

        // ---------- the closed order ----------
        result?.let { (stars, secs, gold) ->
            Overlay {
                PaperSlip(Modifier.width(320.dp), tilt = -1.2f) {
                    Box(Modifier.fillMaxWidth()) {
                        Column(Modifier.fillMaxWidth()) {
                            Label(L("Бюро находок", "Lost & Found"), Modifier.fillMaxWidth())
                            Spacer(Modifier.height(6.dp))
                            Heading(L("Заказ закрыт", "Order closed"), 26)
                        }
                        Stamp(stampFrame, L("ВЫДАНО", "RETURNED"), Modifier.align(Alignment.TopEnd).offset(10.dp, 34.dp).size(120.dp, 42.dp).rotate(12f), 15)
                    }
                    Box(Modifier.fillMaxWidth().padding(top = 26.dp), contentAlignment = Alignment.Center) { StarsRow(stars, 40.dp) }
                    Text(L("всё найдено · без подсказок · быстрее %d:%02d", "all found · no hints · under %d:%02d").format(FAST_SECONDS / 60, FAST_SECONDS % 60),
                        Modifier.fillMaxWidth().padding(vertical = 6.dp), fontFamily = Serif, fontSize = 12.sp, color = C.ink2, textAlign = TextAlign.Center)
                    listOf(L("Время", "Time") to "%d:%02d".format(secs / 60, secs % 60), L("Лучшая серия", "Best streak") to "×${state.maxCombo}",
                        L("Промахи", "Misses") to "${state.misses}", L("Нюх Барсука", "Badger's nose") to "${state.hintsUsed}").forEach { (a, b) ->
                        Row(Modifier.fillMaxWidth().padding(vertical = 4.dp), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text(a, fontFamily = Serif, fontSize = 15.sp, color = C.ink); Text(b, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = C.ink)
                        }
                    }
                    if (gold != null) {
                        val item = world.items[gold.substringAfter(':')]
                        Box(Modifier.fillMaxWidth().padding(top = 8.dp).background(Color(0x2EC8A03C)).border(0.dp, Color.Transparent).padding(10.dp)) {
                            Text(L("В кабинет редкостей: ", "To the cabinet: ") + L("золотой предмет – ", "golden ") + (item?.name ?: ""), fontFamily = Serif, fontSize = 14.sp, color = C.ink)
                        }
                    } else if (state.layout.gold >= 0) {
                        Text(L("Где-то блеснула золотая вещь… но так и осталась на месте.", "Something golden glinted somewhere… It is still there."),
                            Modifier.padding(top = 8.dp), fontFamily = Serif, fontStyle = androidx.compose.ui.text.font.FontStyle.Italic, fontSize = 13.sp, color = C.ink2)
                    }
                    earned.forEach { a ->
                        Row(Modifier.fillMaxWidth().padding(top = 8.dp).background(Color(0x2E8C2A1E)).padding(horizontal = 10.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                            Seal(26.dp)
                            Spacer(Modifier.width(10.dp))
                            Column {
                                Text(L("Новая грамота", "New certificate"), fontFamily = Serif, fontStyle = androidx.compose.ui.text.font.FontStyle.Italic, fontSize = 12.sp, color = C.ink2)
                                Text(a.title, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = C.ink)
                            }
                        }
                    }
                    Spacer(Modifier.height(12.dp))
                    SlipButton(L("Ещё один заказ здесь", "Another order here")) { onAgain() }
                    Spacer(Modifier.height(8.dp))
                    SlipButton(L("В бюро", "Back to the bureau"), color = Color(0xFF4B3F58)) { onLeave() }
                }
            }
        }
    }
}

@Composable
private fun TagView(paper: ImageBitmap, target: app.lostfound.game.Target, world: World, done: Boolean, got: Int, stampFrame: ImageBitmap, silhouette: ImageBitmap?, modifier: Modifier) {
    val item = world.items[target.item]
    Box(modifier) {
        Image(paper, null, Modifier.fillMaxSize(), contentScale = ContentScale.FillBounds)
        Box(Modifier.fillMaxSize().padding(horizontal = 10.dp).graphicsLayer { alpha = if (done) .3f else 1f }) {
            BoxWithConstraints(Modifier.fillMaxSize()) {
                val h = maxHeight
                Box(Modifier.fillMaxWidth().height(h * .44f).offset(y = h * .47f), contentAlignment = Alignment.Center) {
                    when (target.kind) {
                        Kind.SIL -> if (silhouette != null) Image(silhouette, null, Modifier.fillMaxSize(.96f), colorFilter = ColorFilter.tint(Color(0xB8000000)))
                        Kind.RIDDLE -> Text("«${item?.riddle}»", fontFamily = Hand, fontSize = 17.sp, lineHeight = 16.sp, color = C.handInk, maxLines = 2, overflow = TextOverflow.Ellipsis, textAlign = TextAlign.Center)
                        else -> Text(item?.name ?: target.item, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 14.sp, lineHeight = 15.sp, color = C.ink, textAlign = TextAlign.Center, maxLines = 2)
                    }
                }
                Text(when (target.kind) { Kind.NAME -> L("вещь", "item"); Kind.SIL -> L("силуэт", "outline"); Kind.RIDDLE -> L("со слов", "in words"); Kind.PAIR -> L("пара", "pair") },
                    Modifier.align(Alignment.BottomStart).padding(bottom = 5.dp), fontFamily = Serif, fontStyle = androidx.compose.ui.text.font.FontStyle.Italic, fontSize = 10.sp, color = C.ink2)
                if (target.kind == Kind.PAIR) Text("$got/2", Modifier.align(Alignment.BottomEnd).padding(bottom = 5.dp), fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 11.sp, color = C.ink2)
            }
        }
        if (done) key("stamp") {
            val sc = remember { Animatable(2f) }
            LaunchedEffect(Unit) { sc.animateTo(1f, spring(.5f, 700f)) }
            BoxWithConstraints(Modifier.fillMaxSize()) {
                Stamp(stampFrame, L("НАЙДЕНО", "FOUND"), Modifier.offset(x = maxWidth * .06f, y = maxHeight * .5f).size(maxWidth * .88f, maxHeight * .34f).rotate(-12f).scale(sc.value))
            }
        }
    }
}

@Composable
private fun Overlay(content: @Composable () -> Unit) {
    Box(Modifier.fillMaxSize().background(Color(0x99140F0C)).tap { }, contentAlignment = Alignment.Center) { content() }
}

@Composable
private fun LanternGlyph() {
    Canvas(Modifier.size(26.dp)) {
        val w = size.width; val st = Stroke(1.7.dp.toPx(), cap = StrokeCap.Round)
        val c = Color(0xFF3A2F24)
        val body = Path().apply {
            moveTo(w * .33f, w * .22f); lineTo(w * .67f, w * .22f); lineTo(w * .72f, w * .35f); lineTo(w * .72f, w * .72f)
            quadraticTo(w * .72f, w * .84f, w * .6f, w * .84f); lineTo(w * .4f, w * .84f); quadraticTo(w * .28f, w * .84f, w * .28f, w * .72f); lineTo(w * .28f, w * .35f); close()
        }
        drawPath(body, c, style = st)
        drawLine(c, Offset(w * .38f, w * .12f), Offset(w * .62f, w * .12f), st.width, StrokeCap.Round)
        drawLine(c, Offset(w * .42f, w * .12f), Offset(w * .42f, w * .22f), st.width); drawLine(c, Offset(w * .58f, w * .12f), Offset(w * .58f, w * .22f), st.width)
        val flame = Path().apply { moveTo(w * .5f, w * .44f); quadraticTo(w * .62f, w * .58f, w * .5f, w * .68f); quadraticTo(w * .38f, w * .58f, w * .5f, w * .44f) }
        drawPath(flame, Color(0xFFC8962E))
    }
}

