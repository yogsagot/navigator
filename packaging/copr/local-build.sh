#!/bin/sh
# Build and install the COPR project's three packages the way COPR does,
# without COPR: on a Fedora machine (or container) with rpm-build,
# rpmdevtools and dnf, run as root -- the CI's packages workflow does.
#
#   packaging/copr/local-build.sh [OUTDIR]
#
# Each spec's source RPM is made by srpm.sh (as COPR's make_srpm method
# does), then rebuilt with rpmbuild.  %pyproject_buildrequires generates
# BuildRequires while building: rpmbuild stops with status 11 and a
# *.buildreqs.nosrc.rpm naming them, which dnf builddep installs before the
# next try -- the loop mock runs for COPR.  python-bidi and
# python-arabic-reshaper come first and are installed, since navigator-fm
# requires them and Fedora has neither.  Last, the installed `nav' is run
# from / .
set -eu

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
OUT=${1:-$ROOT/build/copr}
case $OUT in /*) ;; *) OUT=$PWD/$OUT ;; esac
TOP=$OUT/rpmbuild
rm -rf "$OUT"
mkdir -p "$TOP/SRPMS" "$TOP/RPMS"

for name in python-bidi python-arabic-reshaper navigator-fm; do
    sh "$ROOT/packaging/copr/srpm.sh" "$ROOT/packaging/copr/$name.spec" "$OUT/srpm-$name"
    srpm=$(ls "$OUT/srpm-$name"/*.src.rpm)
    dnf -y builddep "$srpm"
    tries=0
    while :; do
        status=0
        rpmbuild --rebuild --define "_topdir $TOP" "$srpm" || status=$?
        [ "$status" = 0 ] && break
        tries=$((tries + 1))
        nosrc=$(ls -t "$TOP"/SRPMS/*.buildreqs.nosrc.rpm 2> /dev/null | head -1 || true)
        if [ "$status" != 11 ] || [ -z "$nosrc" ] || [ "$tries" -gt 5 ]; then
            echo "local-build.sh: rpmbuild of $name failed (status $status)" >&2
            exit 1
        fi
        dnf -y builddep "$nosrc"
        rm -f "$nosrc"
    done
    # Everything built so far: python-bidi.spec's package is python3-bidi, so
    # the spec's name does not find it; installed ones are skipped.
    dnf -y install "$TOP"/RPMS/noarch/*.noarch.rpm
done

cd /
nav --version
nav --version | grep -qF "from /usr/lib/python3"
themes=$(nav --list-themes)
echo "$themes" | grep -qx default
echo "local-build.sh: built and installed $(ls "$TOP"/RPMS/noarch/ | tr '\n' ' ')"
