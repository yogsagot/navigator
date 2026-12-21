#!/bin/bash
# Write the Gentoo overlay for a release: build/gentoo/, packaging/gentoo/repo/
# with app-misc/navigator-fm/navigator-fm-VERSION.ebuild beside the live one
# and its Manifest -- what publish.sh pushes to the overlay's repository.
#
#   packaging/gentoo/update.sh VERSION [TARBALL]
#
# VERSION is the release's (the tag is vVERSION).  The tag's tarball is
# downloaded from GitHub and its size, BLAKE2B and SHA512 written as the
# Manifest's DIST line (no Portage needed), unless TARBALL names a local copy
# (a test build, packaging/gentoo/local-build.sh's).
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
VERSION=${1:?update.sh: name the version, e.g. 0.1.0}
TARBALL=${2:-}
OUT=${OUT:-$ROOT/build/gentoo}
PYTHON=${PYTHON:-python3}

# A PEP 440 pre-release or dev version is spelt differently in Gentoo
# (0.1.0_alpha1, 0.1.0_pre5); none has been released, so none is mapped yet.
if ! [[ $VERSION =~ ^[0-9]+(\.[0-9]+)*$ ]]; then
    echo "update.sh: $VERSION is not a plain release version; map it to Gentoo's spelling first" >&2
    exit 1
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "$TARBALL" ]; then
    TARBALL=$work/source.tar.gz
    curl -fsSL -o "$TARBALL" "https://github.com/yogsagot/navigator/archive/refs/tags/v$VERSION.tar.gz"
fi
# head stops reading after one line; tar's SIGPIPE then is expected, not a failure.
top=$( (tar -tzf "$TARBALL" || true) | head -1 | cut -d/ -f1)
[ "$top" = "navigator-$VERSION" ] || { echo "update.sh: the tarball holds $top, not navigator-$VERSION" >&2; exit 1; }

rm -rf "$OUT"
cp -r "$ROOT/packaging/gentoo/repo" "$OUT"
package=$OUT/app-misc/navigator-fm
cp "$package/navigator-fm-9999.ebuild" "$package/navigator-fm-$VERSION.ebuild"
"$PYTHON" -I - "$TARBALL" "navigator-fm-$VERSION.gh.tar.gz" > "$package/Manifest" <<'EOF'
import hashlib, sys
path, name = sys.argv[1:]
data = open(path, "rb").read()
print(f"DIST {name} {len(data)} BLAKE2B {hashlib.blake2b(data).hexdigest()} SHA512 {hashlib.sha512(data).hexdigest()}")
EOF

echo "update.sh: $OUT with navigator-fm-$VERSION ($(cut -d' ' -f3 "$package/Manifest") bytes)"
