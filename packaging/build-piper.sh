#!/usr/bin/env bash
# Builds the piper voice engine for this Mac and packs it the way src/audio.rs
# downloads it: a piper/ folder with the program, its libraries and
# espeak-ng's data. Upstream's "aarch64" macOS download is an Intel build
# (program and libraries): Apple silicon runs it only with Rosetta, which
# most Macs do not have, so the voices stayed silent there.
# Used by .github/workflows/release.yml and check-platforms.yml.
#
# usage: packaging/build-piper.sh <archive.tar.gz>
set -euo pipefail

TAG=2023.11.14-2
out="$(pwd)/$1"
work="${RUNNER_TEMP:-${TMPDIR:-/tmp}}/piper"
rm -rf "$work"
git clone --quiet --depth 1 --branch "$TAG" https://github.com/rhasspy/piper "$work"
git clone --quiet --depth 1 --branch 2023.11.14-4 https://github.com/rhasspy/piper-phonemize "$work/phonemize"

# the dependencies built inside (espeak-ng, fmt, spdlog) read these too
export CMAKE_BUILD_TYPE=Release
export MACOSX_DEPLOYMENT_TARGET=11.0
# onnxruntime 1.14.1 for this Mac from Microsoft's NuGet package (its GitHub
# releases, which piper-phonemize's build downloads, are gone)
arch=$([ "$(uname -m)" = arm64 ] && echo arm64 || echo x64)
ort="$work/onnxruntime"
mkdir -p "$ort/lib"
curl -sSfL -o "$work/ort.nupkg" https://www.nuget.org/api/v2/package/Microsoft.ML.OnnxRuntime/1.14.1
unzip -q "$work/ort.nupkg" 'build/native/include/*' "runtimes/osx.10.14-$arch/native/libonnxruntime.dylib" -d "$work/ort"
mv "$work/ort/build/native/include" "$ort/include"
# the name its install id gives, as the upstream archive has it
mv "$work/ort/runtimes/osx.10.14-$arch/native/libonnxruntime.dylib" "$ort/lib/libonnxruntime.1.14.1.dylib"
ln -s libonnxruntime.1.14.1.dylib "$ort/lib/libonnxruntime.dylib"
pi="$work/pi"
cmake -S "$work/phonemize" -B "$work/phonemize/build" -DCMAKE_INSTALL_PREFIX="$pi" -DONNXRUNTIME_DIR="$ort"
cmake --build "$work/phonemize/build" --config Release -j 4
cmake --install "$work/phonemize/build"
cmake -S "$work" -B "$work/build" -DCMAKE_INSTALL_PREFIX="$work/install" -DPIPER_PHONEMIZE_DIR="$pi"
cmake --build "$work/build" --config Release --target piper -j 4
cmake --install "$work/build"

stage="$work/stage/piper"
mkdir -p "$stage"
cp "$work/install/piper" "$stage/"
cp -R "$work/install/espeak-ng-data" "$stage/"
cp -P "$pi/lib/"*.dylib "$stage/"
# espeak-ng's Unicode library, wherever its build left it
[ -e "$stage/libucd.dylib" ] || find "$work" -name 'libucd*.dylib' -exec cp -P {} "$stage/" \;
cp "$work/LICENSE.md" "$stage/piper-LICENSE.md"

# every library found beside the program, wherever it was built
for f in "$stage/piper" "$stage"/*.dylib; do
  [ -L "$f" ] && continue
  case "$f" in *.dylib) install_name_tool -id "@rpath/$(basename "$f")" "$f" ;; esac
  otool -L "$f" | tail -n +2 | awk '{print $1}' | while read -r dep; do
    case "$dep" in
      /usr/lib/* | /System/*) ;;
      *) install_name_tool -change "$dep" "@rpath/$(basename "$dep")" "$f" ;;
    esac
  done
  install_name_tool -add_rpath @loader_path "$f" 2>/dev/null || true
  # Apple silicon runs only signed code: an ad-hoc signature, as the app has
  codesign --force --sign - "$f"
done
otool -L "$stage/piper"
# built for this Mac, and it starts: no library missing
file "$stage/piper" | grep -q "$(uname -m)"
"$stage/piper" --help >/dev/null

rm -f "$out"
tar -czf "$out" -C "$work/stage" piper
ls -l "$out"
