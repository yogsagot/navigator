#!/bin/sh
# Build the .deb and the .rpm.
#
#   packaging/linux/build.sh [OUTPUT_DIR]
#
# Needs a wheel in dist/ (run `python -m build` first) and nfpm on PATH or in
# NFPM.  Everything it writes lives under build/, which is gitignored.
#
# The staging tree is assembled by pip rather than by copying directories, so
# the files that reach the package are exactly the ones the wheel declares --
# navigator/styles/*.nss included.  Those are found through
# importlib.resources, and a package that drops them yields an application
# that starts and then fails to theme, so the assertions below check for them
# by name rather than trusting the copy.
set -eu

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"

OUT=${1:-build/pkg}
LIB=build/root/usr/lib/navigator-fm
NFPM=${NFPM:-nfpm}
PYTHON=${PYTHON:-python3}

WHEEL=$(ls dist/navigator_fm-*-py3-none-any.whl 2>/dev/null | head -1)
[ -n "$WHEEL" ] || { echo "build.sh: no wheel in dist/ -- run: $PYTHON -m build" >&2; exit 1; }

# The version the wheel actually carries, not one typed here twice.
PEP440=$(echo "$WHEEL" | sed 's|.*/navigator_fm-||; s|-py3-none-any.whl||')
# native_version.py imports `packaging' -- the PyPI distribution that parses
# PEP 440, not this repository's directory of the same name.  Named here
# because a bare runner has no reason to carry it while every development venv
# does, so the traceback lands a long way from the cause.
"$PYTHON" -c 'import packaging.version' 2> /dev/null || {
    echo "build.sh: the 'packaging' distribution is missing -- native_version.py" >&2
    echo "          needs it to map PEP 440 onto the Debian and RPM spellings." >&2
    echo "          Install it with: $PYTHON -m pip install packaging" >&2
    exit 1
}
NAV_VERSION=$("$PYTHON" packaging/linux/native_version.py "$PEP440")
NAV_RELEASE=${NAV_RELEASE:-1}
export NAV_VERSION NAV_RELEASE

echo "build.sh: $WHEEL"
echo "build.sh: $PEP440 -> $NAV_VERSION-$NAV_RELEASE"

rm -rf build/root "$OUT"
mkdir -p "$LIB" build/root/usr/bin "$OUT"

# --no-compile because a .pyc is tagged with the interpreter that wrote it and
# is useless -- worse, confusing -- on any other.  The postinstall generates
# them on the target instead, where they match.
# constraints.txt narrows what pyproject.toml allows to what stays pure
# Python: python-bidi below 0.5 (see there).
"$PYTHON" -m pip install --quiet --no-compile --target "$LIB" \
    --constraint packaging/linux/constraints.txt "$WHEEL"

# pip --target leaves the console-script shims behind; the shim we ship is
# ours, and theirs carry a shebang pointing at whatever built the package.
rm -rf "$LIB/bin"
# wcwidth (pyte's) ships an optional C accelerator in a platform wheel since
# 0.9; without it the module uses its own pure-Python code (HAS_C_EXTENSION,
# `wcwidth/__init__.py'), so it goes and the package stays `arch: all'.  Any
# other compiled module still fails the assertion below.
rm -f "$LIB"/wcwidth/_wcwidth_c*.so "$LIB"/wcwidth/_wcwidth_c.pyi
# PyYAML's platform wheel brings libyaml's loader the same way: `yaml' falls
# back to its own pure-Python reader without it (`__with_libyaml__' False), and
# F3's structured view needs no more.
rm -f "$LIB"/yaml/_yaml*.so
find build/root -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
find build/root -name '*.pyc' -delete

install -m 0755 packaging/linux/nav.sh build/root/usr/bin/nav

# The desktop's view of it: the entry menus and software centres list
# (Terminal=true, so they open it in a terminal), its AppStream description,
# its icon, and `man nav'.  The page is written by tools/manpage.py and
# committed; it is compressed here, -n so the build stays reproducible.
SHARE=build/root/usr/share
install -D -m 0644 packaging/share/applications/org.navigatorfm.Navigator.desktop \
    "$SHARE/applications/org.navigatorfm.Navigator.desktop"
install -D -m 0644 packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml \
    "$SHARE/metainfo/org.navigatorfm.Navigator.metainfo.xml"
install -D -m 0644 packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg \
    "$SHARE/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg"
mkdir -p "$SHARE/man/man1"
gzip -9n < packaging/share/man/nav.1 > "$SHARE/man/man1/nav.1.gz"

# --- the assertions, in the order they would actually fail ----------------
[ -f "$LIB/navigator/__main__.py" ] || { echo "build.sh: no application in the tree" >&2; exit 1; }
[ -f "$LIB/navigator/styles/navigator.nss" ] || { echo "build.sh: the stylesheet is missing" >&2; exit 1; }

# Every theme the checkout has, counted there like the catalogues below: a
# fixed number went stale the day the modern themes joined DN's.
want=$(ls navigator/styles/themes/*.nss 2>/dev/null | wc -l)
themes=$(ls "$LIB"/navigator/styles/themes/*.nss 2>/dev/null | wc -l)
[ "$themes" -eq "$want" ] || { echo "build.sh: expected $want themes, packaged $themes" >&2; exit 1; }

# Every catalogue the checkout has, so a language is never silently English.
for layer in navigator navml; do
    want=$(ls "$layer"/locales/*.toml 2>/dev/null | wc -l)
    got=$(ls "$LIB/$layer"/locales/*.toml 2>/dev/null | wc -l)
    [ "$got" -eq "$want" ] || { echo "build.sh: $layer: expected $want catalogues, packaged $got" >&2; exit 1; }
done

# Help's pages and the pictures its window shows: `docs/', installed as
# `navigator/docs/' by setup.py's package_dir, which nothing else here would
# miss -- without them F1 opens on *There is no help page*.  Every page and
# every .ans the checkout has, and none of the SVGs, which are GitHub's.
for kind in md ans; do
    want=$(find docs -mindepth 2 -name "*.$kind" | wc -l)
    got=$(find "$LIB/navigator/docs" -name "*.$kind" 2>/dev/null | wc -l)
    [ "$got" -eq "$want" ] && [ "$got" -gt 0 ] || {
        echo "build.sh: expected $want help .$kind files, packaged $got -- check setup.py and package-data" >&2
        exit 1
    }
done
if find "$LIB/navigator/docs" -name '*.svg' | grep -q .; then
    echo "build.sh: an SVG is in the packaged help -- package-data takes .md and .ans alone" >&2
    exit 1
fi

# `find', not a glob: a component is a directory, so the generated halves sit
# one level below the widget package.  It also keeps working if one ever sits
# flat again.
components=$(find "$LIB/navml/widgets" -name '*_nml.py' | wc -l)
[ "$components" -gt 0 ] || { echo "build.sh: no components in the tree" >&2; exit 1; }

# A component is up to four files and only two of them are ordinary modules
# that `pip install --target' carries without being told to.  The markup and
# the stubs reach a wheel through [tool.setuptools.package-data], so a
# component whose files are not declared is one that works in a checkout and
# is absent here.  The two failures are not the same and are not reported the
# same: losing a generated half breaks the import, while losing the markup
# only leaves a package nobody can read or rebuild -- see *The markup ships*
# in navml/DESIGN.md.
#
# `for' over a command substitution, never `find | while read': the loop body
# would run in a subshell and its `exit 1' would not stop this script.  And
# stripping `_nml.py' finds the siblings only because the files in a component
# directory repeat its name -- see *A component is a directory* in
# navml/DESIGN.md.
for pair in $(find "$LIB/navml/widgets" "$LIB/navigator/widgets" -name '*_nml.py'); do
    component=${pair%_nml.py}
    [ -f "$component.pyi" ] || {
        echo "build.sh: $(basename "$component") has no stub -- check package-data" >&2
        exit 1
    }
    [ -f "$component.nml" ] || {
        echo "build.sh: $(basename "$component") ships without its markup -- check package-data" >&2
        exit 1
    }
done

# One noarch package is only honest while every dependency is pure Python.
if find "$LIB" -name '*.so' | grep -q .; then
    echo "build.sh: a compiled extension is in the tree -- 'arch: all' is now a lie," >&2
    echo "          and the package needs to be built per distro.  See nfpm.yaml." >&2
    exit 1
fi

# One component of every shape the loader has, because `import navml.widgets'
# alone imports no component at all -- the re-exports are lazy, so it would
# pass with every component directory missing.  Button is both halves, Field
# is markup alone, Spacer is Python alone, and Panel/DirEntry is the one
# module publishing two names.  This is also the only place the finder meets
# a real `pip install --target' tree rather than the checkout.
"$PYTHON" -c "import sys; sys.path.insert(0, '$LIB')
import navigator, navkit, pyte, pygments.lexers, watchdog.observers
import navigator.lib.config.associations  # reads its highlight.ini template, a package asset
from navml.widgets import Button, Field, Spacer
from navigator.widgets import DirEntry, Manager, Panel" \
    || { echo "build.sh: the staged tree does not import" >&2; exit 1; }

echo "build.sh: staged $(du -sh "$LIB" | cut -f1) in $LIB"

# --- the packages ----------------------------------------------------------
for format in deb rpm; do
    "$NFPM" package -f packaging/linux/nfpm.yaml -p "$format" -t "$OUT"
done

ls -l "$OUT"
