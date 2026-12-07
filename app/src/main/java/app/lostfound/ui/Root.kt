package app.lostfound.ui

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import app.lostfound.data.Profile
import app.lostfound.data.Store
import app.lostfound.data.World
import app.lostfound.data.Worlds
import kotlinx.coroutines.launch
import java.time.LocalDate

sealed interface Screen {
    data object Home : Screen
    data object Board : Screen
    data object FilmBoard : Screen
    data object Cabinet : Screen
    data object About : Screen
    data object Awards : Screen
    data class Game(val scene: String, val skipIntro: Boolean = false) : Screen
}

/**
 * Which scenes are open: the town from the start; every next universe after three more stars;
 * inside a universe a scene opens once the one before it has a closed order.
 */
fun isOpen(w: World, worlds: Worlds, p: Profile): Boolean {
    if (app.lostfound.BuildConfig.OPEN_ALL) return true
    val us = worlds.universes()
    val ui = us.indexOfFirst { u -> u.any { it.id == w.id } }
    if (p.totalStars < unlockStars(ui)) return false
    val scenes = us[ui]
    val si = scenes.indexOfFirst { it.id == w.id }
    return si == 0 || (p.stars[scenes[si - 1].id] ?: 0) > 0
}

fun unlockStars(universeIndex: Int) = if (universeIndex == 0) 0 else 2 + universeIndex * 3

/** Today's order: one open scene, the same all day. */
fun todaysScene(worlds: Worlds, p: Profile): World {
    val open = worlds.all.filter { isOpen(it, worlds, p) }
    val fresh = open.filter { (p.stars[it.id] ?: 0) == 0 }.ifEmpty { open }
    return fresh[(LocalDate.now().toEpochDay() % fresh.size).toInt()]
}

@Composable
fun Root(store: Store, worlds: Worlds, open: String?) {
    val profile by store.profile.collectAsState(Profile())
    val scope = rememberCoroutineScope()
    // `open` (debug and demo intents): board, cabinet, awards, about, a scene id, or play:<scene> to skip the order letter
    var screen by remember { mutableStateOf<Screen>(when (open) {
        null -> Screen.Home
        "board" -> Screen.Board
        "board:film" -> Screen.FilmBoard
        "cabinet" -> Screen.Cabinet
        "awards" -> Screen.Awards
        "about" -> Screen.About
        else -> Screen.Game(open.removePrefix("play:"), skipIntro = open.startsWith("play:"))
    }) }
    BackHandler(screen != Screen.Home) { screen = Screen.Home }
    // certificates already deserved by the record (e.g. from before they existed) are given quietly
    androidx.compose.runtime.LaunchedEffect(profile) {
        val due = app.lostfound.data.AWARDS.filter { it.id !in profile.awards && it.earned(profile, worlds) }
        if (due.isNotEmpty()) store.setProfile { p -> p.copy(awards = p.awards + due.map { it.id }.filter { it !in p.awards }) }
    }
    androidx.compose.runtime.CompositionLocalProvider(LocalWorlds provides worlds) {
    AnimatedContent(screen, transitionSpec = { fadeIn() togetherWith fadeOut() }, label = "screen") { s ->
        when (s) {
            Screen.Home -> HomeScreen(worlds, profile,
                onToday = { screen = Screen.Game(todaysScene(worlds, profile).id) },
                onBoard = { screen = Screen.Board }, onCabinet = { screen = Screen.Cabinet }, onAwards = { screen = Screen.Awards }, onAbout = { screen = Screen.About },
                onGreeted = { scope.launch { store.setProfile { it.copy(greeted = true) } } })
            Screen.Board -> BoardScreen(worlds, profile, onPlay = { screen = Screen.Game(it) }, onBack = { screen = Screen.Home })
            Screen.FilmBoard -> BoardScreen(worlds, profile, onPlay = { screen = Screen.Game(it) }, onBack = { screen = Screen.Home }, startGroup = app.lostfound.data.Group.FILM)
            Screen.Cabinet -> CabinetScreen(worlds, profile, onBack = { screen = Screen.Home })
            Screen.About -> AboutScreen(store, onBack = { screen = Screen.Home })
            Screen.Awards -> AwardsScreen(worlds, profile, onBack = { screen = Screen.Home })
            is Screen.Game -> GameScreen(worlds.byId(s.scene), worlds, profile.orders, s.skipIntro,
                onClose = { store.closeOrder(it, worlds) },
                onLeave = { screen = Screen.Home })
        }
    }
    }
}
