---
name: release-packaging
description: Building and releasing Navigator -- the navigator-fm distribution and navfm alias on PyPI, the single __version__, python -m build and twine, the .deb/.rpm built by packaging/linux/build.sh with nfpm, the apt/dnf repositories, GPG signing-subkey rules, .github/workflows/release.yml, native_version.py, `nav --version`, and the other channels (nav.pyz, AUR, COPR, the Gentoo overlay, OBS, nixpkgs). Use for anything about packaging, versions, PyPI, Linux packages or the release workflow.
---

# Packaging and releasing

Packaging is setuptools via
`pyproject.toml`: `./venv/bin/python -m build` (needs `pip install build`, and setuptools 77+ for the PEP 639
`license = "MIT"` expression the metadata uses).

**The packages are listed in `setup.py`, not `pyproject.toml`**: Help's pages are `docs/` at the top of the
repository and are installed as `navigator/docs/` (`package_dir`), a package `packages.find` cannot find. Its
package-data takes `**/*.md` and `**/*.ans` only (`navigator-help` skill, *Shipping*). Everything else is still
`pyproject.toml`'s. **Every data directory is listed as a package too** (`find_namespace_packages`, so
`navigator.docs.<language>`, `navigator.assets.keymaps` and `.unicode`, with no `__init__.py`): setuptools still
ships a directory it was not told of but warns *Package would be ignored* -- 128 times a build until 2026-12-21,
when Gentoo's QA notices showed them -- and a future release may stop, taking Help with it. The change left the
wheel's 8483 files identical; compare the file list (built through the sdist) after touching `setup.py`.

The **distribution** name is `navigator-fm`; the **import** names stay `navigator`, `navkit`, `navml` and the command
stays `nav`. Plain `navigator` and `nav` were taken on PyPI before this project existed. Installation folds only runs of
`-`, `_` and `.` into one separator, but *registration* is stricter -- PyPI refuses a new name that collides with an
existing one once those characters are deleted outright, so `navigator-fm` reserves `navigatorfm` against everybody,
this project included; see below. Versions are placeholders in the 0.0.x series until the first real release, which
keeps 0.1.0; PyPI never lets a version number be re-used, so a botched upload costs a version rather than being
replaceable.

**The version is written in exactly one place**, `navigator/__init__.py`'s `__version__`. `pyproject.toml` declares
`dynamic = ["version"]` and reads it through `[tool.setuptools.dynamic]`, which setuptools resolves by parsing the
syntax tree rather than importing the package -- so it must stay a plain string literal, and the build needs none of
the run-time dependencies to find it. `packaging/navfm/pyproject.toml` deliberately does *not* track it: the alias
depends on `navigator-fm` unpinned, so it is re-uploaded approximately never.

Verify a build with
`./venv/bin/python -m twine check dist/*` and by installing the wheel into a throwaway venv and running `nav
--list-themes` from *outside* the checkout -- that is what proves the `importlib.resources` asset lookup survives
installation, which a run from the repository root cannot.

`nav --version` prints the version, the directory the running copy was imported from, and the interpreter, in
`pip --version`'s format. The path is the point: Navigator can be installed as a system package, a pipx copy and a
checkout at once, and `~/.local/bin` precedes `/usr/bin` on most PATHs, so the copy that runs is often not the one
that was just installed. `version_banner()` prefers `importlib.metadata` over `__version__` because the two diverge
exactly when a checkout has been edited since it was installed.

`packaging/navfm/` holds the one near-miss name worth holding, as its own project with its own `pyproject.toml`,
`README.md` and a copy of the root `LICENSE` (setuptools will not follow `license-files` out of a project directory).
It is an **alias, not a build of this code**: `packages = []` makes it a metadata-only distribution whose sole
dependency is `navigator-fm`, unpinned, so `pip install navfm` resolves to the current real release and never has to be
re-uploaded alongside it. Adding a module to it would defeat the point.

```
./venv/bin/python -m build -o dist .
./venv/bin/python -m build -o dist packaging/navfm
./venv/bin/python -m twine check dist/*
```

`navigator-fm` has to reach PyPI before the alias is installable, so upload it first. The alias chain is verified by
`pip install --find-links dist navfm` into a throwaway venv: it must pull `navigator-fm`, `pyte`, `pygments`, `watchdog`, `markdown-it-py`, `docutils` and `boto3` in behind it and
leave a working `nav`.

`packaging/share/` holds what the desktop sees, installed by `build.sh` under `/usr/share` for every package format
that wants it: the desktop entry, AppStream metadata and icon, all under the application id
**`org.navigatorfm.Navigator`** (the reverse of the website's domain; AppStream ids are permanent, so do not rename
it), and the man page `man/nav.1`. The entry has `Terminal=true` and no `MimeType=inode/directory`, so it never
becomes the desktop's folder handler by being installed. The page is generated by `tools/manpage.py` from the two
argument parsers, defaults printed under a placeholder home as `~/...`, non-ASCII as `\[uXXXX]`; its `.TH` has no
version or date so it does not go stale every release. `tests/test_manpage.py` and `tests/test_desktop_files.py`
check them (`desktop-file-validate`, `appstreamcli validate`, `groff -ww`, each skipped when not installed). Not
there yet: Name/Comment translations, `<releases>` and `<screenshots>` (a PNG at a public address) in the metainfo.

**Build the wheel with `python -m build`, not `pip wheel .`**: the latter builds in-tree and takes whatever a
previous build left in `build/lib`, removed help pages included, which `stage.sh`'s count then rejects.

**`nav.pyz`** (`packaging/pyz/build.sh [OUT]`, default `build/pyz/`; needs shiv in `PYTHON` and a wheel in `dist/`)
is the same staged tree as one file for any Python 3.12+, attached to each GitHub release by `release.yml` (shiv pinned
there, 1.0.8, since `--reproducible` makes one wheel give one byte-identical file -- checked). It is a shiv archive,
not a plain zipapp: shiv unpacks it on first run into `~/.shiv/<file name>_<hash>/` (`$SHIV_ROOT`), about 110 MB,
because Navigator reads assets as files (`Path(str(files(...)))` in `scheme.py` and `keybindings.py`) and runs its
root helper from `_ROOT`. Verified 2026-12-18 rather than assumed:
- `sys.path[0]` is the archive, never the current directory: a decoy `pyte.py` there is ignored without `-P`;
- shiv puts its `site-packages` before the system's and the user's, so nothing installed elsewhere shadows a
  dependency;
- it sets no environment variable (`--extend-pythonpath` stays off), so the console's children see neither
  `PYTHONPATH` nor `SHIV_*` (checked on a pty with `env`, as the `.deb`'s launcher fix was);
- `restart_process` re-runs `orig_argv`, which is the archive again.

`packaging/pyz/preamble.py` (shiv runs it after unpacking, before Navigator is imported) refuses a Python older than
3.12 with a message naming the archive (its `archive` global; `sys.argv[0]` there is the preamble's own path), since
the shebang is `/usr/bin/env python3`. Old unpacked copies are **not** cleaned up automatically: deleting one under a
`nav` still running from it would break its later lazy imports; the Install page tells users to delete them.
`build.sh` smoke-tests the result from another directory with a private `SHIV_ROOT` (`--version` must name that
cache, `--list-themes` must list `default`).

**The AUR** (`packaging/aur/`): `PKGBUILD` is a *template* -- its `pkgver` is a placeholder and its `sha256sums` is
`SKIP`, because the tag's tarball does not exist until the release is tagged, and the version stays written in one
place. `packaging/aur/update.sh VERSION [TARBALL]` writes the published `PKGBUILD` and `.SRCINFO` into `build/aur/`
(downloading `vVERSION`'s GitHub tarball, checking its top directory is `navigator-VERSION`, refusing a `SKIP`;
`PKGREL=` for a packaging-only fix); `.SRCINFO` is made by sourcing the PKGBUILD, not by `makepkg --printsrcinfo`, so
it runs without pacman. The source is the **GitHub tarball, not the PyPI sdist**, which lacks `packaging/share/`.
Unlike the `.deb`, it vendors nothing: the dependencies are Arch's (`python-bidi` 0.6 and `python-arabic-reshaper`
from the AUR), which is why the python-bidi pin had to go first. `conflicts=('nav')`: the AUR's `nav`, a directory
jumper, installs `/usr/bin/nav` too. `check()` runs the installed wheel from outside the tree and the right-to-left
tests only (the suite takes minutes). Checked 2026-12-18 without pacman by running `build`, `check` and `package` from
the generated PKGBUILD on a tarball of the working tree, in a venv with python-bidi 0.6.12: all pass, and the tree
has the desktop files, man page and licence. Not done: pushing to the AUR (needs the maintainer's account and SSH
key; a release job could run `update.sh` and push `build/aur/` to `ssh://aur@aur.archlinux.org/navigator-fm.git`).
A real `makepkg` and `namcap` run in an Arch container is `packaging/aur/local-build.sh` (below, *packages.yml*). `tests/test_aur.py` checks the depends against pyproject's
(`ARCH_NAMES` maps them), the files `package()` installs, and `update.sh` on a tarball of its own.

**COPR** (`packaging/copr/`, `.copr/Makefile`): Fedora-native packages, unlike the nfpm `.rpm` -- nothing vendored,
the macros' `%pyproject_*` turning the wheel's metadata into `python3dist(...)` Requires. Fedora packages neither
python-bidi nor arabic-reshaper, and COPR builds offline, so **the same COPR project builds them**:
`python-bidi.spec` (0.4.2, pure Python; 0.5+'s Rust would need its crates vendored) and
`python-arabic-reshaper.spec` (3.1.0, hatchling); build those first. `pyproject.toml` takes **`pygments>=2.17`**
(decided 2026-12-18) because Fedora 44/45 ship 2.19/2.20: a lexer `highlight.ini` names that an older Pygments
lacks only leaves its files uncoloured; `requirements.txt` keeps 2.21 for development and the `.deb`. COPR's
**make_srpm** method runs `.copr/Makefile` -> `packaging/copr/srpm.sh SPEC OUTDIR` in a clone with the network:
navigator-fm's Version is read from `navigator/__init__.py`, Release is `1` on the `vVERSION` tag and
`0.YYYYMMDDHHMMSS.gitHASH` (the commit's UTC time; below it) on any other commit -- not a commit count, because **COPR clones 500 commits deep**: the first snapshot came out `0.500.git...` and every later one would have too, sorting by hash; in a shallow clone the tag is looked up with `git ls-remote origin`, since it may not have come along --, Source0 is `git archive HEAD`; the other two specs' sdists come
through spectool -- which COPR's make_srpm chroot lacks while having rpmbuild, so `srpm.sh` looks for each tool on its own and installs what is missing (the first real COPR build, 2026-12-21, died on `spectool: command not found`; the CI job installs no rpmdevtools so it meets the same chroot). `NAV_SRPM_PREPARE_ONLY=1` stops before rpmbuild (`tests/test_copr.py` uses it, and checks the two
specs' versions satisfy pyproject's requirements). `%check` validates the desktop entry and metainfo, runs the
installed copy from `/` and the right-to-left tests. **Unverified here** (no rpmbuild or mock on this machine):
the specs have been through rpmbuild only in `.github/workflows/packages.yml` (`packaging/copr/local-build.sh`,
below). The project is **`yogsagot/navigator-fm`** (made 2026-12-21: chroots fedora-44, fedora-45 and fedora-rawhide, x86_64
and aarch64; three SCM packages, clone URL the GitHub repository, method make_srpm, spec
`packaging/copr/<name>.spec`; python-bidi and arabic-reshaper built once, by hand). **Only releases reach it**: no
webhook, and `release.yml`'s `copr` job (needs only `verify`) runs `copr-cli buildscm --commit vVERSION` with
`--config` a file written from the **`COPR_CONFIG`** secret -- the whole block copr.fedorainfracloud.org/api/
shows, whose token **expires after 180 days** (renew it there, replace the secret). Without the secret the job
warns and passes; `vars.COPR_PROJECT` overrides the project. copr-cli waits, so a failed chroot fails the job.
The Install page's Fedora section has a COPR part; use it or the dnf repository, not both (same package name).

**Gentoo** (`packaging/gentoo/`, **Navigator's own overlay, not GURU**): `repo/` is an overlay -- `metadata/`,
`profiles/repo_name` (`navigator-fm`), `app-misc/navigator-fm/navigator-fm-9999.ebuild`, and the two dependencies
neither Gentoo nor GURU has (checked 2026-12-21): `dev-python/python-bidi` 0.4.2 (pure Python, `PYPI_NO_NORMALIZE`
since its sdist predates PEP 625; 0.6's Rust would mean listing every crate) and `dev-python/arabic-reshaper` 3.1.0
(hatchling, no tests in the sdist; `PYPI_VERIFY_REPO` the GitHub repository its PyPI attestation names, as pkgcheck asked -- so its Manifest also lists the `.provenance` file, and the CI job builds it with `verify-provenance`), their Manifests committed. The navigator-fm ebuild is **live and release in one
file** (`PV == 9999` takes git-r3, else the tag's GitHub tarball as `${P}.gh.tar.gz`, `KEYWORDS="~amd64"`):
`packaging/gentoo/update.sh VERSION [TARBALL]` writes the overlay into `build/gentoo/` with the file copied as
`navigator-fm-VERSION.ebuild` and its Manifest (size, BLAKE2B, SHA512 computed in Python -- no Portage); a
pre-release version is refused until it is mapped to Gentoo's spelling (`_alpha1`, `_pre5`). Optional extras and
programs are `optfeature` hints in `pkg_postinst` (Gentoo's way for what needs no rebuild), not USE flags; `xdg`
updates the desktop and icon caches (in EAPI 8 it exports only `pkg_*`, so after `distutils-r1` is safe).
`python_test` runs the right-to-left tests **from `${T}` with `-o pythonpath=`**, so they import the installed copy (else Portage's QA notice: *the directory navigator occludes package installed*, the source tree having no `docs/`), then the installed copy's `--version`/`--list-themes`. **`domenu`/`doicon` need `inherit desktop`**: the first CI run lacked it, and a missing helper is only a QA notice (*command not found*) -- the job passed without the desktop entry and icon -- so `local-build.sh` now looks for the four files and a test checks each helper's eclass is inherited. `metadata.xml` names the
maintainer as the PKGBUILD does. `tests/test_gentoo.py` checks RDEPEND against pyproject's floors
(`GENTOO_NAMES`), the extras as optfeatures, headers and `PYTHON_COMPAT`, installed files, Manifests,
`metadata.xml` and `update.sh`; the packages workflow's *gentoo* job runs `packaging/gentoo/local-build.sh` in
`gentoo/stage3` (emerge-webrsync, the checkout tar-packed since a stage3 has no git, put in DISTDIR under the
SRC_URI name, `FEATURES=test` for the three only, the rest `--getbinpkg`, Portage's namespace sandboxes off in the
container, pkgcheck's report printed -- after `/etc/portage/repos.conf/gentoo.conf` is copied from Portage's default, which a stage3 lacks and pkgcheck needs). **Not GURU, and never by these files**: GURU's rules bind it to the Gentoo Council's AI policy (2024-04-14: no content created with the assistance of AI tools may be contributed), and these ebuilds were written that way (found 2026-12-21, after the maintainer made a Gentoo wiki account; GURU access also needs merged Codeberg pull requests first, then a Bugzilla request). So `publish.sh VERSION [TARBALL]` runs `update.sh` and makes its tree the **whole content of the overlay's own repository** (`OVERLAY_URL`, default `git@github.com:yogsagot/navigator-overlay.git`, its root the overlay as `eselect repository add` and Portage's git sync need; `overlay-README.md` becomes its README), one commit `app-misc/navigator-fm: VERSION`, nothing when it already holds that; only the latest release's ebuild is kept beside 9999. `release.yml`'s `gentoo` job runs it with **`GENTOO_OVERLAY_KEY`**, the private half of a write deploy key on that repository alone; without the secret it warns and passes. A test pushes twice into a local bare repository.

**openSUSE Build Service** (`packaging/obs/`): Tumbleweed has all seven dependencies (checked 2026-12-21 through
src.opensuse.org's `pool/` git mirrors: pyte 0.8.2, Pygments 2.21, watchdog 6.0, markdown-it-py 4.3, python-bidi
0.6.11 shipping the whole `bidi/` directory, arabic-reshaper 3.0.0, PyYAML 6.0.4), so OBS builds navigator-fm alone,
nothing vendored. The spec is an application's, as openSUSE's ranger is: `%define pythons python3`, explicit
`python3-*` Requires (openSUSE generates none) and the same as BuildRequires for `%check`, which runs the installed
copy's `nav` and the right-to-left tests from `/` with `-o pythonpath=` (as the Gentoo ebuild does). **The OBS
package holds only `_service`**: `obs_scm` clones master, `extract`s the spec out of the checkout, versions it
`@PARENT_TAG@` without its `v`, and `tar`/`recompress`/`set_version` make `navigator-VERSION.tar.gz` and write
Version -- so the spec is edited here, never on OBS. `release.yml`'s `obs` job POSTs
`https://api.opensuse.org/trigger/runservice` with **`OBS_TOKEN`**, a *Run services* token made for that package
(it names the package itself); without the secret it warns and passes. The revision is master's head, which is the
tag minutes after it is pushed. The packages workflow's *obs* job runs `packaging/obs/local-build.sh` in
`opensuse/tumbleweed` (Version written by sed, Source0 by `git archive`, BuildRequires through `rpmspec -q
--buildrequires` into zypper, `rpmbuild -ba`, install, `nav` from `/`, rpmlint printed). **OBS fails a build on rpmlint's badness over 999**, which the first one did with 1884 `python-bytecode-inconsistent-mtime`: with no changelog OBS sets no `SOURCE_DATE_EPOCH`, rpm clamps the files' mtimes to the build's start after the `.pyc` files recorded later ones. The spec's own `%changelog`, in rpm's form, sets it -- not openSUSE's `.changes` file: OBS runs its own uploaded copy of `_service`, so a second `extract` there never arrived (the second build failed the same way), and plain rpmbuild in CI does not read `.changes` at all; and OBS's build script reads a date only from `.changes`, so the spec has `%define source_date_epoch_from_changelog 1` for rpm to set it (the third build still failed without; CI had passed only because `local-build.sh` exported the variable, which it no longer does), and then py_compile writes hash-checked `.pyc` files with no mtime at all; **add an entry to it for each release**. The same run's other findings: a shebang on a non-executable `navigator/__main__.py` (removed), `Requires: hicolor-icon-theme` (openSUSE calls it a branding package; BuildRequires only), `colour` in `%description` (en_US spelling). `local-build.sh` now fails on rpmlint as OBS does, so CI catches these. **openSUSE splits the standard library**: `python3-base` (all `python3-devel` pulls in) has no `sqlite3`, which is in `python3` -- so the spec Requires and BuildRequires `python3`; the first CI run died in `%check` on `import sqlite3`, which is what a user with only the base would have met. The `opensuse/tumbleweed` image has busybox stand-ins (`busybox-gawk`...) that conflict with what rpm-build needs, and zypper cancels rather than replace them non-interactively: `local-build.sh` installs with `--force-resolution` (OBS's own build roots have no busybox). `tests/test_obs.py`
checks Requires/BuildRequires against pyproject's floors (`OPENSUSE_NAMES`), extras as Recommends/Suggests, files,
and the service.

**Leap 16.0** (added 2026-12-23, OBS repository `16.0`, x86_64 and aarch64): Python 3.13, and every dependency but
python-bidi and arabic-reshaper (pyte 0.8.2, Pygments 2.19.1, watchdog 6.0.0, markdown-it-py 3.0.0, PyYAML 6.0.2;
Leap's `python313-*` packages provide the `python3-*` names the spec asks for, so it builds unchanged). The two
missing ones are **branches of openSUSE:Factory's** `python-python-bidi` (0.6.11, Rust, still shipping the
pure-Python `bidi.algorithm` navkit runs) and `python-arabic-reshaper` in `home:yogsagot` itself -- links that follow
Factory, Autocleanup disabled -- so one `zypper addrepo` brings all three. Until a branch first builds, OBS does not
know what it provides and navigator-fm shows *unresolvable*; it resolves on its own. A new Leap release is added on
the project's Repositories tab; check its package index for the seven first (`repodata/*primary.xml.zst` under
`download.opensuse.org/distribution/leap/VERSION/repo/oss/x86_64/`).

**AppImage** (`packaging/appimage/`): `build.sh ARCH` (x86_64 or aarch64, on a machine of that architecture)
unpacks python-appimage's CPython 3.12 manylinux2014 image, puts `packaging/stage.sh`'s checked tree in
`usr/lib/navigator-fm` as the `.deb` has it, pip-installs the three extras (compiled: an AppImage's user cannot add
them later) into the interpreter's own site-packages, removes pip, Tcl/Tk, tests and python-appimage's
`sitecustomize.py`, and packs with appimagetool 1.9.1 and the type-2 runtime 20251108 (static; it needs only a
`fusermount` on PATH, not libfuse2). All three downloads are pinned by SHA-256 and cached in `build/appimage-cache/`;
**python-appimage replaces a minor release's files in place** at each patch release, so a 404 there means pinning the
new file. The output is `Navigator-ARCH.AppImage` with no version, so `releases/latest/download/` names the newest,
plus a `.zsync` (zsyncmake comes inside appimagetool) for the embedded `gh-releases-zsync` update information. Three
things are load-bearing: **As root** runs the image file as root (`navigator-elevation`); **`bundle.adopt()`**, first
in `main()`, takes the runtime's `APPIMAGE`/`APPDIR`/`ARGV0`/`OWD` out of `os.environ` so no child sees them
(`restart_process` puts them back), and `AppRun` sets no variable itself, passing the tree's directory as an argument;
and **TLS**: the manylinux OpenSSL looks under `/opt/_internal`, which no host has, so `adopt()` makes
`SSLContext.load_default_certs` also load the host's bundle (else the image's `certs.pem`) rather than export
`SSL_CERT_FILE`, unless the user set one. Verified 2026-12-28 on x86_64: runs on FUSE and extracted, the console's
environment has none of the four, HTTPS fails without the hook and works with it, the helper answers `NAVROOT1`.
`release.yml`'s `appimage` job (a matrix on `ubuntu-24.04` and `ubuntu-24.04-arm`, after `packages`, which creates
the release) attaches both; `packages.yml` builds them on a packaging change. `tests/test_appimage.py` checks the pins,
the installed files and AppRun's two branches.

**Snap** (`build-aux/snap/snapcraft.yaml` -- snapcraft finds its file only at the root, `snap/` or
`build-aux/snap/` -- and the launcher `packaging/snap/nav`): **classic**, because strict confinement would give the
console the snap's shell, no sudo/pkexec, a sandboxed `/proc` and none of the host's programs. Its content is the
AppImage's tree, `packaging/appimage/build.sh ARCH --appdir-only $CRAFT_PART_INSTALL` (python-appimage's
interpreter runs on the host's glibc, so nothing is patched onto core24's loader and the linter's `classic` and
`library` checks are ignored), the part `source-type: git` so the working tree's `venv/` and `build/` are not copied
(a local `snapcraft pack` builds HEAD). The app is `navigator-fm` (`nav` needs a Store alias); the desktop file's
`Exec` is rewritten to it and `TryExec=nav` dropped. **As root needs nothing**: root reads `/snap/`, so the default
helper line works. `bundle.adopt()` takes `SNAP` and every `SNAP_*` out of the environment (other snaps and
Electron apps read `SNAP` as their own) and applies the same TLS hook; `--version` says `snap revision N`.
`packages.yml`'s `snap` job builds (snapcore/action-build), installs `--dangerous` and runs it on both
architectures; `release.yml`'s `snap` job uploads to **edge** with `SNAPCRAFT_STORE_CREDENTIALS` (warns and passes
without). The Store side is the maintainer's: register the name, the secret, then a classic-confinement request on
forum.snapcraft.io (store-requests) -- classic is granted by category, and a file manager is not a listed one.
`tests/test_snap.py` checks the YAML and the launcher.

**Homebrew** (`packaging/homebrew/`, the tap **github.com/yogsagot/homebrew-navigator**, `brew install
yogsagot/navigator/navigator-fm`): `navigator-fm.rb` is the template of the tap's `Formula/navigator-fm.rb`,
filled by `update.py VERSION` -- the tag's GitHub tarball (not the PyPI sdist, which leaves out
`packaging/share/`'s man page and desktop files), and a `resource` per dependency resolved by pip under
`packaging/constraints.txt` (so python-bidi stays 0.4.2, pure Python; 0.5+ is Rust and every install would build it)
with each one's PyPI sdist. `brew update-python-resources` is not used: it ignores the constraint and needs a Mac.
`virtualenv_install_with_resources` and `depends_on "python@3.13"`, plus `depends_on "sevenzip"` (the official `7zz`: macOS's p7zip takes every 7z password as wrong, `navigator-drives`); the extras are left out (compiled). The venv's
`nav` script has `libexec/bin` as `sys.path[0]`, so no `-P` launcher, and As root's helper is the venv's
interpreter, which root reads. `local-build.sh FORMULA` installs it through a throwaway local tap (Homebrew installs
only from taps), runs `brew test` and checks the venv carries Navigator. `release.yml`'s `homebrew` job (macos-15,
after `pypi`: the resolve reads PyPI) builds, tests and runs `publish.sh` with the deploy key `HOMEBREW_TAP_KEY`
(warns and passes without); `packages.yml`'s checks the commit from a `git archive` (`--tarball`, `--url file://`,
`--resolve-from .`) and uploads the formula as an artefact, which is what to try on a Mac by hand. Both jobs stay on
**arm64** (`macos-15`) even when GitHub has none to spare: Homebrew is Tier 3 on Intel, with no bottles, so
`macos-15-intel` compiles OpenSSL and Python and then cannot link them over the image's own `/usr/local/bin`. Not
`HOMEBREW_NO_INSTALL_FROM_API` either -- it clones homebrew/core, and every installed dependency gets "upgraded"
from source. A file URL carries no version, so `--url` also writes `version`.
`tests/test_homebrew.py` fills the template and publishes into a bare repository.

**macOS** itself (2026-12-28; CI's `macos` job, `continue-on-error` until green): `/proc` is read through
`navigator/lib/system/procfs.py`, whose `read_text` passes Linux's files through and on macOS synthesizes the same
text for the mount table (getfsstat), meminfo (sysctl, host_statistics64), cpuinfo, uptime and os-release, so every
parser and its test seam stays Linux's. Off Linux the local drive has no `xattr`/`fsflags` capabilities
(`drives.base.LINUX_ONLY`), File Manager Setup greys *F8 moves to Trash*, *ENTER mounts disc images* and *Pass other
files to desktop* (`fm_setup_page.LINUX_ONLY`), and the Linux-bound plugins say `platforms = ["linux"]`. The shell
hooks avoid bash 4's `mapfile` and GNU's `base64 -w0` (macOS's bash is 3.2, its base64 BSD's). Tests meet
three things Linux never shows: a pty holds about a kilobyte, so a test that stops reading its master hangs the
writer for ever (the first run sat six hours in `test_graphemes`; the job now has `faulthandler_timeout` and
time limits); APFS folds case by default, so `a` and `A` are one file; and with no `/run/user`, gpg-agent's
sockets go in `GNUPGHOME`, which under macOS's temporary directory is past a socket's 104 characters.

**nixpkgs** (`packaging/nix/`): `package.nix` is in the form `pkgs/by-name/na/navigator-fm/package.nix` takes, and
a template like the PKGBUILD -- `version` a placeholder, `hash = lib.fakeHash`. `packaging/nix/update.sh VERSION
[TARBALL]` writes the published copy into `build/nix/`, hashing the tag's tarball with **`nar_hash.py`**: the hash
`fetchFromGitHub` wants is SHA-256 over the *NAR* of the unpacked tree (top directory dropped; only names, contents,
the executable bit and symlinks count), not the tarball's checksum, and this computes it without Nix -- checked
2026-12-21 against nixpkgs' own hash for python-bidi's v0.6.11 tag, identical. `nix-build packaging/nix`
(`default.nix`) builds the checkout instead, by handing `package.nix` a `fetchFromGitHub` that returns the
git-tracked files. **It is not one `buildPythonApplication`**, and that is the point: that wrapper prefixes `PATH`
with the interpreter's and every dependency's `bin/` and sets `PYTHONNOUSERSITE`, which the console hands to the
user's shell (the PYTHONPATH leak again: `python3` typed in Ctrl+O would be the package's bare interpreter), and
its `sys.executable` is an interpreter without the dependencies -- the root helper is started as `sys.executable -I
-c _BOOT` and `rootservices` imports `navkit`, hence `bidi`, so As root on services would fail. So Navigator is a
`buildPythonPackage` library, put in `python3.buildEnv.override { permitUserSite = true; }` (an environment whose
interpreter finds its packages from `argv[0]` and sets no variable), and `bin/nav` is a two-line script `exec
ENV/bin/python3.N -sP -m navigator "$@"` -- `-P` load-bearing as in the `.deb`: without it a `navigator.py` in the
working directory wins over `-m navigator`. Dependencies are nixpkgs' (python-bidi 0.6.11 built from Rust source;
its `bidi/algorithm.py` comes along); the three extras are on by default behind `withSftp`/`withKeyring`/`withImages`,
since a Nix user cannot add them later; 7-Zip, ffprobe and unsquashfs are left to the user's `PATH` rather than
prefixed onto it. The library's check runs the right-to-left tests, the outer derivation's `installCheckPhase` runs
`nav --version`/`--list-themes` from `$TMPDIR`. **Unverified here** (no Nix on this machine): both files parse
(tree-sitter's Nix grammar), and the tests check what they can without Nix; nothing has been built.
`tests/test_nix.py` checks dependencies and extras against pyproject's (`NIX_NAMES`), the files installed and tests
run, the launcher line, NAR hashes, and `update.sh`. `.github/workflows/packages.yml` builds it (below). The nixpkgs copy differs from the template in two more ways, both `update.sh`'s: the first comment paragraph (about this repository) is dropped, and `maintainers = [ ]` becomes `with lib.maintainers; [ yogsagot ]` -- empty in the template so `default.nix` still evaluates against a nixpkgs without that entry. So a new release is `update.sh VERSION`, the file copied over `pkgs/by-name/na/navigator-fm/package.nix`, nothing edited by hand.

**`.github/workflows/packages.yml`** builds those three as their own build machines would, from the commit, on a
push to master touching `packaging/`, `.copr/`, `pyproject.toml`, `setup.py` or `requirements.txt`, and by hand
(minutes each, so not on every push). *copr*: in `fedora:latest`, `packaging/copr/local-build.sh` makes each source
RPM with `srpm.sh` (as make_srpm does) and rebuilds it with `rpmbuild`, looping on status 11 -- the
`*.buildreqs.nosrc.rpm` `%pyproject_buildrequires` leaves, given to `dnf builddep` (mock's loop) -- installs
python3-bidi and python3-arabic-reshaper before navigator-fm, then runs `nav` from `/`. *aur*: in
`archlinux:latest`, `packaging/aur/local-build.sh` (as root; makepkg runs as a `builder` user it creates, with
password-less sudo for `-s`) builds python-bidi and python-arabic-reshaper from the AUR (`--nocheck`), then the
PKGBUILD `update.sh` writes on a `git archive` of HEAD named as `source=` names the tag's tarball, so makepkg
downloads nothing and its checksum is that archive's; `check()` runs, `namcap` is printed, `nav` is run. Its
directory is under `/tmp` because `builder` must reach it; the container's checkout needs `safe.directory`.
*nix*: `cachix/install-nix-action` with `nixpkgs=channel:nixos-unstable` (what a nixpkgs PR builds against),
`nix-build packaging/nix`, then `nav` run and its environment's interpreter checked: `-I` imports `bidi.algorithm`
and `rootservices` (the root helper's case), and it leaves `PATH` and `PYTHONNOUSERSITE` as they were. First run
2026-12-21, all three green at once: Fedora 45 (Python 3.15), Arch (3.14) and nixos-unstable (3.14) each passed the
125 right-to-left tests and ran the installed `nav`. What it found: `asyncio.iscoroutinefunction` (deprecated, gone
in 3.16) in navkit's handler checks, since replaced by `inspect`'s; namcap's *hicolor-icon-theme not included*
(now a dependency in the PKGBUILD and the spec) and `pypdf` missing from the optional lists (Ctrl+L's PDF details;
now optdepends/Suggests). namcap's other warnings are optdepends it cannot read as such, and `python`/`python3` as
libraries -- leave them.

`packaging/linux/` builds the `.deb` and the `.rpm`, both from one `nfpm.yaml`:
`NFPM=/path/to/nfpm PYTHON=./venv/bin/python ./packaging/linux/build.sh` after a `python -m build`. Output lands in
`build/pkg/` (gitignored). Three things about it are load-bearing:

- **The tree is staged by `pip install --target`, not by copying directories**, so the files that reach the package
  are exactly the ones the wheel declares -- `navigator/styles/*.nss` included. That staging and its checks are
  **`packaging/stage.sh DIR WHEEL`**, shared with `nav.pyz` (below), which `build.sh` runs into
  `/usr/lib/navigator-fm`'s place; it asserts the stylesheet
  and every theme the checkout has (counted there, not a fixed number) are present, because losing them yields an
  application that starts and *then* fails to theme. The same for **Help**: every `docs/**/*.md` and `*.ans`
  the checkout has must be under `navigator/docs/` (setup.py's `package_dir`), and no SVG -- without the pages F1
  opens on *There is no help page*. Checked 2026-11-18: the wheel (built from the sdist), a `pip install
  --target` of it, and `pip install -e` (where `pages.root()` falls back to `docs/` beside the package) all serve
  every page and picture; the `.deb`/`.rpm` themselves were not built, nfpm not being installed there.
- **One `arch: all` / `noarch` package serves every interpreter from 3.12 up**, because every dependency is pure
  Python. A venv could not: it bakes its minor version into `lib/python3.N/site-packages` and into `pyvenv.cfg`, so it
  would need one build per distro. `build.sh` fails the build if a `.so` ever appears in the staged tree, since that
  is the moment the claim stops being true. One is removed first: wcwidth (pyte's) ships an *optional* C accelerator
  in a platform wheel since 0.9 and falls back to its own Python without it (`HAS_C_EXTENSION`). PyYAML's libyaml loader (`yaml/_yaml*.so`) goes the same way, `yaml` falling back to its
  pure-Python reader. python-bidi is held
  below 0.5 for the same reason (0.5+ is Rust, and its `__init__` imports the compiled half, so the `.so` cannot just
  be deleted) -- by `packaging/constraints.txt`, which `packaging/stage.sh` passes to pip as `--constraint`, not by
  `pyproject.toml`, which takes any release so distributions can use their own (`navkit-bidi`); it and arabic-reshaper are vendored like the rest, `six` with them,
  so distributions' `python3-bidi` (Ubuntu 24.04: 0.4.2) is never a dependency.
- **`/usr/bin/nav` runs `python3 -sP`, and the `-P` is not hygiene.** A file manager is launched inside arbitrary
  directories, and without it a directory that merely *contains* an `icons.py` or a `pyte.py` shadows the real module,
  so Navigator dies on startup in that one directory and nowhere else. This is verified, not assumed: dropping a
  decoy `pyte.py` into the working directory crashes `-s` and leaves `-sP` untouched.
- **The private directory reaches `sys.path` from inside the interpreter (`-c` + `runpy`), never through
  `PYTHONPATH`.** Until 2026-12-18 the launcher exported `PYTHONPATH=/usr/lib/navigator-fm`, and the console copies
  `os.environ` to its shell, so every `python3` run from Navigator's command line imported Navigator's bundled pyte,
  pygments and yaml first. `restart_process` re-executes `sys.orig_argv`, so a restart carries the `-c` code with it.
  `tests/test_packaging.py` fails on any `PYTHONPATH` or `export` in `nav.sh` and runs the launcher, pointed at the
  checkout, among a decoy `pyte.py`. Any future bundle (AppImage, Snap) must keep its own variables out of the
  environment the same way.

`packaging/linux/repo/` publishes the two repositories, and `.github/workflows/release.yml` drives the whole release
from a `v*` tag: tests, then PyPI, then the packages, then the site. The site's front is the website
(`tools/website/build.py`, the `navigator-website` skill: Help's pages, the landing page and Install, which replaced
the old one-page `packaging/linux/repo/index.html`), built in the same job and copied over everything but `deb/`,
`rpm/` and the keys. `gh-pages` also carries `plugins/`, the plugin index, which `.github/workflows/plugin-index.yml`
writes (`navigator-plugins` skill) and the release and site publishers keep, as they keep everything that is not
theirs. The index is signed with the same subkey, and Navigator checks it against `navigator/assets/plugin-index-key.asc`,
a copy of `packaging/linux/repo/navigator-fm-archive-keyring.asc`: **rotating the key means copying the new keyring there
too** (a test fails until it is). Four things there are not obvious:

- **The repository scripts add to a published site, they do not build one.** apt indexes by scanning the pool and
  `createrepo_c` by scanning the directory, so the previously released files have to be *present* or the new index
  silently forgets them and every pinned or older install breaks. The workflow checks out `gh-pages` first for that
  reason, and passes `EXPECT_AT_LEAST` -- the count read off the live site -- so the scripts refuse to publish an index
  smaller than reality. Comparing before with after inside one run cannot catch this: a run that started from an empty
  directory has nothing to lose, which is exactly the failing case.
- **`GPG_KEY_ID` must be the *signing subkey's* 16-hex-digit long key id**, and each half of that sentence was paid
  for. nfpm parses it as a 64-bit integer, so a 40-character fingerprint is `value out of range` -- and so is a
  17-character one, which is what `make-signing-key.sh` printed until it stopped slicing the id off the end of the
  fingerprint. Given the *primary's* id nfpm fails differently and far less helpfully, with `no valid signing keys`:
  CI holds an `--export-secret-subkeys` export, so the primary is a stub with no private key, and it is certify-only
  besides. `ghaction-import-gpg` has the same blind spot from the other side -- without its `fingerprint` input it
  presets the passphrase against the stub primary's keygrip and dies on gpg-agent error 67108891 (source 4,
  code 27, `NOT_FOUND`) before nfpm is ever reached. gpg itself is the relaxed one: `--local-user` takes a subkey id
  without complaint, which is why the repository scripts never noticed the question. `release.yml`'s
  published-key check therefore matches `GPG_KEY_ID` against **both** the `pub` and `sub` records of the committed
  keyring; matching `pub` alone rejected precisely the value that works.
- **The two ecosystems verify different things.** apt verifies the *index* (`InRelease`/`Release.gpg`) and takes
  per-package integrity from the SHA256 in `Packages` -- it does not check per-package signatures at all. dnf is the
  reverse: `gpgcheck=1` verifies a signature inside each `.rpm`, which nfpm has to write at *build* time, and
  `repo_gpgcheck=1` verifies `repomd.xml.asc`. Signing only one half of either leaves a repository that warns or
  refuses.
- **CI signs with a subkey, and that subkey is exported *without* a passphrase.** `make-signing-key.sh` exports
  `--export-secret-subkeys`, so the certifying primary never leaves the maintainer's machine and a leaked CI secret
  can be revoked without users having to trust a new key. The missing passphrase is not an oversight: **nfpm cannot
  decrypt a subkey whose primary is the `gnu-dummy` stub such an export leaves behind**, and fails with
  `signing key is encrypted` no matter what passphrase it is given -- measured against nfpm 2.47.0, which is the
  latest, with a key whose passphrase was known. The same file with no passphrase signs. The alternatives were
  handing CI the full secret key, which puts the certifying primary on a build runner and gives up the property
  above, or taking the `.rpm` signature away from nfpm and doing it with `rpmsign`. Dropping the passphrase costs
  least, because it never protected anything: it would have lived in the same GitHub secret store as the key it
  protects. `make-signing-key.sh` asserts the export is unprotected rather than trusting it, since the failure
  otherwise surfaces only in CI. There is consequently **no `GPG_PASSPHRASE` secret** -- do not reintroduce one.

The apt half is verified end to end without Docker: point the real `apt-get` at a private `Dir::State`/`Dir::Cache` and
a `file://` source, and it accepts the signed repository, lists both published versions and refuses the same repository
under a different key (exit 100, `NO_PUBKEY`). The rpm half has no such local check -- `createrepo_c` and `rpm` are not
installed here -- and is exercised only in CI.

`native_version.py` imports **`packaging`, the PyPI distribution** -- not `packaging/`, this repository's directory of
the same name -- so `build.sh` needs it installed and names it if it is missing. Every development venv carries it via
`build` and `pytest` and a bare CI runner does not, which is why the release workflow installs it explicitly and why
its absence first surfaced as a `ModuleNotFoundError` several jobs into a release.

`native_version.py` maps a PEP 440 version onto the Debian and RPM spelling, and `tests/test_packaging.py` checks the
result against `dpkg --compare-versions` rather than against a table -- what matters is the ordering, not the string.
A pre-release takes `~` so it sorts *below* its release; `.devN` takes **two**, because past a single tilde `a` < `d`
would put `~dev5` after `~a1` and invert PEP 440. That inversion is asserted in the tests so the reason cannot be
optimised away.

**Do not add a `packaging/navigatorfm/` back.** It was tried and PyPI answered `400 Bad Request`. PyPI "ultranormalises"
a proposed new name -- separators deleted rather than folded, and confusable characters such as `l`/`1`/`i` and `0`/`o`
run together -- and refuses it if the result matches an existing project. `navigator-fm` ultranormalises to
`navigatorfm`, so that spelling is already reserved against everyone and is unregisterable by us for the same reason.
The 400 carries no explanation (warehouse#17375), which is what makes this worth writing down. The same rule is why
`navfm` is a separate name and does have to be held deliberately.


## Assets must survive installation

Assets are found through `importlib.resources`, never relative to `__file__`. `navigator/styles/*.nss` and
`navigator/styles/themes/` (which has its own `__init__.py`) are declared as package data; **a new asset directory needs
a matching `[tool.setuptools.package-data]` entry** or it works from a checkout and vanishes on install. Component
markup and stubs ship through the one `"*" = ["*.nml", "*.pyi"]` key.
