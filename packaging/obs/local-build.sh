#!/bin/bash
# Build and install the openSUSE package from this checkout, as the openSUSE
# Build Service builds it: on Tumbleweed (or an opensuse/tumbleweed
# container) with git, run as root -- the CI's packages workflow does.
#
#   packaging/obs/local-build.sh [OUTDIR]
#
# What OBS's services do (packaging/obs/_service) is done here by hand: the
# spec's Version written (this checkout's, not the latest tag's), the commit
# packed as Source0 by `git archive'.  The spec's BuildRequires are installed
# with zypper, rpmbuild builds and runs %check, the package is installed and
# `nav' run from /.  rpmlint runs as OBS runs it, and fails the same way.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
OUT=${1:-$ROOT/build/obs}
case $OUT in /*) ;; *) OUT=$PWD/$OUT ;; esac
VERSION=$(sed -n 's/^__version__ = "\(.*\)"$/\1/p' "$ROOT/navigator/__init__.py")
[ -n "$VERSION" ] || { echo "local-build.sh: no __version__ in navigator/__init__.py" >&2; exit 1; }
[ "$(id -u)" = 0 ] || { echo "local-build.sh: run as root (it installs the build requirements)" >&2; exit 1; }

# --force-resolution: the container image has busybox's stand-ins (gawk...),
# which conflict with the real tools rpm-build needs; zypper would ask
# whether to replace them, and non-interactive it cancels instead.
zypper --non-interactive install --no-recommends --force-resolution rpm-build rpmlint
rm -rf "$OUT"
mkdir -p "$OUT/SOURCES" "$OUT/SPECS"
spec=$OUT/SPECS/navigator-fm.spec
sed -e "s/^Version:.*/Version:        $VERSION/" "$ROOT/packaging/obs/navigator-fm.spec" > "$spec"
# OBS appends the .changes as %changelog and takes SOURCE_DATE_EPOCH from its
# latest entry; without it rpmlint fails on the .pyc files' mtimes (_service).
cat "$ROOT/packaging/obs/navigator-fm.changes" >> "$spec"
SOURCE_DATE_EPOCH=$(date -d "$(sed -n '2s/ - .*//p' "$ROOT/packaging/obs/navigator-fm.changes")" +%s)
export SOURCE_DATE_EPOCH
git -C "$ROOT" archive --format=tar.gz --prefix="navigator-$VERSION/" \
    -o "$OUT/SOURCES/navigator-$VERSION.tar.gz" HEAD

# "python3-devel >= 3.12" as zypper takes it: python3-devel>=3.12.
mapfile -t requirements < <(rpmspec -q --buildrequires "$spec" | sed 's/ //g')
zypper --non-interactive install --no-recommends --force-resolution "${requirements[@]}"

rpmbuild -ba --define "_topdir $OUT" "$spec"
zypper --non-interactive install --allow-unsigned-rpm "$OUT"/RPMS/noarch/navigator-fm-*.noarch.rpm

# As OBS runs it: a badness over its threshold fails the build there.
rpmlint "$OUT"/RPMS/noarch/*.rpm "$OUT"/SRPMS/*.rpm

cd /
nav --version
nav --version | grep -qF "from /usr/lib/python3"
themes=$(nav --list-themes)
grep -qx default <<< "$themes"
echo "local-build.sh: built and installed $(ls "$OUT"/RPMS/noarch/)"
