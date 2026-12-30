#!/bin/bash
# Publish a release's formula into the tap, github.com/yogsagot/homebrew-navigator.
#
#   packaging/homebrew/publish.sh VERSION
#
# update.py writes build/homebrew/navigator-fm.rb; it becomes the tap's
# Formula/navigator-fm.rb in one commit, `navigator-fm VERSION', nothing when
# the tap already holds it.  TAP_URL may name another repository (a test's);
# the release job gives git a write deploy key on the tap alone
# (HOMEBREW_TAP_KEY).
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
VERSION=${1:?publish.sh: name the version}
TAP_URL=${TAP_URL:-git@github.com:yogsagot/homebrew-navigator.git}
PYTHON=${PYTHON:-python3}
FORMULA=${FORMULA:-}

if [ -z "$FORMULA" ]; then
    "$PYTHON" "$ROOT/packaging/homebrew/update.py" "$VERSION"
    FORMULA=$ROOT/build/homebrew/navigator-fm.rb
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git clone --quiet "$TAP_URL" "$work/tap"
# The tap's branch is master, whatever its remote HEAD names: an empty tap
# (the first release, GitHub's unborn HEAD "main") gets master, which GitHub
# then takes as its default branch.
if git -C "$work/tap" rev-parse --quiet --verify refs/remotes/origin/master > /dev/null; then
    git -C "$work/tap" checkout --quiet -B master origin/master
else
    git -C "$work/tap" symbolic-ref HEAD refs/heads/master
fi
mkdir -p "$work/tap/Formula"
cp "$FORMULA" "$work/tap/Formula/navigator-fm.rb"
cd "$work/tap"
git add Formula/navigator-fm.rb
if git diff --cached --quiet; then
    echo "publish.sh: the tap already has navigator-fm $VERSION"
    exit 0
fi
GIT_AUTHOR_NAME=${GIT_AUTHOR_NAME:-Navigator release} \
GIT_AUTHOR_EMAIL=${GIT_AUTHOR_EMAIL:-noreply@navigatorfm.org} \
GIT_COMMITTER_NAME=${GIT_COMMITTER_NAME:-Navigator release} \
GIT_COMMITTER_EMAIL=${GIT_COMMITTER_EMAIL:-noreply@navigatorfm.org} \
    git commit --quiet -m "navigator-fm $VERSION"
git push --quiet origin master
echo "publish.sh: navigator-fm $VERSION published to $TAP_URL"
