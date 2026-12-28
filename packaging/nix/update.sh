#!/bin/bash
# Write nixpkgs' navigator-fm for a release: build/nix/package.nix, ready to
# go into nixpkgs as pkgs/by-name/na/navigator-fm/package.nix.
#
#   packaging/nix/update.sh VERSION [TARBALL]
#
# VERSION is the release's (the tag is vVERSION).  The tag's tarball is
# downloaded from GitHub and hashed as fetchFromGitHub hashes it (nar_hash.py,
# so no Nix is needed), unless TARBALL names a local copy (a test build).
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
VERSION=${1:?update.sh: name the version, e.g. 0.1.0}
TARBALL=${2:-}
OUT=${OUT:-$ROOT/build/nix}
PYTHON=${PYTHON:-python3}

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "$TARBALL" ]; then
    TARBALL=$work/source.tar.gz
    curl -fsSL -o "$TARBALL" "https://github.com/yogsagot/navigator/archive/refs/tags/v$VERSION.tar.gz"
fi
# head stops reading after one line; tar's SIGPIPE then is expected, not a failure.
top=$( (tar -tzf "$TARBALL" || true) | head -1 | cut -d/ -f1)
[ "$top" = "navigator-$VERSION" ] || { echo "update.sh: the tarball holds $top, not navigator-$VERSION" >&2; exit 1; }
hash=$("$PYTHON" -I "$ROOT/packaging/nix/nar_hash.py" "$TARBALL")

mkdir -p "$OUT"
# The template's first paragraph is about this repository, and its empty
# maintainers keep default.nix evaluating against a nixpkgs without
# lib.maintainers.yogsagot; the nixpkgs copy drops the one and names the maintainer.
sed -e '1,/^#$/d' \
    -e "s|^  version = \".*\";|  version = \"$VERSION\";|" \
    -e "s|hash = lib.fakeHash;|hash = \"$hash\";|" \
    -e "s|^    maintainers = \[ \];|    maintainers = with lib.maintainers; [ yogsagot ];|" \
    "$ROOT/packaging/nix/package.nix" > "$OUT/package.nix"
grep -qF "version = \"$VERSION\";" "$OUT/package.nix" || { echo "update.sh: the version was not written" >&2; exit 1; }
grep -qF "[ yogsagot ];" "$OUT/package.nix" || { echo "update.sh: the maintainer was not written" >&2; exit 1; }
if grep -q "fakeHash" "$OUT/package.nix"; then
    echo "update.sh: the hash is still a placeholder" >&2
    exit 1
fi

echo "update.sh: $OUT/package.nix for $VERSION ($hash)"
