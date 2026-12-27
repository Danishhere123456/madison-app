#!/bin/bash
# Builds and signs the app with plain command line tools. SDK jar, dexer and signer can be Google's (on GitHub) or Ubuntu's (here).
set -e
H="$(cd "$(dirname "$0")" && pwd)"; O="$H/out"; WWW="${WWW:-$H/../www}"
JAR="${ANDROID_JAR:-/usr/share/java/com.android.android-23.jar}"
rm -rf "$O"; mkdir -p "$O"/{res,gen,classes,stubs,assets}
aapt2 compile --dir "$H/res" -o "$O/res.zip"
mkdir -p "$O/assets/www"; cp -r "$WWW"/. "$O/assets/www/"; cp "$H/serif.ttf" "$O/assets/"
# one newer setting that this SDK file does not know yet
aapt package -f -x -M "$H/sdk31/AndroidManifest.xml" -S "$H/sdk31/res" -F "$O/sdk31.apk"
aapt2 link -o "$O/base.apk" -I "$JAR" -I "$O/sdk31.apk" --manifest "$H/AndroidManifest.xml" --java "$O/gen" -A "$O/assets" -0 webp -0 woff2 -0 ttf --min-sdk-version 26 --target-sdk-version 34 --version-code "${CODE:-3}" --version-name "${NAME:-2.0.1}" --auto-add-overlay "$O/res.zip"
if [ -n "$D8" ]; then CP="$JAR"; else javac -nowarn -source 8 -target 8 -bootclasspath "$JAR" -d "$O/stubs" $(find "$H/stubs" -name '*.java') 2>/dev/null; CP="$O/stubs:$JAR"; fi
javac -nowarn -source 8 -target 8 -encoding UTF-8 -bootclasspath "$CP" -d "$O/classes" $(find "$H/java" "$O/gen" -name '*.java') 2>&1 | grep -v "warning\|^Note\|Picked up" || true
test -f "$O/classes/com/danish/madison/Main.class"
if [ -n "$D8" ]; then "$D8" --release --min-api 26 --lib "$JAR" --output "$O" $(find "$O/classes" -name '*.class'); else (cd "$O" && dalvik-exchange --dex --min-sdk-version=26 --output=classes.dex classes); fi
(cd "$O" && cp base.apk raw.apk && zip -q -X raw.apk classes.dex)
zipalign -f -p 4 "$O/raw.apk" "$O/aligned.apk"
[ -f "$H/key.p12" ] || keytool -genkeypair -keystore "$H/key.p12" -storetype PKCS12 -storepass madison -alias m -keyalg RSA -keysize 2048 -validity 12000 -dname "CN=Madison" >/dev/null 2>&1
apksigner sign --ks "$H/key.p12" --ks-pass pass:madison --ks-key-alias m --min-sdk-version 26 --out "$O/Madison.apk" "$O/aligned.apk"
apksigner verify --min-sdk-version 26 --print-certs "$O/Madison.apk" | head -2; ls -la "$O/Madison.apk"
