#!/bin/bash
# Install a navigator-fm formula from source, as a tap user would, and run its test.
#
#   packaging/homebrew/local-build.sh FORMULA
#
# Homebrew installs only from a tap, so the formula goes into a throwaway local
# one (local/navigator-check).  Then nav is run from elsewhere, as the test
# block does, and once more to see that the root helper's interpreter -- the
# venv's -- carries Navigator by itself.
set -euo pipefail

FORMULA=$(cd "$(dirname "${1:?local-build.sh: name the formula}")" && pwd)/$(basename "$1")
TAP=local/navigator-check

brew tap-new --no-git "$TAP" > /dev/null 2>&1 || true
TAP_DIR=$(brew --repository "$TAP")
mkdir -p "$TAP_DIR/Formula"
cp "$FORMULA" "$TAP_DIR/Formula/navigator-fm.rb"
trap 'brew untap --force "$TAP" > /dev/null 2>&1 || true' EXIT

# Not HOMEBREW_NO_INSTALL_FROM_API: it clones homebrew/core, whose formulae
# then disagree with what is installed and every dependency is "upgraded".
HOMEBREW_NO_AUTO_UPDATE=1 brew install --build-from-source "$TAP/navigator-fm"
brew test "$TAP/navigator-fm"

cd /tmp
nav=$(brew --prefix navigator-fm)/bin/nav
"$nav" --version
python=$(brew --prefix navigator-fm)/libexec/bin/python
"$python" -I -c 'import navigator, navkit, bidi.algorithm, arabic_reshaper, pyte, yaml
from navigator.lib.system import rootservices; print("the venv carries Navigator")'
brew uninstall --force navigator-fm
