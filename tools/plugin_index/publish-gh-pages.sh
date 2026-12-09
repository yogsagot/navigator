#!/bin/sh
# Build the plugin index and publish it on gh-pages under plugins/
# (.github/workflows/plugin-index.yml; plugin-index/README.md).
#
#     tools/plugin_index/publish-gh-pages.sh [REMOTE]
#
# Run from the repository's root.  gh-pages also carries the website and the
# apt and dnf repositories, which this never touches.  It does what
# tools/website/publish-gh-pages.sh does for the website, with plugins/ as
# its one name:
#
#   1. restores the published tree as it is,
#   2. builds the index into plugins/, reusing the releases the published one
#      already has (--previous), and builds the wheel of each repo: plugin
#      whose version is new into plugins/wheels/ -- a published wheel is
#      never built again, so the sha256 the index pins never changes,
#   3. signs plugins/index.json when GPG_KEY_ID is set (the release's subkey,
#      imported by the workflow),
#   4. refuses if anything that was published went missing or changed, but
#      for plugins/index.json, its signature and report.txt, or if anything new
#      appeared outside plugins/wheels/,
#   5. commits the tree as one parentless commit, as the release does, and
#   6. pushes it only if gh-pages is still the commit step 1 read
#      (--force-with-lease), with status 75 when it moved (the workflow runs this
#      again over it): a release or a site publish that landed meanwhile
#      wins, and this run fails without having changed anything -- the next
#      run tries again.
#
# Nothing touches the checkout's own index or working tree: the published tree
# lives in $WORK (a temporary directory), with an index of its own.
set -eu

REMOTE=${1:-origin}
PYTHON=${PYTHON:-python}
ENTRIES=${ENTRIES:-plugin-index/entries}
GIT_DIR=$(git rev-parse --absolute-git-dir)
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
SITE="$WORK/site"
mkdir "$SITE"

# Every published file but the three the build writes afresh, as "SHA256  NAME"
# lines -- sorted as whole lines, in the C locale, which is the order comm(1)
# needs (sorting the names first, then putting the hashes in front, is not).
kept() {
    (cd "$SITE" && find . -type f | sed 's|^\./||' \
        | grep -Ev '^plugins/(index\.json|index\.json\.asc|report\.txt)$' | while read -r file; do
        printf '%s  %s\n' "$(sha256sum < "$file" | cut -d' ' -f1)" "$file"
    done | LC_ALL=C sort) || true
}

# 1. The published tree, and the commit it is.
live=$(git ls-remote "$REMOTE" refs/heads/gh-pages | cut -f1)
if [ -n "$live" ]; then
    git fetch --quiet --depth 1 "$REMOTE" "$live"
    GIT_INDEX_FILE="$WORK/restore.index" git --git-dir="$GIT_DIR" --work-tree="$SITE" checkout "$live" -- .
    echo "gh-pages is $live"
else
    echo "gh-pages does not exist yet: publishing the plugin index alone"
fi
kept > "$WORK/before"
echo "$(wc -l < "$WORK/before") file(s) on gh-pages are kept as they are"

# 2. The index, built afresh beside the published one it reuses.
previous=""
if [ -f "$SITE/plugins/index.json" ]; then
    cp "$SITE/plugins/index.json" "$WORK/previous.json"
    previous="--previous $WORK/previous.json"
fi
rm -f "$SITE/plugins/index.json" "$SITE/plugins/index.json.asc" "$SITE/plugins/report.txt"
# shellcheck disable=SC2086 -- $previous is empty or two words
"$PYTHON" tools/plugin_index/build_index.py --entries "$ENTRIES" --out "$SITE/plugins" \
    --wheels "$SITE/plugins/wheels" --sign "" $previous
cat "$SITE/plugins/report.txt"

# 3. Signed with the release's subkey, when the workflow imported it.
if [ -n "${GPG_KEY_ID:-}" ]; then
    gpg --batch --yes --armor --detach-sign --local-user "$GPG_KEY_ID" \
        --output "$SITE/plugins/index.json.asc" "$SITE/plugins/index.json"
    echo "signed with $GPG_KEY_ID"
else
    echo "GPG_KEY_ID is not set: the index is published unsigned"
fi

# 4. Everything published before exactly as it was; anything new a wheel.
kept > "$WORK/after"
gone=$(LC_ALL=C comm -23 "$WORK/before" "$WORK/after")
if [ -n "$gone" ]; then
    echo "error: published files changed or went missing; nothing is published:" >&2
    echo "$gone" >&2
    exit 1
fi
stray=$(LC_ALL=C comm -13 "$WORK/before" "$WORK/after" | cut -c67- | grep -Ev '^plugins/wheels/' || true)
if [ -n "$stray" ]; then
    echo "error: new files outside plugins/wheels/; nothing is published:" >&2
    echo "$stray" >&2
    exit 1
fi
added=$(LC_ALL=C comm -13 "$WORK/before" "$WORK/after" | cut -c67-)
[ -n "$added" ] && echo "new: $added"

# 5. One parentless commit of the whole tree.
export GIT_INDEX_FILE="$WORK/publish.index"
git --git-dir="$GIT_DIR" --work-tree="$SITE" add -A -- "$SITE"
tree=$(git --git-dir="$GIT_DIR" write-tree)
commit=$(git --git-dir="$GIT_DIR" \
    -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit-tree "$tree" -m "Plugin index from $(git rev-parse --short HEAD)")

# 6. Only over the commit read in step 1 (an empty lease: only if none exists yet).
if ! git --git-dir="$GIT_DIR" push --force-with-lease="refs/heads/gh-pages:$live" "$REMOTE" "$commit:refs/heads/gh-pages"; then
    # Refused: gh-pages moved since step 1 (another publish landed), or the push failed for another reason.
    # 75 (EX_TEMPFAIL) says the first, which the workflow answers by running this again over the new gh-pages.
    if [ "$(git ls-remote "$REMOTE" refs/heads/gh-pages | cut -f1)" != "$live" ]; then
        echo "gh-pages moved while this ran: nothing published; run again to publish over it" >&2
        exit 75
    fi
    exit 1
fi
echo "published the plugin index as $commit"
