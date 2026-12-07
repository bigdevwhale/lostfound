<div align="center">

<img src="docs/logo.png" width="96" alt="Lost & Found" />

# Lost & Found

### A hidden-object game: people lose things, and you and Badger the basset hound find them

[Website](https://bigdevwhale.github.io/stillcraft/apps/lostfound/) · [Download APK](https://github.com/bigdevwhale/lostfound/releases/latest/download/LostFound.apk) · [Русский](README.ru.md) · [Changelog](CHANGELOG.md)

</div>

You are the new clerk at the city lost & found bureau, and Badger, an old basset hound, is there to help. Every day a letter comes in: a conductor left her things in the station's left-luggage room, a cabin boy dropped everything in the captain's cabin, a student lost hers in the potions classroom. You open the place, read the tags and search.

The things are painted right into the picture, not stuck on top, and every order lays them out anew, so the same room plays differently each time.

No ads, no purchases, no internet.

<p align="center">
<img src="docs/screenshots/en/1-bureau.png" width="200" alt="The bureau">
<img src="docs/screenshots/en/2-letter.png" width="200" alt="An order letter">
<img src="docs/screenshots/en/3-search.png" width="200" alt="Searching">
</p>

## How it plays

- **Tags.** Six tags hang at the bottom. Some name the thing, some show only its outline, some are a riddle in the owner's words, and some ask for a pair.
- **Badger.** Stuck? Tap Badger: he sniffs and shows where to look. His nose gets tired, and three finds in a row rest it.
- **Stars.** One for finding everything, one for doing it without Badger, one for doing it in ninety seconds. Tap wildly and the glass fogs up for a moment.
- **Night shift.** Switch on the lantern and you only see what's under your finger.
- **21 worlds, 63 places.** First the home town: the station, an attic, a flea market. Then worlds in the spirit of favourite films and games: an inventor's workshop, star smugglers, a potion tower, an island of giants, a pirate cove, cube country, an atomic shelter and more. New worlds open with stars.
- **Cabinet of rarities.** Now and then a golden thing glints in a room. Find it and it goes on the cabinet shelf.
- **Certificates and ranks.** 26 certificates for clean orders, night shifts and long streaks, and ranks from trainee to master of the bureau.

<p align="center">
<img src="docs/screenshots/en/4-board.png" width="200" alt="Order board">
<img src="docs/screenshots/en/5-cabinet.png" width="200" alt="Cabinet of rarities">
<img src="docs/screenshots/en/6-certificates.png" width="200" alt="Certificates">
</p>

The pictures were painted by a neural network from our descriptions. The worlds only echo famous films and games: none of their characters, names or signature things appear.

## Install

Download [LostFound.apk](https://github.com/bigdevwhale/lostfound/releases/latest/download/LostFound.apk) on a phone with Android 9 or newer, open it and allow installs from that source when Android asks.

## Privacy

The game sends nothing anywhere: stars, certificates and finds stay on the phone. See [PRIVACY.md](PRIVACY.md).

## Building

```bash
./gradlew assembleDebug                      # app.lostfound.dev, next to a real install
./gradlew assembleDebug -Popenall            # the same with every scene open
./gradlew assembleDebug -Pdemo -Pdemolang=ru # app.lostfound.demo with sample progress, for screenshots
tools/capture.sh ru                          # the README screenshots from the demo build
./gradlew assembleRelease                    # signed when SIGNING_* variables are set
```

The scenes come from `tools/make_worlds.py` (Codex pictures, items painted in patch by patch); `tools/export_assets.py` packs them into `app/src/main/assets`. The texts live in `tools/texts.py`.

Part of [StillCraft](https://bigdevwhale.github.io/stillcraft/), small free apps without ads.

## License

[MIT](LICENSE)
