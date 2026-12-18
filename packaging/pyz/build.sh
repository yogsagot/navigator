#!/bin/sh
# Build nav.pyz: Navigator and its dependencies in one file, run by any
# Python 3.12 or later on Linux (and wherever else Navigator runs).
#
#   packaging/pyz/build.sh [OUTPUT_DIR]
#
# Needs a wheel in dist/ (`python -m build`) and shiv (`pip install shiv`) in
# PYTHON.  Writes OUTPUT_DIR/nav.pyz (default build/pyz/), gitignored.
#
# The tree inside is packaging/stage.sh's, the one the .deb and .rpm carry:
# pure Python, checked whole, so the one file serves every machine.  shiv,
# not a plain zipapp, because it unpacks the tree on first run (to
# ~/.shiv/nav.pyz_<hash>, or $SHIV_ROOT), and Navigator reads its assets as
# files on a disk.  What shiv does at run time also suits a file manager
# started in any directory:
#
# - sys.path[0] is the archive, not the current directory, so a pyte.py lying
#   there shadows nothing -- what the .deb's launcher needs -P for;
# - the unpacked site-packages goes before the system's and the user's, so a
#   stale pip install of a dependency cannot be picked up instead;
# - nothing is put in the environment (no --extend-pythonpath), so the
#   console's children see none of it.
#
# The entry point is the console script's, navigator.__main__:main, as a pip
# install runs it.  --reproducible fixes the timestamps, so one wheel always
# gives the same file and the same cache directory.
set -eu

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"

OUT=${1:-build/pyz}
PYTHON=${PYTHON:-python3}
STAGE=build/pyz-stage/site-packages

WHEEL=$(ls dist/navigator_fm-*-py3-none-any.whl 2>/dev/null | head -1)
[ -n "$WHEEL" ] || { echo "pyz/build.sh: no wheel in dist/ -- run: $PYTHON -m build" >&2; exit 1; }
"$PYTHON" -m shiv --version > /dev/null 2>&1 || {
    echo "pyz/build.sh: shiv is missing -- install it with: $PYTHON -m pip install shiv" >&2
    exit 1
}

echo "pyz/build.sh: $WHEEL"
PYTHON="$PYTHON" sh packaging/stage.sh "$STAGE" "$WHEEL"

mkdir -p "$OUT"
"$PYTHON" -m shiv --site-packages "$STAGE" \
    --entry-point navigator.__main__:main \
    --python "/usr/bin/env python3" \
    --preamble packaging/pyz/preamble.py \
    --reproducible --compressed \
    --output-file "$OUT/nav.pyz"

# Run it as a user would: from another directory, unpacking into a cache of
# its own, and the copy that answers must be the unpacked one.
CHECK=$(mktemp -d)
trap 'rm -rf "$CHECK"' EXIT
PYZ=$(cd "$OUT" && pwd)/nav.pyz
version=$(cd "$CHECK" && SHIV_ROOT="$CHECK/cache" "$PYTHON" "$PYZ" --version) || {
    echo "pyz/build.sh: nav.pyz does not start" >&2
    exit 1
}
case $version in
    *"from $CHECK/cache/"*) ;;
    *) echo "pyz/build.sh: nav.pyz ran another copy: $version" >&2; exit 1 ;;
esac
(cd "$CHECK" && SHIV_ROOT="$CHECK/cache" "$PYTHON" "$PYZ" --list-themes) | grep -qx default || {
    echo "pyz/build.sh: nav.pyz lists no themes" >&2
    exit 1
}

echo "pyz/build.sh: $version"
ls -l "$OUT/nav.pyz"
