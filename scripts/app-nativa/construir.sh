#!/bin/bash
# Construye el programa de Cabra Beats (ventana propia, sin Chrome). Se hace UNA vez.
set -e
D="$(cd "$(dirname "$0")/../.." && pwd)"; APP="$D/Cabra Beats.app"
swiftc -O -o "$APP/Contents/MacOS/CabraBeats" "$D/scripts/app-nativa/main.swift" -framework Cocoa -framework WebKit
cd "$APP/Contents/MacOS" && for f in *; do [ "$f" = CabraBeats ] || rm -f "$f"; done
/usr/libexec/PlistBuddy -c "Set :CFBundleExecutable CabraBeats" "$APP/Contents/Info.plist"
for DEST in "$HOME/Desktop"; do rm -rf "$DEST/Cabra Beats.app"; cp -R "$APP" "$DEST/"; done
xattr -cr "$HOME/Desktop/Cabra Beats.app" 2>/dev/null; codesign --force --deep -s - "$HOME/Desktop/Cabra Beats.app" 2>/dev/null || true
echo "✔ Listo: icono «Cabra Beats» en tu escritorio. Doble clic y se abre."
