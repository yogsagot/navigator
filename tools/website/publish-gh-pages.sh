#!/bin/sh
# Publish the website on gh-pages without a release (.github/workflows/site.yml;
# the navigator-website skill).
#
#     tools/website/publish-gh-pages.sh [REMOTE] [BASE_URL]
#
# Run from the repository's root.  gh-pages also carries the apt and dnf
# repositories, which only a release writes, so this:
#
#   1. restores the published tree as it is (deb/, rpm/, the keys, everything),
#   2. replaces only the website's own names in it with a fresh build,
#   3. refuses if any file that is not the website's went missing,
#   4. commits the tree as one parentless commit, as the release does, and
#   5. pushes it only if gh-pages is still the commit step 1 read
#      (--force-with-lease): a release or a plugin index that published
#      meanwhile wins, and this run fails without having changed anything --
#      with status 75 when that is why, so the workflow runs it again over
#      what landed.
#
# Nothing touches the checkout's own index or working tree: the published tree
# lives in $WORK (a temporary directory), with an index of its own.
set -eu

REMOTE=${1:-origin}
BASE_URL=${2:-https://navigatorfm.org/}
PYTHON=${PYTHON:-python}
GIT_DIR=$(git rev-parse --absolute-git-dir)
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
SITE="$WORK/site"
mkdir "$SITE"

# What the website writes at the top of the tree (build.py --own-names: the
# language directories among them, so a new language is the website's too), and
# .nojekyll, which both this and the release write; everything else on gh-pages
# belongs to the repositories.
NAMES=$("$PYTHON" tools/website/build.py --own-names)
OWN="^($(printf '%s\n' $NAMES .nojekyll | sed 's/\./\\./g' | paste -sd '|' -))(/|\$)"

others() {
    (cd "$SITE" && find . -type f | sed 's|^\./||' | grep -Ev "$OWN" | sort) || true
}

# 1. The published tree, and the commit it is.
live=$(git ls-remote "$REMOTE" refs/heads/gh-pages | cut -f1)
if [ -n "$live" ]; then
    git fetch --quiet --depth 1 "$REMOTE" "$live"
    GIT_INDEX_FILE="$WORK/restore.index" git --git-dir="$GIT_DIR" --work-tree="$SITE" checkout "$live" -- .
    echo "gh-pages is $live"
else
    echo "gh-pages does not exist yet: publishing the website alone"
fi
others > "$WORK/before"
echo "$(wc -l < "$WORK/before") file(s) on gh-pages are the repositories', kept as they are"

# 2. The website's names, built afresh.
for name in $NAMES; do
    rm -rf "${SITE:?}/$name"
done
"$PYTHON" tools/website/build.py --out "$WORK/build" --base-url "$BASE_URL"
cp -R "$WORK/build/." "$SITE/"
touch "$SITE/.nojekyll"

# 3. Nothing of the repositories' was lost.
others > "$WORK/after"
if ! cmp -s "$WORK/before" "$WORK/after"; then
    echo "error: the files that are not the website's changed; refusing to publish:" >&2
    diff "$WORK/before" "$WORK/after" >&2 || true
    exit 1
fi

# 4. One commit, no parent.
export GIT_INDEX_FILE="$WORK/publish.index"
git --git-dir="$GIT_DIR" --work-tree="$SITE" add -A -- "$SITE"
tree=$(git --git-dir="$GIT_DIR" write-tree)
commit=$(git --git-dir="$GIT_DIR" \
    -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit-tree "$tree" -m "Website from $(git rev-parse --short HEAD)")

# 5. Only over the commit read in step 1 (an empty lease: only if none exists yet).
if ! git --git-dir="$GIT_DIR" push --force-with-lease="refs/heads/gh-pages:$live" "$REMOTE" "$commit:refs/heads/gh-pages"; then
    # Refused: gh-pages moved since step 1 (another publish landed), or the push failed for another reason.
    # 75 (EX_TEMPFAIL) says the first, which the workflow answers by running this again over the new gh-pages.
    if [ "$(git ls-remote "$REMOTE" refs/heads/gh-pages | cut -f1)" != "$live" ]; then
        echo "gh-pages moved while this ran: nothing published; run again to publish over it" >&2
        exit 75
    fi
    exit 1
fi
echo "published $commit"
