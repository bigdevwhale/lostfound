package app.lostfound.ui

import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.runtime.getValue
import android.graphics.Bitmap
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.offset
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import app.lostfound.data.L
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

@Composable
fun rememberBitmap(key: Any, load: () -> Bitmap): ImageBitmap = remember(key) { load().asImageBitmap() }

/** A strip of till paper with torn zigzag edges top and bottom; handwriting on it brings its own ruled lines. */
@Composable
fun PaperSlip(modifier: Modifier = Modifier, tilt: Float = 0f, content: @Composable ColumnScope.() -> Unit) {
    Box(modifier.rotate(tilt)) {
        Canvas(Modifier.matchParentSize()) {
            val t = 7.dp.toPx()
            val path = Path().apply {
                moveTo(0f, t)
                var x = 0f
                while (x < size.width) { lineTo(x + t, 0f); lineTo(x + 2 * t, t); x += 2 * t }
                lineTo(size.width, size.height - t)
                x = size.width
                while (x > 0) { lineTo(x - t, size.height); lineTo(x - 2 * t, size.height - t); x -= 2 * t }
                close()
            }
            drawPath(path, Color(0x55000000), style = Stroke(6.dp.toPx()))
            drawPath(path, C.paper)
        }
        Column(Modifier.padding(horizontal = 18.dp, vertical = 18.dp), content = content)
    }
}

/** A worn red-ink rubber stamp: the Codex ink frame with a word inside. */
@Composable
fun Stamp(frame: ImageBitmap, word: String, modifier: Modifier = Modifier, fontSize: Int = 13) {
    Box(modifier.graphicsLayer { alpha = .9f }, contentAlignment = Alignment.Center) {
        Image(frame, null, Modifier.matchParentSize(), contentScale = ContentScale.FillBounds)
        Text(word, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = fontSize.sp, letterSpacing = 2.sp, color = C.red)
    }
}

/** The art of the screens, for the parts drawn from Codex pictures (provided once in Root). */
val LocalWorlds = staticCompositionLocalOf<app.lostfound.data.Worlds> { error("no worlds") }

@Composable
fun uiArt(name: String): ImageBitmap {
    val w = LocalWorlds.current
    return remember(name) { w.ui(name).asImageBitmap() }
}

/** Draws [img] scaled to the height, its left and right caps kept, the middle stretched: plates keep round screws. */
fun DrawScope.drawSliced(img: ImageBitmap, left: Float, right: Float) {
    val k = size.height / img.height
    val l = (img.width * left).toInt(); val r = (img.width * right).toInt()
    val ld = (l * k).toInt(); val rd = (r * k).toInt(); val H = size.height.toInt(); val W = size.width.toInt()
    drawImage(img, IntOffset(0, 0), IntSize(l, img.height), IntOffset(0, 0), IntSize(ld, H), filterQuality = FilterQuality.Medium)
    drawImage(img, IntOffset(l, 0), IntSize(img.width - l - r, img.height), IntOffset(ld, 0), IntSize(W - ld - rd, H), filterQuality = FilterQuality.Medium)
    drawImage(img, IntOffset(img.width - r, 0), IntSize(r, img.height), IntOffset(W - rd, 0), IntSize(rd, H), filterQuality = FilterQuality.Medium)
}

/** Letters stamped into brass: dark, with a thin light edge below. */
private val engraved = TextStyle(fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 16.sp, letterSpacing = 1.5.sp, color = Color(0xFF3B2A12),
    shadow = Shadow(Color(0x99FFF2C8), Offset(0f, 2f), 0f))

/** The main action: an engraved brass nameplate. */
@Composable
fun PlateButton(text: String, modifier: Modifier = Modifier, height: Dp = 56.dp, onClick: () -> Unit) {
    val img = uiArt("btn_plate")
    Box(modifier.fillMaxWidth().height(height).drawBehind { drawSliced(img, .12f, .12f) }.tap(onClick), contentAlignment = Alignment.Center) {
        Text(text.uppercase(), style = engraved, textAlign = TextAlign.Center, maxLines = 1)
    }
}

/** A second action: a worn cardboard ticket stub. */
@Composable
fun TicketButton(text: String, modifier: Modifier = Modifier, height: Dp = 48.dp, onClick: () -> Unit) {
    val img = uiArt("btn_ticket")
    Box(modifier.fillMaxWidth().height(height).drawBehind { drawSliced(img, .1f, .08f) }.tap(onClick).padding(start = 10.dp), contentAlignment = Alignment.Center) {
        Text(text, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp, letterSpacing = .5.sp, color = C.ink, maxLines = 1)
    }
}

/** Kept for old call sites: teal means the main action (a brass plate), any other colour a ticket stub. */
@Composable
fun SlipButton(text: String, modifier: Modifier = Modifier, color: Color = C.teal, onClick: () -> Unit) =
    if (color == C.teal) PlateButton(text, modifier, onClick = onClick) else TicketButton(text, modifier, onClick = onClick)

/** A card-catalogue drawer front; the word is written by hand on the card in its brass frame. */
@Composable
fun DrawerButton(text: String, modifier: Modifier = Modifier, dark: Boolean = false, badge: String? = null, onClick: () -> Unit) {
    val img = uiArt(if (dark) "btn_drawer_dark" else "btn_drawer")
    BoxWithConstraints(modifier.aspectRatio(640f / 391f).tap(onClick)) {
        val dh = maxHeight.value
        Image(img, text, Modifier.fillMaxSize(), contentScale = ContentScale.FillBounds)
        Box(Modifier.offset(maxWidth * .2f, maxHeight * .245f).size(maxWidth * .59f, maxHeight * .39f), contentAlignment = Alignment.Center) {
            Text(text, fontFamily = Hand, fontSize = (dh * .185f).sp, lineHeight = (dh * .175f).sp, color = C.handInk, textAlign = TextAlign.Center, maxLines = 2)
        }
        if (badge != null) Box(Modifier.align(Alignment.TopEnd).offset((-6).dp, 4.dp).background(C.red, RoundedCornerShape(3.dp)).padding(horizontal = 6.dp, vertical = 1.dp)) {
            Text(badge, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 12.sp, color = C.cream)
        }
    }
}

/** A manila folder tab, raised when it is the open one. */
@Composable
fun FolderTab(text: String, on: Boolean, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val img = uiArt("btn_folder")
    Box(modifier.height(44.dp).graphicsLayer { translationY = if (on) -6f else 4f; alpha = if (on) 1f else .82f }
        .drawBehind { drawSliced(img, .42f, .06f) }.tap(onClick).padding(top = 10.dp), contentAlignment = Alignment.Center) {
        Text(text, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = if (on) C.ink else C.ink2, maxLines = 1)
    }
}

/** The counter's brass bell push, used to go back. */
@Composable
fun BellButton(modifier: Modifier = Modifier, size: Dp = 48.dp, onClick: () -> Unit) {
    Image(uiArt("btn_bell"), L("Назад", "Back"), modifier.size(size).tap(onClick), contentScale = ContentScale.Fit)
}

@Composable
fun StarsRow(n: Int, size: Dp = 34.dp, of: Int = 3) {
    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) { repeat(of) { Star(it < n, size) } }
}

@Composable
fun Star(on: Boolean, size: Dp) {
    Canvas(Modifier.size(size)) {
        val r = this.size.minDimension / 2
        val p = Path()
        for (i in 0 until 10) {
            val a = Math.PI / 5 * i - Math.PI / 2
            val rr = if (i % 2 == 0) r else r * .45f
            val x = center.x + (rr * Math.cos(a)).toFloat(); val y = center.y + (rr * Math.sin(a)).toFloat()
            if (i == 0) p.moveTo(x, y) else p.lineTo(x, y)
        }
        p.close()
        if (on) drawPath(p, C.gold)
        drawPath(p, if (on) Color(0xFF8A6418) else Color(0xFFA8977C), style = Stroke(1.3.dp.toPx()))
    }
}

/** A plain tappable without the ripple, for pictures of things. */
fun Modifier.tap(onClick: () -> Unit) = clickable(interactionSource = null, indication = null, onClick = onClick)

@Composable
fun Label(text: String, modifier: Modifier = Modifier) = Text(text.uppercase(), modifier, style = labelStyle)

/**
 * Handwriting: the hand font a little larger than the size asked (its letters are small), each line sitting on a faint ruled line
 * drawn right under its own baseline, so the writing always lands on the rules.
 */
@Composable
fun HandText(text: String, size: Int = 20, color: Color = C.handInk, modifier: Modifier = Modifier, align: TextAlign? = null, ruled: Boolean = true) {
    var layout by remember { mutableStateOf<androidx.compose.ui.text.TextLayoutResult?>(null) }
    Text(text, modifier.drawBehind {
        val l = layout ?: return@drawBehind
        if (!ruled) return@drawBehind
        for (i in 0 until l.lineCount) {
            val y = l.getLineBaseline(i) + 3.dp.toPx()
            drawLine(C.paperLine, Offset(-6.dp.toPx(), y), Offset(this.size.width + 6.dp.toPx(), y), 1.dp.toPx())
        }
    }, fontFamily = Hand, fontSize = (size * 1.2).sp, lineHeight = (size * 1.45).sp, color = color, textAlign = align, onTextLayout = { layout = it })
}

@Composable
fun Heading(text: String, size: Int = 24) = Text(text, fontFamily = Serif, fontWeight = FontWeight.Bold, fontSize = size.sp, color = C.ink,
    modifier = Modifier.fillMaxWidth(), textAlign = TextAlign.Center)

/** A wax seal for a certificate: a lumpy red disc, a pressed ring and a star; grey and flat when not yet earned. */
@Composable
fun Seal(size: Dp, on: Boolean = true) {
    Canvas(Modifier.size(size)) {
        val r = this.size.minDimension / 2
        val wax = if (on) Color(0xFFA3271C) else Color(0xFFB9AD98)
        val dark = if (on) Color(0xFF6E140E) else Color(0xFF9C8F79)
        val blob = Path()
        for (i in 0..24) {
            val a = Math.PI * 2 * i / 24
            val rr = r * (if (i % 2 == 0) .98f else .9f)
            val x = center.x + (rr * Math.cos(a)).toFloat(); val y = center.y + (rr * Math.sin(a)).toFloat()
            if (i == 0) blob.moveTo(x, y) else blob.lineTo(x, y)
        }
        blob.close()
        drawPath(blob, wax)
        drawCircle(dark, r * .66f, style = Stroke(r * .08f))
        val star = Path()
        for (i in 0 until 10) {
            val a = Math.PI / 5 * i - Math.PI / 2
            val rr = if (i % 2 == 0) r * .42f else r * .18f
            val x = center.x + (rr * Math.cos(a)).toFloat(); val y = center.y + (rr * Math.sin(a)).toFloat()
            if (i == 0) star.moveTo(x, y) else star.lineTo(x, y)
        }
        star.close()
        drawPath(star, dark)
        if (on) drawCircle(Color(0x40FFFFFF), r * .22f, center - Offset(r * .38f, r * .38f))
    }
}
