#!/bin/bash
# Build and install the AUR's navigator-fm from this checkout, as an AUR user
# would: on Arch Linux (or an archlinux container) with base-devel, git and
# sudo, run as root -- the CI's packages workflow does.
#
#   packaging/aur/local-build.sh [OUTDIR]
#
# makepkg refuses root, so the work is done as a user `builder' this creates
# (with password-less sudo, for makepkg -s to install dependencies).  The two
# dependencies Arch has only in the AUR, python-bidi and
# python-arabic-reshaper, are built from the AUR first (their own checks
# skipped).  navigator-fm's PKGBUILD is the one update.sh publishes, on a
# `git archive' of HEAD standing in for the tag's tarball under the name its
# source= gives it, so makepkg finds it and downloads nothing.  makepkg runs
# check(); namcap's opinion is printed; then the installed `nav' is run from /.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
OUT=${1:-$ROOT/build/aur-local}
case $OUT in /*) ;; *) OUT=$PWD/$OUT ;; esac
VERSION=$(sed -n 's/^__version__ = "\(.*\)"$/\1/p' "$ROOT/navigator/__init__.py")
[ -n "$VERSION" ] || { echo "local-build.sh: no __version__ in navigator/__init__.py" >&2; exit 1; }

[ "$(id -u)" = 0 ] || { echo "local-build.sh: run as root (it creates the user makepkg runs as)" >&2; exit 1; }
id builder > /dev/null 2>&1 || useradd -m builder
echo 'builder ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/builder
rm -rf "$OUT"
mkdir -p "$OUT"

git -C "$ROOT" archive --format=tar.gz --prefix="navigator-$VERSION/" -o "$OUT/source.tar.gz" HEAD
OUT="$OUT/navigator-fm" "$ROOT/packaging/aur/update.sh" "$VERSION" "$OUT/source.tar.gz"
mv "$OUT/source.tar.gz" "$OUT/navigator-fm/navigator-fm-$VERSION.tar.gz"
chown -R builder: "$OUT"

for name in python-bidi python-arabic-reshaper; do
    sudo -u builder git clone --depth 1 "https://aur.archlinux.org/$name.git" "$OUT/$name"
    (cd "$OUT/$name" && sudo -u builder makepkg --syncdeps --install --noconfirm --nocheck)
done
(cd "$OUT/navigator-fm" && sudo -u builder makepkg --syncdeps --install --noconfirm)

if command -v namcap > /dev/null; then
    namcap "$OUT"/navigator-fm/navigator-fm-*.pkg.tar.* || true
fi

cd /
nav --version
nav --version | grep -qF "from /usr/lib/python3"
themes=$(nav --list-themes)
grep -qx default <<< "$themes"
echo "local-build.sh: built and installed navigator-fm $VERSION"
