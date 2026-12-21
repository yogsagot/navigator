#!/bin/bash
# Publish the Gentoo overlay for a release: write it with update.sh and make
# it the whole content of the overlay's own repository (OVERLAY_URL), whose
# root is the overlay -- what `eselect repository add' and Portage's git sync
# need.  release.yml's gentoo job runs it with the tag's version.
#
#   packaging/gentoo/publish.sh VERSION [TARBALL]
#
# The overlay is not GURU: Gentoo's AI policy, which binds GURU, forbids
# contributing content made with AI tools, and these ebuilds were.  So it is
# Navigator's own, published from here.
#
# Only the release's ebuild is kept beside the live one: the repository is
# replaced by update.sh's tree each time (its history keeps the old ones).
# OVERLAY_URL may be a local path (the tests push into a bare repository).
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
VERSION=${1:?publish.sh: name the version, e.g. 0.1.0}
TARBALL=${2:-}
OVERLAY_URL=${OVERLAY_URL:-git@github.com:yogsagot/navigator-overlay.git}
BRANCH=${OVERLAY_BRANCH:-master}

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
OUT=$work/overlay "$ROOT/packaging/gentoo/update.sh" "$VERSION" ${TARBALL:+"$TARBALL"}

# An empty repository (the first release) clones with a warning and no branch.
git clone --quiet --depth 1 "$OVERLAY_URL" "$work/clone" 2>/dev/null \
    || git clone --quiet "$OVERLAY_URL" "$work/clone"
find "$work/clone" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r "$work/overlay/." "$work/clone/"
cp "$ROOT/packaging/gentoo/overlay-README.md" "$work/clone/README.md"

cd "$work/clone"
git add -A
if git diff --cached --quiet; then
    echo "publish.sh: the overlay already holds navigator-fm-$VERSION"
    exit 0
fi
GIT_AUTHOR_NAME=${GIT_AUTHOR_NAME:-Navigator release} \
GIT_AUTHOR_EMAIL=${GIT_AUTHOR_EMAIL:-noreply@navigatorfm.org} \
GIT_COMMITTER_NAME=${GIT_COMMITTER_NAME:-Navigator release} \
GIT_COMMITTER_EMAIL=${GIT_COMMITTER_EMAIL:-noreply@navigatorfm.org} \
    git commit --quiet -m "app-misc/navigator-fm: $VERSION"
git push --quiet origin "HEAD:refs/heads/$BRANCH"
echo "publish.sh: pushed navigator-fm-$VERSION to $OVERLAY_URL ($BRANCH)"
