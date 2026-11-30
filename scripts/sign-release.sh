#!/usr/bin/env bash
# Copyright 2026 Marc-Antoine Ruel. All rights reserved.
# Use of this source code is governed under the Apache License, Version 2.0
# that can be found in the LICENSE file.

# Sign, notarize and verify ask's app ZIP and DMG on macOS.

set -euo pipefail

archive=$1
out=$2
version=$3
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
mkdir "$out"
cd -- "$work"
app=ask.app
mkdir -p "$app/Contents/MacOS"
# Extract only the executable bytes. No candidate paths or scripts enter the signing environment.
tar -xOzf "$archive" ask >"$app/Contents/MacOS/ask"
chmod 755 "$app/Contents/MacOS/ask"

short_version=${version#v}
short_version=${short_version%%-*}
cat >"$app/Contents/Info.plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleExecutable</key><string>ask</string>
<key>CFBundleIdentifier</key><string>com.fghbuild.ask</string>
<key>CFBundleName</key><string>ask</string>
<key>CFBundleVersion</key><string>$short_version</string>
<key>CFBundleShortVersionString</key><string>$short_version</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>LSMinimumSystemVersion</key><string>13.0</string>
</dict></plist>
EOF
codesign --force --sign "$APPLE_DEVELOPER_CERTIFICATE_ID" --options runtime --timestamp "$app"
team=$(codesign --display --verbose=4 "$app" 2>&1 | sed -n 's/^TeamIdentifier=//p')
[[ "$team" == "$APPLE_TEAM_ID" ]]

notarize() {
  local submission
  submission=$(xcrun notarytool submit "$1" --apple-id "$APPLE_ID" --password "$APPLE_APP_PASSWORD" \
    --team-id "$APPLE_TEAM_ID" --wait --output-format json)
  printf '%s\n' "$submission"
  printf '%s\n' "$submission" | jq -er 'select(.status == "Accepted") | .id'
}

verify_app() {
  codesign --verify --deep --strict "$1"
  xcrun stapler validate "$1"
  spctl --assess --verbose --type execute "$1"
}

ditto -c -k --keepParent "$app" submission.zip
notarize submission.zip
xcrun stapler staple "$app"
verify_app "$app"
ditto -c -k --keepParent "$app" "$out/ask.zip"
ditto -x -k "$out/ask.zip" extracted
verify_app extracted/ask.app

mkdir contents
ditto "$app" contents/ask.app
ln -s /Applications contents/Applications
dmg="$out/ask.dmg"
hdiutil create -volname ask -srcfolder contents -format UDZO "$dmg"
codesign --sign "$APPLE_DEVELOPER_CERTIFICATE_ID" --timestamp "$dmg"
notarize "$dmg"
xcrun stapler staple "$dmg"
codesign --verify --strict "$dmg"
xcrun stapler validate "$dmg"
spctl --assess --type open --context context:primary-signature "$dmg"
mkdir mounted
hdiutil attach -readonly -nobrowse -mountpoint "$work/mounted" "$dmg"
trap 'hdiutil detach "$work/mounted"; rm -r -- "$work"' EXIT
verify_app mounted/ask.app
