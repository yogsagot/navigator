#!/bin/bash
# Write the AUR's navigator-fm for a release: build/aur/PKGBUILD and
# build/aur/.SRCINFO, ready to commit into the AUR's git repository.
#
#   packaging/aur/update.sh VERSION [TARBALL]
#
# VERSION is the release's (the tag is vVERSION).  The tag's tarball is
# downloaded from GitHub and checksummed, unless TARBALL names a local copy
# (a test build).  PKGREL (default 1) sets pkgrel, for a packaging-only fix.
#
# .SRCINFO is written here, by sourcing the PKGBUILD as makepkg does, rather
# than by `makepkg --printsrcinfo', so it can run on a machine without
# pacman -- the release runner.  It covers the fields this PKGBUILD uses.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
VERSION=${1:?update.sh: name the version, e.g. 0.1.0}
TARBALL=${2:-}
PKGREL=${PKGREL:-1}
OUT=${OUT:-$ROOT/build/aur}

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "$TARBALL" ]; then
    TARBALL=$work/source.tar.gz
    curl -fsSL -o "$TARBALL" "https://github.com/yogsagot/navigator/archive/refs/tags/v$VERSION.tar.gz"
fi
# The tarball must be the one this version names: its top directory is what
# build() changes into.
# head stops reading after one line; tar's SIGPIPE then is expected, not a failure.
top=$( (tar -tzf "$TARBALL" || true) | head -1 | cut -d/ -f1)
[ "$top" = "navigator-$VERSION" ] || { echo "update.sh: the tarball holds $top, not navigator-$VERSION" >&2; exit 1; }
# sha256sum is GNU's; macOS has Perl's shasum.
if command -v sha256sum > /dev/null; then
    sum=$(sha256sum "$TARBALL" | cut -d' ' -f1)
else
    sum=$(shasum -a 256 "$TARBALL" | cut -d' ' -f1)
fi

mkdir -p "$OUT"
sed -e "s/^pkgver=.*/pkgver=$VERSION/" \
    -e "s/^pkgrel=.*/pkgrel=$PKGREL/" \
    -e "s/^sha256sums=.*/sha256sums=('$sum')/" \
    "$ROOT/packaging/aur/PKGBUILD" > "$OUT/PKGBUILD"
if grep -q "'SKIP'" "$OUT/PKGBUILD"; then
    echo "update.sh: a checksum is still SKIP" >&2
    exit 1
fi

# .SRCINFO, in makepkg's order of fields.
(
    # shellcheck disable=SC1091
    source "$OUT/PKGBUILD"
    field() {  # NAME VALUE...: one line per value
        local name=$1
        shift
        local value
        for value in "$@"; do
            printf '\t%s = %s\n' "$name" "$value"
        done
    }
    printf 'pkgbase = %s\n' "$pkgname"
    field pkgdesc "$pkgdesc"
    field pkgver "$pkgver"
    field pkgrel "$pkgrel"
    field url "$url"
    field arch "${arch[@]}"
    field license "${license[@]}"
    field checkdepends "${checkdepends[@]}"
    field makedepends "${makedepends[@]}"
    field depends "${depends[@]}"
    field optdepends "${optdepends[@]}"
    field conflicts "${conflicts[@]}"
    field source "${source[@]}"
    field sha256sums "${sha256sums[@]}"
    printf '\npkgname = %s\n' "$pkgname"
) > "$OUT/.SRCINFO"

echo "update.sh: $OUT/PKGBUILD and $OUT/.SRCINFO for $VERSION-$PKGREL ($sum)"
