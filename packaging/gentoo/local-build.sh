#!/bin/bash
# Build and install the overlay's navigator-fm from this checkout, as the
# overlay's users would: on Gentoo (or a gentoo/stage3 container), run as root -- the
# CI's packages workflow does.
#
#   packaging/gentoo/local-build.sh [OVERLAY_DIR]
#
# The Gentoo tree is fetched first if there is none (emerge-webrsync).  This
# checkout stands in for the tag's tarball: packed (git archive, or tar where
# the checkout has no .git, as a CI container's has not), written into the
# overlay by update.sh under this checkout's version and put in DISTDIR under
# the name its SRC_URI gives it, so emerge downloads nothing for it -- but does
# check it against the Manifest.  python-bidi and arabic-reshaper come from
# PyPI, against the Manifests committed beside them.  The three are emerged
# with FEATURES=test (their tests run), everything else from Gentoo's binary
# packages where there are some.  Last, the installed `nav' is run from /.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
OUT=${1:-/var/db/repos/navigator-fm}
case $OUT in /*) ;; *) OUT=$PWD/$OUT ;; esac
VERSION=$(sed -n 's/^__version__ = "\(.*\)"$/\1/p' "$ROOT/navigator/__init__.py")
[ -n "$VERSION" ] || { echo "local-build.sh: no __version__ in navigator/__init__.py" >&2; exit 1; }
[ "$(id -u)" = 0 ] || { echo "local-build.sh: run as root" >&2; exit 1; }

[ -d /var/db/repos/gentoo/profiles ] || emerge-webrsync --quiet

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tarball=$work/navigator-fm-$VERSION.gh.tar.gz
if git -C "$ROOT" rev-parse --git-dir > /dev/null 2>&1; then
    git -C "$ROOT" archive --format=tar.gz --prefix="navigator-$VERSION/" -o "$tarball" HEAD
else
    tar -C "$ROOT" --exclude=./.git --exclude=./venv --exclude=./build \
        --transform "s,^\.,navigator-$VERSION," -czf "$tarball" .
fi
OUT=$OUT "$ROOT/packaging/gentoo/update.sh" "$VERSION" "$tarball"
cp "$tarball" "$(portageq distdir)/"

mkdir -p /etc/portage/repos.conf /etc/portage/package.accept_keywords /etc/portage/package.env /etc/portage/env
# A stage3 names the main tree nowhere in /etc: Portage falls back to its own
# default, pkgcheck does not ("default repo 'gentoo' is undefined").  The
# Handbook's step.
[ -e /etc/portage/repos.conf/gentoo.conf ] || cp /usr/share/portage/config/repos.conf /etc/portage/repos.conf/gentoo.conf
printf '[navigator-fm]\nlocation = %s\n' "$OUT" > /etc/portage/repos.conf/navigator-fm.conf
printf '*/*::navigator-fm ~amd64\n' > /etc/portage/package.accept_keywords/navigator-fm
printf 'FEATURES="test"\n' > /etc/portage/env/test.conf
printf '%s test.conf\n' app-misc/navigator-fm dev-python/python-bidi dev-python/arabic-reshaper \
    > /etc/portage/package.env/navigator-fm
# The PyPI attestation arabic-reshaper's ebuild names (PYPI_VERIFY_REPO), and
# its Manifest line, checked rather than left unused.
mkdir -p /etc/portage/package.use
printf 'dev-python/arabic-reshaper verify-provenance\n' > /etc/portage/package.use/navigator-fm

emerge --verbose --oneshot --getbinpkg --usepkg-exclude "app-misc/navigator-fm dev-python/python-bidi dev-python/arabic-reshaper" \
    "=app-misc/navigator-fm-$VERSION::navigator-fm"

# pkgcheck is Gentoo's QA check for ebuilds: its report printed, not a failure.
emerge --quiet --oneshot --getbinpkg dev-util/pkgcheck || true
if command -v pkgcheck > /dev/null; then
    (cd "$OUT" && pkgcheck scan --net) || true
fi

# A missing eclass makes domenu or doicon "command not found": a QA notice,
# not a failure, so the files are looked for.
for file in /usr/share/applications/org.navigatorfm.Navigator.desktop \
            /usr/share/metainfo/org.navigatorfm.Navigator.metainfo.xml \
            /usr/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg \
            /usr/share/man/man1/nav.1*; do
    [ -f "$file" ] || { echo "local-build.sh: $file was not installed" >&2; exit 1; }
done

cd /
nav --version
nav --version | grep -qF "from /usr/lib/python3"
themes=$(nav --list-themes)
grep -qx default <<< "$themes"
echo "local-build.sh: built and installed navigator-fm $VERSION"
