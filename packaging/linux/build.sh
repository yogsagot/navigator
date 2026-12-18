#!/bin/sh
# Build the .deb and the .rpm.
#
#   packaging/linux/build.sh [OUTPUT_DIR]
#
# Needs a wheel in dist/ (run `python -m build` first) and nfpm on PATH or in
# NFPM.  Everything it writes lives under build/, which is gitignored.
#
# The private directory /usr/lib/navigator-fm is staged and checked by
# packaging/stage.sh, which nav.pyz is built from as well.
set -eu

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"

OUT=${1:-build/pkg}
LIB=build/root/usr/lib/navigator-fm
NFPM=${NFPM:-nfpm}
PYTHON=${PYTHON:-python3}

WHEEL=$(ls dist/navigator_fm-*-py3-none-any.whl 2>/dev/null | head -1)
[ -n "$WHEEL" ] || { echo "build.sh: no wheel in dist/ -- run: $PYTHON -m build" >&2; exit 1; }

# The version the wheel actually carries, not one typed here twice.
PEP440=$(echo "$WHEEL" | sed 's|.*/navigator_fm-||; s|-py3-none-any.whl||')
# native_version.py imports `packaging' -- the PyPI distribution that parses
# PEP 440, not this repository's directory of the same name.  Named here
# because a bare runner has no reason to carry it while every development venv
# does, so the traceback lands a long way from the cause.
"$PYTHON" -c 'import packaging.version' 2> /dev/null || {
    echo "build.sh: the 'packaging' distribution is missing -- native_version.py" >&2
    echo "          needs it to map PEP 440 onto the Debian and RPM spellings." >&2
    echo "          Install it with: $PYTHON -m pip install packaging" >&2
    exit 1
}
NAV_VERSION=$("$PYTHON" packaging/linux/native_version.py "$PEP440")
NAV_RELEASE=${NAV_RELEASE:-1}
export NAV_VERSION NAV_RELEASE

echo "build.sh: $WHEEL"
echo "build.sh: $PEP440 -> $NAV_VERSION-$NAV_RELEASE"

rm -rf build/root "$OUT"
mkdir -p "$LIB" build/root/usr/bin "$OUT"

PYTHON="$PYTHON" sh packaging/stage.sh "$LIB" "$WHEEL"

install -m 0755 packaging/linux/nav.sh build/root/usr/bin/nav

# The desktop's view of it: the entry menus and software centres list
# (Terminal=true, so they open it in a terminal), its AppStream description,
# its icon, and `man nav'.  The page is written by tools/manpage.py and
# committed; it is compressed here, -n so the build stays reproducible.
SHARE=build/root/usr/share
install -D -m 0644 packaging/share/applications/org.navigatorfm.Navigator.desktop \
    "$SHARE/applications/org.navigatorfm.Navigator.desktop"
install -D -m 0644 packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml \
    "$SHARE/metainfo/org.navigatorfm.Navigator.metainfo.xml"
install -D -m 0644 packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg \
    "$SHARE/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg"
mkdir -p "$SHARE/man/man1"
gzip -9n < packaging/share/man/nav.1 > "$SHARE/man/man1/nav.1.gz"

# --- the packages ----------------------------------------------------------
for format in deb rpm; do
    "$NFPM" package -f packaging/linux/nfpm.yaml -p "$format" -t "$OUT"
done

ls -l "$OUT"
