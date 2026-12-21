# Build this checkout with package.nix, instead of the release tag it fetches:
#
#   nix-build packaging/nix
#   ./result/bin/nav
#
# The source is the git-tracked files as they stand in the working tree (so a
# local change is built without committing it; venv/ and build/ are left out).
# The store path keeps package.nix's version; `nav --version' says the
# checkout's own.
{
  pkgs ? import <nixpkgs> { },
}:

let
  root = ../..;
in
pkgs.callPackage ./package.nix {
  fetchFromGitHub =
    _:
    pkgs.lib.fileset.toSource {
      inherit root;
      fileset = pkgs.lib.fileset.gitTracked root;
    };
}
