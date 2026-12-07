package app.lostfound.ui

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import app.lostfound.R

/** Old Standard TT: the print of old receipts and books. */
val Serif = FontFamily(
    Font(R.font.old_standard, FontWeight.Normal),
    Font(R.font.old_standard_bold, FontWeight.Bold),
    Font(R.font.old_standard_italic, FontWeight.Normal, FontStyle.Italic),
)

/** Marck Script: what owners and the dog write by hand. */
val Hand = FontFamily(Font(R.font.caveat))

object C {
    val paper = Color(0xFFEFE4CC)
    val paperLine = Color(0x145A4628)
    val ink = Color(0xFF2D2620)
    val ink2 = Color(0xFF5A4C3E)
    val handInk = Color(0xFF2B3550)
    val red = Color(0xFF962620)
    val teal = Color(0xFF3F6E6A)
    val tealDark = Color(0xFF2B4D4A)
    val dusk = Color(0xFF1E1A16)
    val gold = Color(0xFFC8962E)
    val cream = Color(0xFFF4EAD6)
}

val labelStyle = TextStyle(fontFamily = Serif, fontSize = 11.sp, letterSpacing = 1.5.sp, color = C.ink2)

@Composable
fun LostFoundTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = darkColorScheme(primary = C.teal, background = C.dusk, surface = C.paper), content = content)
}
