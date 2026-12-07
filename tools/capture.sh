#!/usr/bin/env bash
# Full-size screenshots for README/site: tools/capture.sh ru|en  (needs the -Pdemo -Pdemolang=<lang> debug build installed)
export ANDROID_SERIAL=${ANDROID_SERIAL:-d7a925e6} MSYS_NO_PATHCONV=1
lang=$1; out=docs/screenshots/$lang; mkdir -p "$out"
pkg=app.lostfound.demo
st=$(adb shell dumpsys telephony.registry | grep -m1 mCallState | tr -dc 0-9)
[ "$st" = "0" ] || { echo "call active, abort"; exit 1; }
adb shell am force-stop $pkg; adb shell pm clear $pkg >/dev/null
adb shell am start -n $pkg/app.lostfound.MainActivity >/dev/null; sleep 6
n=1
for o in home potions play:pirates board:film cabinet awards; do
  adb shell am force-stop $pkg
  if [ "$o" = home ]; then adb shell am start -n $pkg/app.lostfound.MainActivity >/dev/null
  else adb shell am start -n $pkg/app.lostfound.MainActivity --es scene "$o" >/dev/null; fi
  sleep 6
  adb shell dumpsys window | grep -q "mCurrentFocus.*$pkg" || { echo "another app in front, abort"; exit 1; }
  case $o in home) name=bureau;; potions) name=letter;; play:pirates) name=search;; board:film) name=board;; cabinet) name=cabinet;; awards) name=certificates;; esac
  adb exec-out screencap -p > "$out/$n-$name.png"; n=$((n+1))
done
adb shell am force-stop $pkg
