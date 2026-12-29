#!/bin/sh
# Build Navigator's AppImage for one architecture.
#
#   packaging/appimage/build.sh ARCH [OUTPUT_DIR]
#   packaging/appimage/build.sh ARCH --appdir-only DIRECTORY
#
# ARCH is x86_64 or aarch64, and must be this machine's: the image's own
# interpreter installs the extras' compiled wheels.  Needs a wheel in dist/
# (`python -m build`).  Writes OUTPUT_DIR (default build/appimage/)
# Navigator-ARCH.AppImage and its .zsync, gitignored: no version in the name,
# so releases/latest/download/Navigator-ARCH.AppImage always names the newest.
#
# - The interpreter is python-appimage's CPython 3.12 (manylinux2014, glibc
#   2.17 and up), and the packer appimagetool with the type-2 runtime; all
#   three are downloaded once into build/appimage-cache/ and checked against
#   the SHA-256 pinned below.  python-appimage replaces a minor release's
#   files in place when the next patch release is out, so a missing download
#   means: pin the new file and its hash.
# - Navigator is packaging/stage.sh's tree, checked whole (themes, catalogues,
#   Help, components), in usr/lib/navigator-fm, as the .deb has it.
# - The three extras (sftp, keyring, images) go into the interpreter's own
#   site-packages, compiled parts and all: an AppImage's user cannot
#   pip-install them later.
# - The update information lets AppImageUpdate and Gear Lever fetch the next
#   release's .zsync from GitHub's latest release.
#
# --appdir-only stops once the tree is assembled and checked, writing it into
# DIRECTORY (new or empty) instead of packing it: the classic snap's whole
# content (packaging/snap/snapcraft.yaml), which needs exactly this tree --
# its own relocatable interpreter, nothing exported -- and so is not built
# a second way.
set -eu

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"

ARCH=${1:?appimage/build.sh: name the architecture, x86_64 or aarch64}
ONLY_APPDIR=
if [ "${2:-}" = --appdir-only ]; then
    ONLY_APPDIR=${3:?appimage/build.sh: --appdir-only names the directory to write}
    if [ -e "$ONLY_APPDIR" ] && [ -n "$(ls -A "$ONLY_APPDIR")" ]; then
        echo "appimage/build.sh: $ONLY_APPDIR is not empty" >&2
        exit 1
    fi
    mkdir -p "$ONLY_APPDIR"
    APPDIR=$(cd "$ONLY_APPDIR" && pwd)
else
    OUT=${2:-build/appimage}
    APPDIR=build/appimage-stage/Navigator.AppDir
fi
CACHE=build/appimage-cache

PYTHON_RELEASE=https://github.com/niess/python-appimage/releases/download/python3.12
PYTHON_FILE_x86_64=python3.12.15-cp312-cp312-manylinux2014_x86_64.AppImage
PYTHON_SHA256_x86_64=a6a9bf619a3e21c5623be144d8ac4e458e1a5b5c133b1cc99b142d6e71b82c76
PYTHON_FILE_aarch64=python3.12.15-cp312-cp312-manylinux2014_aarch64.AppImage
PYTHON_SHA256_aarch64=d840bd3a10adf0f6915786fda714662fcf407defb72c06e4cfe7686b9839808f
TOOL_RELEASE=https://github.com/AppImage/appimagetool/releases/download/1.9.1
TOOL_SHA256_x86_64=ed4ce84f0d9caff66f50bcca6ff6f35aae54ce8135408b3fa33abfc3cb384eb0
TOOL_SHA256_aarch64=f0837e7448a0c1e4e650a93bb3e85802546e60654ef287576f46c71c126a9158
RUNTIME_RELEASE=https://github.com/AppImage/type2-runtime/releases/download/20251108
RUNTIME_SHA256_x86_64=2fca8b443c92510f1483a883f60061ad09b46b978b2631c807cd873a47ec260d
RUNTIME_SHA256_aarch64=00cbdfcf917cc6c0ff6d3347d59e0ca1f7f45a6df1a428a0d6d8a78664d87444

case $ARCH in
    x86_64 | aarch64) ;;
    *) echo "appimage/build.sh: no AppImage for $ARCH (x86_64 or aarch64)" >&2; exit 1 ;;
esac
[ "$(uname -m)" = "$ARCH" ] || {
    echo "appimage/build.sh: building $ARCH needs an $ARCH machine (this is $(uname -m))" >&2
    exit 1
}
eval "PYTHON_FILE=\$PYTHON_FILE_$ARCH PYTHON_SHA256=\$PYTHON_SHA256_$ARCH"
eval "TOOL_SHA256=\$TOOL_SHA256_$ARCH RUNTIME_SHA256=\$RUNTIME_SHA256_$ARCH"

WHEEL=$(ls dist/navigator_fm-*-py3-none-any.whl 2>/dev/null | head -1)
[ -n "$WHEEL" ] || { echo "appimage/build.sh: no wheel in dist/ -- run: python3 -m build" >&2; exit 1; }
VERSION=$(basename "$WHEEL" | cut -d- -f2)

# fetch URL FILE SHA256: into the cache once, and only ever used checked.
fetch() {
    mkdir -p "$CACHE"
    if [ ! -f "$CACHE/$2" ]; then
        curl -fsSL -o "$CACHE/$2.part" "$1/$2" || {
            echo "appimage/build.sh: could not download $1/$2 -- has the pinned file been replaced?" >&2
            exit 1
        }
        mv "$CACHE/$2.part" "$CACHE/$2"
    fi
    echo "$3  $CACHE/$2" | sha256sum -c --quiet - || {
        echo "appimage/build.sh: $2 is not the pinned file" >&2
        rm -f "$CACHE/$2"
        exit 1
    }
    chmod +x "$CACHE/$2"
}
fetch "$PYTHON_RELEASE" "$PYTHON_FILE" "$PYTHON_SHA256"
if [ -z "$ONLY_APPDIR" ]; then
    fetch "$TOOL_RELEASE" "appimagetool-$ARCH.AppImage" "$TOOL_SHA256"
    fetch "$RUNTIME_RELEASE" "runtime-$ARCH" "$RUNTIME_SHA256"
fi

# The interpreter's image, unpacked (no FUSE needed) into a fresh AppDir.
rm -rf build/appimage-stage
mkdir -p build/appimage-stage
(cd build/appimage-stage && "$ROOT/$CACHE/$PYTHON_FILE" --appimage-extract > /dev/null)
if [ -n "$ONLY_APPDIR" ]; then
    cp -a build/appimage-stage/squashfs-root/. "$APPDIR/"
    rm -rf build/appimage-stage/squashfs-root
else
    mv build/appimage-stage/squashfs-root "$APPDIR"
fi
PY="$APPDIR/opt/python3.12/bin/python3.12"
SITE=$("$PY" -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')

# Navigator, staged and checked by the same script as the .deb, the .rpm and nav.pyz.
PYTHON="$PY" sh packaging/stage.sh "$APPDIR/usr/lib/navigator-fm" "$WHEEL"

# The extras' requirements, read from pyproject.toml rather than repeated here.
extras=$("$PY" -c 'import tomllib
extras = tomllib.load(open("pyproject.toml", "rb"))["project"]["optional-dependencies"]
print(" ".join(r for name in ("sftp", "keyring", "images") for r in extras[name]))')
# shellcheck disable=SC2086 -- one requirement a word
"$PY" -m pip install --quiet --disable-pip-version-check --no-compile --no-warn-script-location --only-binary :all: \
    --constraint packaging/constraints.txt $extras

# What the image does not need: python-appimage's own launcher, pip and its
# build tools (no one installs into a read-only image), the sitecustomize that
# patches pip's scripts, Tcl/Tk (no tkinter here), caches, the test suites.
rm -rf "$APPDIR/AppRun" "$APPDIR"/python*.desktop "$APPDIR/python.png" "$APPDIR/usr/share/tcltk" \
    "$SITE/sitecustomize.py" "$SITE"/pip "$SITE"/pip-* "$SITE"/build "$SITE"/build-* \
    "$SITE"/pyproject_hooks "$SITE"/pyproject_hooks-* "$APPDIR/opt/python3.12/lib/python3.12/ensurepip" \
    "$APPDIR/opt/python3.12/lib/python3.12/test" "$APPDIR/opt/python3.12/lib/python3.12/idlelib" \
    "$APPDIR/opt/python3.12/lib/python3.12/tkinter" "$APPDIR/opt/python3.12/lib/python3.12/turtledemo"
rm -f "$APPDIR"/usr/bin/pip* "$APPDIR"/opt/python3.12/bin/pip*
# python-appimage's own desktop entry, AppStream file and icon: they describe
# Python, and a desktop or snapcraft that reads usr/share would take them for
# Navigator's (snapcraft did, pointing the snap's icon at python.png).
rm -f "$APPDIR"/usr/share/applications/python*.desktop "$APPDIR"/usr/share/metainfo/python*.appdata.xml \
    "$APPDIR"/usr/share/icons/hicolor/256x256/apps/python.png
rmdir -p "$APPDIR/usr/share/icons/hicolor/256x256/apps" 2>/dev/null || true
find "$APPDIR" -name '__pycache__' -type d -prune -exec rm -rf {} +

# The launcher, and what a desktop and AppImage tooling read.
install -m 755 packaging/appimage/AppRun "$APPDIR/AppRun"
install -Dm644 packaging/share/applications/org.navigatorfm.Navigator.desktop -t "$APPDIR/usr/share/applications"
install -Dm644 packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml -t "$APPDIR/usr/share/metainfo"
install -Dm644 packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg \
    -t "$APPDIR/usr/share/icons/hicolor/scalable/apps"
install -Dm644 packaging/share/man/nav.1 -t "$APPDIR/usr/share/man/man1"
cp packaging/share/applications/org.navigatorfm.Navigator.desktop "$APPDIR/"
cp packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg "$APPDIR/"
ln -sf org.navigatorfm.Navigator.svg "$APPDIR/.DirIcon"

# What the tree now has to answer before it is packed: the interpreter finds
# every extra, and Navigator starts from it outside the checkout.
"$PY" -I -c 'import paramiko, keyring, PIL.Image' || {
    echo "appimage/build.sh: an extra does not import in the image" >&2
    exit 1
}
# python-appimage's directories are 0700.  In an AppImage that goes unseen --
# the mount shows them as the user's own -- but a snap's files are root's, and
# a user could not reach the interpreter (exec: Permission denied).  Everyone
# reads, nobody but the owner writes, whatever the umask; then asked, in case
# a later step undoes it.
chmod -R u+rwX,go+rX,go-w "$APPDIR"
closed=$(find "$APPDIR" \( -type d ! -perm -o=rx \) -o \( ! -type l ! -perm -o=r \) | head -5)
if [ -n "$closed" ]; then
    echo "appimage/build.sh: not readable by everyone (a snap's users could not run it):" >&2
    echo "$closed" >&2
    exit 1
fi

if [ -n "$ONLY_APPDIR" ]; then
    echo "appimage/build.sh: the tree is in $APPDIR ($(du -sh "$APPDIR" | cut -f1))"
    exit 0
fi

mkdir -p "$OUT"
IMAGE=$OUT/Navigator-$ARCH.AppImage
rm -f "$IMAGE" "$IMAGE.zsync"
# appimagetool is itself an AppImage: --appimage-extract-and-run spares the
# build machine FUSE.  The .zsync is written beside the image, in the
# directory appimagetool is run from.
(
    cd "$OUT"
    ARCH=$ARCH "$ROOT/$CACHE/appimagetool-$ARCH.AppImage" --appimage-extract-and-run --no-appstream \
        --runtime-file "$ROOT/$CACHE/runtime-$ARCH" \
        --updateinformation "gh-releases-zsync|yogsagot|navigator|latest|Navigator-$ARCH.AppImage.zsync" \
        "$ROOT/$APPDIR" "$(basename "$IMAGE")" > /dev/null
)

# Run it as a user would, from elsewhere -- extracted, as a machine without
# FUSE does -- and it must answer as the AppImage, not as some other copy.
CHECK=$(mktemp -d)
trap 'rm -rf "$CHECK"' EXIT
FULL=$(cd "$OUT" && pwd)/$(basename "$IMAGE")
version=$(cd "$CHECK" && TMPDIR="$CHECK" "$FULL" --appimage-extract-and-run --version) || {
    echo "appimage/build.sh: the AppImage does not start" >&2
    exit 1
}
case $version in
    "nav $VERSION from "*", AppImage $FULL)") ;;
    *) echo "appimage/build.sh: the AppImage answers '$version'" >&2; exit 1 ;;
esac
themes=$(cd "$CHECK" && TMPDIR="$CHECK" "$FULL" --appimage-extract-and-run --list-themes)
echo "$themes" | grep -qx default || { echo "appimage/build.sh: no themes from the AppImage" >&2; exit 1; }

echo "appimage/build.sh: $IMAGE ($(du -h "$IMAGE" | cut -f1)); $version"
