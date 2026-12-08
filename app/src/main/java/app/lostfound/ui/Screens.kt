package app.lostfound.ui

import android.content.Intent
import android.net.Uri
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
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
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ColorFilter
import androidx.compose.ui.graphics.ColorMatrix
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import app.lostfound.BuildConfig
import app.lostfound.data.Group
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.layout.PaddingValues
import app.lostfound.data.AWARDS
import app.lostfound.data.L
import app.lostfound.data.Lang
import app.lostfound.data.Profile
import app.lostfound.data.Store
import app.lostfound.data.World
import app.lostfound.data.Worlds
import app.lostfound.data.rankOf
import app.lostfound.game.GameState
import app.lostfound.setLanguage

/** A full-screen Codex background cropped to the screen height, so its fractions of height stay put. */
@Composable
private fun Backdrop(worlds: Worlds, name: String) {
    val bmp = remember(name) { worlds.ui(name).asImageBitmap() }
    Image(bmp, null, Modifier.fillMaxSize(), contentScale = ContentScale.Crop)
}

@Composable
private fun Bubble(text: String, modifier: Modifier = Modifier) {
    Box(modifier.widthIn(max = 230.dp).shadow(4.dp, RoundedCornerShape(12.dp)).background(C.paper, RoundedCornerShape(12.dp)).padding(horizontal = 12.dp, vertical = 8.dp)) {
        HandText(text, 19, ruled = false)
    }
}

@Composable
private fun BackChip(onBack: () -> Unit, modifier: Modifier = Modifier) = BellButton(modifier, 50.dp, onBack)

// ───────────────────────────── the bureau ─────────────────────────────

@Composable
fun HomeScreen(worlds: Worlds, profile: Profile, onToday: () -> Unit, onBoard: () -> Unit, onCabinet: () -> Unit, onAwards: () -> Unit, onAbout: () -> Unit, onGreeted: () -> Unit) {
    val dog = remember { worlds.ui("dog_1").asImageBitmap() }
    val today = remember(profile.stars) { todaysScene(worlds, profile) }
    val (rank, next) = rankOf(profile.totalStars)
    BoxWithConstraints(Modifier.fillMaxSize().background(C.dusk)) {
        val h = maxHeight
        Backdrop(worlds, "ui_bureau")
        // the clerk's card, pinned high on the wall
        PaperSlip(Modifier.statusBarsPadding().padding(start = 14.dp, end = 14.dp, top = 8.dp).fillMaxWidth(), tilt = -.6f) {
            Label(L("Городское бюро находок", "City lost & found bureau"))
            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text(rank, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 24.sp, color = C.ink)
                    Text(if (next != null) L("до следующего звания: ★ ${next - profile.totalStars}", "next rank in ★ ${next - profile.totalStars}") else L("выше званий нет", "the highest rank"),
                        fontFamily = Serif, fontStyle = FontStyle.Italic, fontSize = 13.sp, color = C.ink2)
                }
                Column(horizontalAlignment = Alignment.End) {
                    Row(verticalAlignment = Alignment.CenterVertically) { Star(true, 20.dp); Text(" ${profile.totalStars}", fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 20.sp, color = C.ink) }
                    Text(L("заказов: ${profile.orders}", "orders: ${profile.orders}"), fontFamily = Serif, fontSize = 13.sp, color = C.ink2)
                }
            }
        }
        // today's letter on the counter, Badger beside it
        Box(Modifier.fillMaxWidth().offset(y = h * .634f - 150.dp).height(170.dp)) {
            Image(dog, null, Modifier.align(Alignment.BottomEnd).padding(end = 10.dp).size(150.dp).offset(y = 16.dp))
            PaperSlip(Modifier.align(Alignment.BottomStart).padding(start = 16.dp).width(220.dp).tap(onToday), tilt = -3f) {
                Label(L("Заказ дня", "Today's order"))
                Text(today.place, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = if (today.place.length > 18) 14.sp else 16.sp, lineHeight = 17.sp, color = C.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
                HandText(today.clients.first().who, 18)
            }
        }
        if (!profile.greeted) Bubble(L("Гав! Я Барсук. Люди теряют вещи, мы находим. Письмо на стойке – наш первый заказ.",
            "Woof! I'm Badger. People lose things, we find them. The letter on the counter is our first order."),
            Modifier.align(Alignment.TopEnd).padding(end = 18.dp).offset(y = h * .634f - 250.dp).tap(onGreeted))
        // the drawer fronts below the counter
        Column(Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(horizontal = 28.dp, vertical = 20.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            PlateButton(L("Взять заказ дня", "Take today's order"), height = 62.dp, onClick = onToday)
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                DrawerButton(L("Доска заказов", "Order board"), Modifier.weight(1f), onClick = onBoard)
                DrawerButton(L("Кабинет редкостей", "Cabinet of rarities"), Modifier.weight(1f), dark = true,
                    badge = if (profile.cabinet.isNotEmpty()) "${profile.cabinet.size}" else null, onClick = onCabinet)
            }
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                TicketButton(L("Грамоты · ${profile.awards.size}", "Certificates · ${profile.awards.size}"), Modifier.weight(1f), height = 42.dp, onClick = onAwards)
                TicketButton(L("О бюро", "About"), Modifier.weight(1f), height = 42.dp, onClick = onAbout)
            }
        }
    }
}

// ───────────────────────────── the order board ─────────────────────────────

@Composable
fun BoardScreen(worlds: Worlds, profile: Profile, onPlay: (String) -> Unit, onBack: () -> Unit, startGroup: Group = Group.TOWN) {
    var group by remember { mutableStateOf(startGroup) }
    var picked by remember { mutableStateOf<List<World>?>(null) }
    val universes = remember { worlds.universes() }
    Box(Modifier.fillMaxSize().background(C.dusk)) {
        Backdrop(worlds, "ui_board")
        Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().padding(horizontal = 22.dp, vertical = 14.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                BackChip(onBack)
                Spacer(Modifier.width(10.dp))
                PlateButton(L("Доска заказов", "Order board"), Modifier.weight(1f), height = 50.dp) { }
            }
            Spacer(Modifier.height(12.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                listOf(Group.TOWN to L("Город", "Town"), Group.FILM to L("Кино", "Films"), Group.GAME to L("Игры", "Games")).forEach { (g, name) ->
                    val on = g == group
                    FolderTab(name, on, Modifier.weight(1f)) { group = g }
                }
            }
            Spacer(Modifier.height(14.dp))
            val list = universes.withIndex().filter { it.value.first().group == group }
            // a shelf with one universe (the town) pins its scenes one by one instead of a lone postcard
            val single = list.singleOrNull()
            val cards: List<IndexedValue<List<World>>> = single?.let { s -> s.value.map { IndexedValue(s.index, listOf(it)) } } ?: list
            val cols = 2
            Column(Modifier.fillMaxWidth().weight(1f), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                val rows = cards.chunked(cols)
                val rowCount = maxOf(rows.size, 3)
                rows.forEach { row ->
                    Row(Modifier.fillMaxWidth().weight(1f), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        row.forEachIndexed { k, (ui, scenes) ->
                            if (single != null) {
                                val w = scenes.first()
                                Postcard(worlds, scenes, profile, ui, tilt = listOf(-2f, 1.5f, 1f, -1.2f)[(rows.indexOf(row) * 2 + k) % 4], modifier = Modifier.weight(1f).fillMaxHeight(),
                                    title = w.place, open = isOpen(w, worlds, profile)) { onPlay(w.id) }
                            } else Postcard(worlds, scenes, profile, ui, tilt = listOf(-2f, 1.5f, 1f, -1.2f)[(ui + k) % 4], modifier = Modifier.weight(1f).fillMaxHeight()) { picked = scenes }
                        }
                        repeat(cols - row.size) { Spacer(Modifier.weight(1f)) }
                    }
                }
                repeat(rowCount - rows.size) { Spacer(Modifier.weight(1f)) }
            }
        }
        picked?.let { scenes ->
            Box(Modifier.fillMaxSize().background(Color(0x99140F0C)).tap { picked = null }, contentAlignment = Alignment.Center) {
                PaperSlip(Modifier.width(330.dp).tap { }, tilt = -1f) {
                    Heading(scenes.first().name, 22)
                    Spacer(Modifier.height(8.dp))
                    scenes.forEach { w ->
                        val open = isOpen(w, worlds, profile)
                        val thumb = remember(w.id) { worlds.thumb(w).asImageBitmap() }
                        Row(Modifier.fillMaxWidth().padding(vertical = 6.dp).alpha(if (open) 1f else .55f).tap { if (open) onPlay(w.id) }, verticalAlignment = Alignment.CenterVertically) {
                            Image(thumb, null, Modifier.width(96.dp).aspectRatio(1.5f).border(3.dp, Color.White), contentScale = ContentScale.Crop)
                            Spacer(Modifier.width(10.dp))
                            Column(Modifier.weight(1f)) {
                                Text(w.place, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = C.ink, maxLines = 2)
                                if (open) {
                                    StarsRow(profile.stars[w.id] ?: 0, 16.dp)
                                    profile.best[w.id]?.let { Text(L("лучшее: ", "best: ") + "%d:%02d".format(it / 60, it % 60), fontFamily = Serif, fontSize = 12.sp, color = C.ink2) }
                                } else Text(L("откроется после предыдущего заказа", "opens after the one before"), fontFamily = Serif, fontStyle = FontStyle.Italic, fontSize = 12.sp, color = C.ink2)
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun Postcard(worlds: Worlds, scenes: List<World>, profile: Profile, universeIndex: Int, tilt: Float, modifier: Modifier,
                     title: String = scenes.first().name, open: Boolean? = null, onClick: () -> Unit) {
    val need = unlockStars(universeIndex)
    val starLock = !(app.lostfound.BuildConfig.OPEN_ALL || profile.totalStars >= need)
    val open = open ?: !starLock
    val thumb = remember(scenes.first().id) { worlds.thumb(scenes.first()).asImageBitmap() }
    val got = scenes.sumOf { profile.stars[it.id] ?: 0 }
    Box(modifier.rotate(tilt).tap { if (open) onClick() }) {
        Column(Modifier.fillMaxSize().shadow(5.dp).background(Color(0xFFF7F0E0)).padding(5.dp)) {
            Box(Modifier.fillMaxWidth().weight(1f)) {
                Image(thumb, null, Modifier.fillMaxSize(), contentScale = ContentScale.Crop,
                    colorFilter = if (open) null else ColorFilter.colorMatrix(ColorMatrix().apply { setToSaturation(0f) }))
                if (!open) Box(Modifier.fillMaxSize().background(Color(0x66201810)), contentAlignment = Alignment.Center) {
                    Row(Modifier.background(C.paper, RoundedCornerShape(3.dp)).padding(horizontal = 8.dp, vertical = 3.dp), verticalAlignment = Alignment.CenterVertically) {
                        if (starLock) { Star(true, 14.dp); Text(" $need", fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = C.ink) }
                        else Text(L("после предыдущего", "after the one before"), fontFamily = Serif, fontStyle = FontStyle.Italic, fontSize = 12.sp, color = C.ink)
                    }
                }
            }
            Row(Modifier.fillMaxWidth().padding(top = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                Text(title, Modifier.weight(1f), fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 13.sp, lineHeight = 15.sp, color = C.ink, maxLines = 2, overflow = TextOverflow.Ellipsis)
                Text("$got/${scenes.size * 3}", fontFamily = Serif, fontSize = 12.sp, color = C.ink2)
            }
        }
        // the pin
        Canvas(Modifier.align(Alignment.TopCenter).offset(y = (-6).dp).size(14.dp)) {
            drawCircle(Color(0x55000000), size.minDimension / 2, center + Offset(2f, 3f))
            drawCircle(listOf(C.red, Color(0xFF3F6E6A), Color(0xFFB08A2E))[universeIndex % 3], size.minDimension / 2)
            drawCircle(Color(0x66FFFFFF), size.minDimension / 6, center - Offset(size.minDimension / 6, size.minDimension / 6))
        }
    }
}

// ───────────────────────────── the certificates ─────────────────────────────

@Composable
fun AwardsScreen(worlds: Worlds, profile: Profile, onBack: () -> Unit) {
    val got = profile.awards.toSet()
    Box(Modifier.fillMaxSize().background(C.dusk)) {
        Backdrop(worlds, "ui_board")
        Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().padding(horizontal = 18.dp, vertical = 14.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                BackChip(onBack)
                Spacer(Modifier.width(10.dp))
                PlateButton(L("Грамоты · ${got.size} из ${AWARDS.size}", "Certificates · ${got.size} of ${AWARDS.size}"), Modifier.weight(1f), height = 50.dp) { }
            }
            Spacer(Modifier.height(14.dp))
            // earned ones first, in the order they were given; then the blank ones
            val order = AWARDS.sortedBy { a -> profile.awards.indexOf(a.id).let { if (it < 0) 1000 + AWARDS.indexOf(a) else it } }
            LazyVerticalGrid(GridCells.Fixed(2), Modifier.fillMaxWidth().weight(1f), horizontalArrangement = Arrangement.spacedBy(12.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp), contentPadding = PaddingValues(bottom = 12.dp)) {
                items(order.size) { i ->
                    val a = order[i]
                    val on = a.id in got
                    val (have, need) = a.progress(profile, worlds)
                    Certificate(a.title, a.why, on, if (!on && need > 1) "$have / $need" else null, tilt = listOf(-1.4f, 1f, .6f, -.8f)[i % 4])
                }
            }
        }
    }
}

/** One certificate pinned to the board: cream paper with a double rule, a title, what it was for, and a wax seal. */
@Composable
private fun Certificate(title: String, why: String, on: Boolean, progress: String?, tilt: Float) {
    Box(Modifier.fillMaxWidth().aspectRatio(1.12f).rotate(tilt).shadow(if (on) 5.dp else 1.dp).background(if (on) Color(0xFFF7F0E0) else Color(0xCCE9E0CC)).padding(6.dp)) {
        Box(Modifier.fillMaxSize().border(1.5.dp, if (on) Color(0xFFB08A2E) else Color(0xFFBFB29A)).padding(3.dp).border(.8.dp, if (on) Color(0xFFB08A2E) else Color(0xFFBFB29A)))
        Column(Modifier.fillMaxSize().padding(start = 10.dp, end = 10.dp, top = 10.dp, bottom = 36.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text(L("ГРАМОТА", "CERTIFICATE"), fontFamily = Serif, fontSize = 10.sp, letterSpacing = 2.sp, color = if (on) C.ink2 else C.ink2.copy(alpha = .6f))
            Spacer(Modifier.height(6.dp))
            Text(title, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp, lineHeight = 17.sp, color = if (on) C.ink else C.ink.copy(alpha = .45f),
                textAlign = TextAlign.Center, maxLines = 2)
            Spacer(Modifier.height(4.dp))
            Text(why, fontFamily = Serif, fontStyle = FontStyle.Italic, fontSize = 12.sp, lineHeight = 14.sp, color = if (on) C.ink2 else C.ink2.copy(alpha = .6f),
                textAlign = TextAlign.Center, maxLines = 3)
        }
        // the seal sits low in the corner, the progress of a blank one beside it
        Row(Modifier.align(Alignment.BottomEnd).padding(end = 8.dp, bottom = 6.dp), verticalAlignment = Alignment.CenterVertically) {
            if (progress != null) Text(progress + "  ", fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 12.sp, color = C.ink2.copy(alpha = .7f))
            Seal(if (on) 34.dp else 28.dp, on)
        }
    }
}

// ───────────────────────────── the cabinet of rarities ─────────────────────────────

private val SHELVES = listOf(.234f, .378f, .52f, .665f, .807f)
private const val PER_SHELF = 5

@Composable
fun CabinetScreen(worlds: Worlds, profile: Profile, onBack: () -> Unit) {
    val gold = remember { ColorMatrix(GameState.goldMatrix().array) }
    val things = remember(profile.cabinet) {
        profile.cabinet.mapNotNull { key ->
            val (scene, item) = key.split(':').let { if (it.size == 2) it[0] to it[1] else return@mapNotNull null }
            val w = worlds.all.firstOrNull { it.id == scene } ?: return@mapNotNull null
            val pic = worlds.itemPicture(w, item) ?: return@mapNotNull null
            Triple(w, w.items[item]?.name ?: item, pic.asImageBitmap())
        }
    }
    val perPage = SHELVES.size * PER_SHELF
    var page by remember { mutableIntStateOf(0) }
    var note by remember { mutableStateOf<Pair<String, String>?>(null) }
    val pages = maxOf(1, (things.size + perPage - 1) / perPage)
    BoxWithConstraints(Modifier.fillMaxSize().background(C.dusk)) {
        val h = maxHeight; val w = maxWidth
        Backdrop(worlds, "ui_cabinet")
        // the visible part of the 1024×1536 picture once cropped to the screen height
        val imgW = h * (1024f / 1536f)
        val left = (w - imgW) / 2 + imgW * .15f
        val inner = imgW * .70f
        val slot = inner / PER_SHELF
        things.drop(page * perPage).take(perPage).forEachIndexed { i, (world, name, pic) ->
            val shelf = SHELVES[i / PER_SHELF]
            val size = minOf(slot * .9f, h * .1f)
            Image(pic, name, Modifier.offset(x = left + slot * (i % PER_SHELF) + (slot - size) / 2, y = h * shelf - size + 2.dp).size(size)
                .tap { note = name to world.name }, contentScale = ContentScale.Fit, colorFilter = ColorFilter.colorMatrix(gold))
        }
        Row(Modifier.fillMaxWidth().statusBarsPadding().padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            BackChip(onBack)
            Spacer(Modifier.width(10.dp))
            PlateButton(L("Кабинет редкостей · ${things.size}", "Cabinet · ${things.size}"), Modifier.weight(1f), height = 50.dp) { }
        }
        if (things.isEmpty()) Bubble(L("Тут будут золотые вещи. Они попадаются редко и иногда блестят – смотри внимательно.",
            "Golden things go here. They're rare and glint now and then – keep your eyes open."), Modifier.align(Alignment.Center))
        if (pages > 1) Row(Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 14.dp), horizontalArrangement = Arrangement.spacedBy(14.dp), verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(44.dp).background(C.paper, CircleShape).alpha(if (page > 0) 1f else .4f).tap { if (page > 0) page-- }, contentAlignment = Alignment.Center) { Text("‹", fontSize = 26.sp, color = C.ink) }
            Text("${page + 1} / $pages", fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = C.cream)
            Box(Modifier.size(44.dp).background(C.paper, CircleShape).alpha(if (page < pages - 1) 1f else .4f).tap { if (page < pages - 1) page++ }, contentAlignment = Alignment.Center) { Text("›", fontSize = 26.sp, color = C.ink) }
        }
        AnimatedVisibility(note != null, Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 76.dp), enter = fadeIn(), exit = fadeOut()) {
            note?.let { (name, from) ->
                PaperSlip(Modifier.width(280.dp).tap { note = null }, tilt = 1f) {
                    Text(L("Золотая вещь", "A golden thing"), fontFamily = Serif, fontStyle = FontStyle.Italic, fontSize = 13.sp, color = C.ink2)
                    Text(name, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 18.sp, color = C.ink)
                    Text(L("найдена: ", "found in: ") + from, fontFamily = Serif, fontSize = 13.sp, color = C.ink2)
                }
            }
        }
    }
}

// ───────────────────────────── about ─────────────────────────────

private const val BOT = "https://t.me/ArcaneWhisperBot?start="
private const val CHAT = "https://t.me/+Q4gFEDk8O842OGVi"
private const val SITE = "https://bigdevwhale.github.io/stillcraft/"
private const val SUPPORT = "https://bigdevwhale.github.io/stillcraft/support/"

@Suppress("UNUSED_PARAMETER")
@Composable
fun AboutScreen(store: Store, onBack: () -> Unit) {
    val ctx = LocalContext.current
    fun open(url: String) = runCatching { ctx.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) }
    Box(Modifier.fillMaxSize().background(C.dusk)) {
        Backdrop(LocalWorlds.current, "ui_bureau")
        Box(Modifier.fillMaxSize().background(Color(0x8C140F0C)))
    Box(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding()) {
        BackChip(onBack, Modifier.padding(12.dp))
        PaperSlip(Modifier.align(Alignment.Center).padding(horizontal = 18.dp).fillMaxWidth(), tilt = -.8f) {
            Heading(L("Бюро находок", "Lost & Found"), 26)
            Text(L("Люди теряют вещи и пишут в бюро. Ты принимаешь письмо и ищешь пропажу. Барсук подскажет, если нюх не устал.",
                "People lose things and write to the bureau. You take the letter and find what was lost. Badger helps while his nose isn't tired."),
                Modifier.padding(vertical = 8.dp), fontFamily = Serif, fontSize = 15.sp, lineHeight = 20.sp, color = C.ink)
            Label(L("Язык", "Language"))
            Row(Modifier.padding(vertical = 6.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                val cur = androidx.appcompat.app.AppCompatDelegate.getApplicationLocales().toLanguageTags().take(2)
                listOf("" to L("Авто", "Auto"), "ru" to "Русский", "en" to "English").forEach { (tag, name) ->
                    FolderTab(name, cur == tag, Modifier.weight(1f)) { setLanguage(tag) }
                }
            }
            Spacer(Modifier.height(8.dp))
            SlipButton(L("Сообщить об ошибке", "Report a bug")) { open(BOT + "bug_lostfound") }
            Spacer(Modifier.height(8.dp))
            TicketButton(L("Предложить идею", "Suggest an idea")) { open(BOT + "wish_lostfound") }
            Spacer(Modifier.height(8.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                SlipButton("StillCraft", Modifier.weight(1f), color = Color(0xFF4B3F58)) { open(SITE) }
                SlipButton("Telegram", Modifier.weight(1f), color = Color(0xFF4B3F58)) { open(CHAT) }
                SlipButton(L("Поддержать", "Support"), Modifier.weight(1f), color = Color(0xFF7A5C1E)) { open(SUPPORT) }
            }
            Text(L("Все картинки нарисованы нейросетью по нашим описаниям. Версия ", "Pictures painted by a neural network from our descriptions. Version ") + BuildConfig.VERSION_NAME,
                Modifier.padding(top = 10.dp).fillMaxWidth(), fontFamily = Serif, fontStyle = FontStyle.Italic, fontSize = 12.sp, color = C.ink2, textAlign = TextAlign.Center)
        }
    }
    }
}

