package app.lostfound

import android.os.Bundle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.appcompat.app.AppCompatDelegate
import androidx.core.os.LocaleListCompat
import app.lostfound.data.Lang
import app.lostfound.data.Store
import app.lostfound.data.Worlds
import app.lostfound.ui.LostFoundTheme
import app.lostfound.ui.Root

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        if (BuildConfig.DEMO && BuildConfig.DEMO_LANG.isNotEmpty() && AppCompatDelegate.getApplicationLocales().toLanguageTags() != BuildConfig.DEMO_LANG) {
            AppCompatDelegate.setApplicationLocales(LocaleListCompat.forLanguageTags(BuildConfig.DEMO_LANG)); return
        }
        Lang.ru = resources.configuration.locales[0].language == "ru"
        enableEdgeToEdge()
        val store = Store(applicationContext)
        val worlds = Worlds(applicationContext)
        if (BuildConfig.DEMO) kotlinx.coroutines.runBlocking { app.lostfound.data.DemoSeed.run(store, worlds) }
        val open = intent.getStringExtra("scene")
        setContent { LostFoundTheme { Root(store, worlds, open) } }
    }
}

/** Switches the app language: "" follows the phone, "ru" or "en" pins it. The activity restarts in the new language. */
fun setLanguage(tag: String) = AppCompatDelegate.setApplicationLocales(if (tag.isEmpty()) LocaleListCompat.getEmptyLocaleList() else LocaleListCompat.forLanguageTags(tag))
