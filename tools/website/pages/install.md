# Install

Navigator needs Python 3.12 or later, on Linux or another POSIX system.

## Debian, Ubuntu

Needs Ubuntu 24.04 or Debian 13 and later.

```sh
sudo install -m 0755 -d /usr/share/keyrings
sudo curl -fsSL -o /usr/share/keyrings/navigator-fm-archive-keyring.gpg \
    https://yogsagot.github.io/navigator/navigator-fm-archive-keyring.gpg

sudo tee /etc/apt/sources.list.d/navigator-fm.sources > /dev/null <<'EOF'
Types: deb
URIs: https://yogsagot.github.io/navigator/deb
Suites: stable
Components: main
Architectures: all amd64 arm64
Signed-By: /usr/share/keyrings/navigator-fm-archive-keyring.gpg
EOF

sudo apt update && sudo apt install navigator-fm
```

## Fedora, RHEL, Alma, Rocky

Needs Fedora 39 or RHEL 10 and later.

```sh
sudo rpm --import https://yogsagot.github.io/navigator/navigator-fm-archive-keyring.asc

sudo tee /etc/yum.repos.d/navigator-fm.repo > /dev/null <<'EOF'
[navigator-fm]
name=Navigator file manager
baseurl=https://yogsagot.github.io/navigator/rpm
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://yogsagot.github.io/navigator/navigator-fm-archive-keyring.asc
EOF

sudo dnf install navigator-fm
```

### Fedora's own libraries (COPR)

The repository above carries Navigator with its libraries inside. The COPR project builds it against Fedora's
own Python libraries instead, for Fedora 44, 45 and Rawhide on x86_64 and aarch64:

```sh
sudo dnf copr enable yogsagot/navigator-fm
sudo dnf install navigator-fm
```

Use one or the other, not both: both install a package named `navigator-fm`.

## openSUSE Tumbleweed

The openSUSE Build Service builds Navigator against openSUSE's own Python libraries:

```sh
sudo zypper addrepo https://download.opensuse.org/repositories/home:/yogsagot/openSUSE_Tumbleweed/home:yogsagot.repo
sudo zypper refresh
sudo zypper install navigator-fm
```

The first `refresh` asks you to trust the repository's key, which the Build Service made for the `home:yogsagot`
project.

## openSUSE Leap 16.0

The same, from Leap's repository, which also carries the two libraries Leap lacks, python-bidi and
arabic-reshaper, built from openSUSE Factory's packages:

```sh
sudo zypper addrepo https://download.opensuse.org/repositories/home:/yogsagot/16.0/home:yogsagot.repo
sudo zypper refresh
sudo zypper install navigator-fm
```

## Gentoo

Navigator's own overlay, `navigator-fm`, has its ebuild and the two libraries Gentoo lacks (python-bidi 0.4.2 and
arabic-reshaper):

```sh
sudo emerge --ask app-eselect/eselect-repository
sudo eselect repository add navigator-fm git https://github.com/yogsagot/navigator-overlay.git
sudo emaint sync --repo navigator-fm
echo '*/*::navigator-fm ~amd64' | sudo tee /etc/portage/package.accept_keywords/navigator-fm
sudo emerge --ask app-misc/navigator-fm
```

Until its first release ebuild, the overlay has only the live one, built from the master branch, which needs one
more line before `emerge`:

```sh
echo '=app-misc/navigator-fm-9999 **' | sudo tee -a /etc/portage/package.accept_keywords/navigator-fm
```

## Anywhere else

Navigator is on PyPI as `navigator-fm`. This route does not update itself, which is why the repositories above
exist.

```sh
pipx install navigator-fm
```

`uv tool install navigator-fm` does the same with uv.

Three optional extras add more: `navigator-fm[sftp]` (SSH connections), `navigator-fm[keyring]` (passwords in the
desktop keyring) and `navigator-fm[images]` (every kind of picture in the viewer).

### One file

`nav.pyz` is Navigator with everything it needs in one file, for any Python 3.12 or later, and nothing to install.
Download it from the [latest release](https://github.com/yogsagot/navigator/releases/latest):

```sh
curl -fLo ~/.local/bin/nav https://github.com/yogsagot/navigator/releases/latest/download/nav.pyz
chmod +x ~/.local/bin/nav
```

The first start unpacks it into `~/.shiv/` (or `$SHIV_ROOT`), about 110 MB, and later ones start from there. A newer
file unpacks beside the old one, so delete the older `nav_*` directories there (named after the file) after updating.
If the system's `python3` is older than 3.12, run it with a newer one: `python3.12 ~/.local/bin/nav`.

### AppImage

`Navigator-x86_64.AppImage` (and `Navigator-aarch64.AppImage` for 64-bit ARM) is Navigator with its own Python and
every extra, for any Linux from about 2014 onwards, with nothing to install:

```sh
curl -fLo ~/.local/bin/nav https://github.com/yogsagot/navigator/releases/latest/download/Navigator-x86_64.AppImage
chmod +x ~/.local/bin/nav
```

It mounts itself with FUSE's `fusermount` (or `fusermount3`), which nearly every desktop has; where it is missing,
start it as `nav --appimage-extract-and-run`. AppImageUpdate and Gear Lever can update it in place. *As root* works as
elsewhere: Navigator runs the AppImage file itself as root, so keep it somewhere only you can write to.

Navigator's own plugins -- FTP, SMB, S3 and rclone drives, containers, git, encryption, projects, the process list,
services and more -- are not in any of these packages. Install one with `nav plugin install ID` or from *Options >
Plugins > Catalogue*.

## Which copy am I running?

`nav --version` prints the directory it was imported from, not just the number. If Navigator is installed more than
one way, `~/.local/bin` comes before `/usr/bin` on most paths, so the copy that runs may not be the one you just
installed.

```text
$ nav --version
nav 0.1.0 from /usr/lib/navigator-fm/navigator (python 3.12.3)
```

Everything in the repositories is signed. If `apt update` stops complaining after you delete the keyring, something
is wrong; [tell us](https://github.com/yogsagot/navigator/issues).
