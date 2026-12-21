#!/bin/sh
# Build the source RPM of one of this directory's specs, as COPR's
# "make_srpm" method asks (.copr/Makefile): in a clone of this repository,
# with the network, into OUTDIR.
#
#   packaging/copr/srpm.sh SPEC OUTDIR
#
# navigator-fm.spec is built from the commit checked out: its Version is read
# from navigator/__init__.py (the one place it is written), its Release is 1
# when the commit is that version's release tag and 0.TIMESTAMP.gitHASH otherwise --
# below the release, so a build of master never shadows it -- and Source0 is
# `git archive' of the commit.  The other specs name their PyPI sdists, which
# spectool downloads.  NAV_SRPM_PREPARE_ONLY=1 stops before rpmbuild, leaving
# the spec and sources in OUTDIR (a test without rpmbuild).
set -eu

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
SPEC=${1:?srpm.sh: name the spec}
OUT=${2:?srpm.sh: name the output directory}
case $SPEC in /*) ;; *) SPEC=$PWD/$SPEC ;; esac
case $OUT in /*) ;; *) OUT=$PWD/$OUT ;; esac
mkdir -p "$OUT"

# COPR's make_srpm chroot is a bare Fedora, run as root: it brings what it
# needs.  Nowhere else is anything installed.  Each tool is looked for on its
# own: that chroot has rpmbuild but not spectool (rpmdevtools), and asking
# only after rpmbuild left the first COPR build without it.
if [ "${NAV_SRPM_PREPARE_ONLY:-}" != 1 ]; then
    missing=
    command -v rpmbuild > /dev/null || missing="$missing rpm-build"
    command -v spectool > /dev/null || missing="$missing rpmdevtools"
    command -v git > /dev/null || missing="$missing git"
    if [ -n "$missing" ]; then
        if [ "$(id -u)" = 0 ] && command -v dnf > /dev/null; then
            # shellcheck disable=SC2086
            dnf -y install $missing
        else
            echo "srpm.sh: missing$missing (Fedora: dnf install$missing)" >&2
            exit 1
        fi
    fi
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
name=$(basename "$SPEC")

case $name in
navigator-fm.spec)
    version=$(sed -n 's/^__version__ = "\(.*\)"$/\1/p' "$ROOT/navigator/__init__.py")
    [ -n "$version" ] || { echo "srpm.sh: no __version__ in navigator/__init__.py" >&2; exit 1; }
    cd "$ROOT"
    head=$(git rev-parse HEAD)
    tagged=
    if [ "$(git describe --tags --exact-match HEAD 2> /dev/null || true)" = "v$version" ]; then
        tagged=1
    elif [ "$(git rev-parse --is-shallow-repository)" = true ]; then
        # COPR clones shallow (500 commits), and the tag may not come
        # along: ask the remote what vVERSION points at (^{} is the commit an
        # annotated tag names).
        if git ls-remote origin "refs/tags/v$version" "refs/tags/v$version^{}" | grep -q "^$head"; then
            tagged=1
        fi
    fi
    if [ -n "$tagged" ]; then
        release=1
    else
        # The commit's own time, not a count of commits: a shallow clone
        # counts only as deep as it is (COPR's said 500 every time, leaving
        # snapshots to sort by their hashes).
        stamp=$(TZ=UTC0 git log -1 --format=%cd --date=format-local:%Y%m%d%H%M%S HEAD)
        release="0.$stamp.git$(git rev-parse --short=12 HEAD)"
    fi
    git archive --format=tar.gz --prefix="navigator-$version/" -o "$work/navigator-$version.tar.gz" HEAD
    sed -e "s/^Version:.*/Version:        $version/" \
        -e "s/^Release:.*/Release:        $release%{?dist}/" \
        "$SPEC" > "$work/$name"
    echo "srpm.sh: navigator-fm $version-$release from $(git rev-parse --short=12 HEAD)"
    ;;
*)
    cp "$SPEC" "$work/$name"
    if [ "${NAV_SRPM_PREPARE_ONLY:-}" != 1 ]; then
        spectool --get-files --directory "$work" "$work/$name"
    fi
    ;;
esac

if [ "${NAV_SRPM_PREPARE_ONLY:-}" = 1 ]; then
    cp "$work"/* "$OUT/"
    exit 0
fi
rpmbuild -bs --define "_sourcedir $work" --define "_srcrpmdir $OUT" "$work/$name"
