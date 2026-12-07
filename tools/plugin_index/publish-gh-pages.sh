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
#   2. builds the index into plugins/ alone, reusing the releases the
#      published one already has (--previous),
#   3. signs plugins/index.json when GPG_KEY_ID is set (the release's subkey,
#      imported by the workflow),
#   4. refuses if any file outside plugins/ went missing or changed,
#   5. commits the tree as one parentless commit, as the release does, and
#   6. pushes it only if gh-pages is still the commit step 1 read
#      (--force-with-lease): a release or a site publish that landed meanwhile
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

others() {
    (cd "$SITE" && find . -type f -not -path './plugins/*' | sed 's|^\./||' | sort | while read -r file; do
        printf '%s  %s\n' "$(sha256sum < "$file" | cut -d' ' -f1)" "$file"
    done) || true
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
others > "$WORK/before"
echo "$(wc -l < "$WORK/before") file(s) on gh-pages are not the index's, kept as they are"

# 2. The index, built afresh beside the published one it reuses.
previous=""
if [ -f "$SITE/plugins/index.json" ]; then
    cp "$SITE/plugins/index.json" "$WORK/previous.json"
    previous="--previous $WORK/previous.json"
fi
rm -rf "${SITE:?}/plugins"
# shellcheck disable=SC2086 -- $previous is empty or two words
"$PYTHON" tools/plugin_index/build_index.py --entries "$ENTRIES" --out "$SITE/plugins" --sign "" $previous
cat "$SITE/plugins/report.txt"

# 3. Signed with the release's subkey, when the workflow imported it.
if [ -n "${GPG_KEY_ID:-}" ]; then
    gpg --batch --yes --armor --detach-sign --local-user "$GPG_KEY_ID" \
        --output "$SITE/plugins/index.json.asc" "$SITE/plugins/index.json"
    echo "signed with $GPG_KEY_ID"
else
    echo "GPG_KEY_ID is not set: the index is published unsigned"
fi

# 4. Everything that is not the index exactly as it was.
others > "$WORK/after"
if ! cmp -s "$WORK/before" "$WORK/after"; then
    echo "error: files outside plugins/ changed; nothing is published:" >&2
    diff "$WORK/before" "$WORK/after" >&2 || true
    exit 1
fi

# 5. One parentless commit of the whole tree.
export GIT_INDEX_FILE="$WORK/publish.index"
git --git-dir="$GIT_DIR" --work-tree="$SITE" add -A -- "$SITE"
tree=$(git --git-dir="$GIT_DIR" write-tree)
commit=$(git --git-dir="$GIT_DIR" \
    -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit-tree "$tree" -m "Plugin index from $(git rev-parse --short HEAD)")

# 6. Only over the commit read in step 1 (an empty lease: only if none exists yet).
git --git-dir="$GIT_DIR" push --force-with-lease="refs/heads/gh-pages:$live" "$REMOTE" "$commit:refs/heads/gh-pages"
echo "published the plugin index as $commit"
