#
# spec file for package navigator-fm
#
# Copyright (c) 2026 Juris Krumgolds
#
# Built on the openSUSE Build Service from this repository: the OBS package
# holds only packaging/obs/_service, which clones the repository, takes this
# file out of it, and sets Version from the latest release tag.  The CI's
# packages workflow builds the same file in a Tumbleweed container
# (packaging/obs/local-build.sh), with Version written there instead.
#
# The changelog is the %%changelog at the end, in rpm's form rather than in
# openSUSE's separate .changes file, which the service would have to extract
# too (_service).  rpm takes SOURCE_DATE_EPOCH from its latest entry (the
# define below; OBS itself reads a date only from a .changes file).  Without
# it rpm clamps every file's mtime to the build's start, after the .pyc files
# recorded later ones, and rpmlint fails the build on 1884
# python-bytecode-inconsistent-mtime errors; with it py_compile writes
# hash-checked .pyc files, which record no mtime.  An entry for each release.
#
# Every dependency is openSUSE's own (Tumbleweed has all seven, python-bidi
# 0.6 with the pure-Python bidi.algorithm navkit runs); nothing is vendored,
# unlike the nfpm-built .rpm.  An application, not a library: one Python, the
# distribution's python3, as openSUSE's ranger is packaged.
#

%define pythons python3
%define source_date_epoch_from_changelog 1
Name:           navigator-fm
Version:        0
Release:        0
Summary:        A recreation of the DOS Navigator two-panel file manager for terminals
License:        MIT
Group:          Productivity/File utilities
URL:            https://navigatorfm.org/
Source0:        navigator-%{version}.tar.gz
BuildRequires:  appstream-glib
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  hicolor-icon-theme
BuildRequires:  python-rpm-macros
# The whole interpreter, not python3-base alone: openSUSE puts sqlite3 (the
# history and bookmarks database) in python3, which python3-devel does not
# pull in.
BuildRequires:  python3
BuildRequires:  python3-devel >= 3.12
BuildRequires:  python3-pip
BuildRequires:  python3-pytest
BuildRequires:  python3-setuptools >= 77
BuildRequires:  python3-wheel
# The run-time dependencies, for %%check.
BuildRequires:  python3-PyYAML >= 6
BuildRequires:  python3-Pygments >= 2.17
BuildRequires:  python3-arabic-reshaper >= 3.0
BuildRequires:  python3-markdown-it-py >= 3.0
BuildRequires:  python3-pyte >= 0.8.2
BuildRequires:  python3-python-bidi >= 0.4.2
BuildRequires:  python3-watchdog >= 6
# sqlite3 (above).
Requires:       python3
Requires:       python3-PyYAML >= 6
Requires:       python3-Pygments >= 2.17
Requires:       python3-arabic-reshaper >= 3.0
Requires:       python3-markdown-it-py >= 3.0
Requires:       python3-pyte >= 0.8.2
Requires:       python3-python-bidi >= 0.4.2
Requires:       python3-watchdog >= 6
# SSH (SFTP) links and passwords in the desktop keyring.
Recommends:     python3-keyring
Recommends:     python3-paramiko
# Pictures other than PNG in the viewer; pages, title and author of PDFs in
# Ctrl+L; 7z and rar archives; audio and video details; SquashFS images and
# AppImages as archives.
Suggests:       python3-Pillow
Suggests:       python3-pypdf
Suggests:       7zip
Suggests:       /usr/bin/ffprobe
Suggests:       squashfs
BuildArch:      noarch

%description
Navigator recreates DOS Navigator, the orthodox file manager, for terminals:
two directory panels over an always-present console, the menu bar and the
function-key bar, overlapping windows, a viewer and an editor with syntax
highlighting, copy, move, link and erase with Undo, directories on SFTP
servers, inside archives and in the Trash, and DOS Navigator's own color
schemes.  Its interface and Help are translated into more than sixty
languages.

%prep
%autosetup -n navigator-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}
install -Dpm0644 packaging/share/applications/org.navigatorfm.Navigator.desktop \
    -t %{buildroot}%{_datadir}/applications/
install -Dpm0644 packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml \
    -t %{buildroot}%{_datadir}/metainfo/
install -Dpm0644 packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg \
    -t %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
install -Dpm0644 packaging/share/man/nav.1 -t %{buildroot}%{_mandir}/man1/

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.navigatorfm.Navigator.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/org.navigatorfm.Navigator.metainfo.xml
source=$PWD
# No .pyc written into the buildroot by the runs below: they would be
# packaged, against what %%install compiled.
export HOME=$source/check-home PYTHONPATH=%{buildroot}%{python3_sitelib} PYTHONDONTWRITEBYTECODE=1
mkdir -p "$HOME"
cd /
# The installed copy, from outside the source tree: what proves its assets
# (themes, Help) are found through importlib.resources -- and the script's
# shebang.
%{buildroot}%{_bindir}/nav --version | grep -F "from %{buildroot}"
%{buildroot}%{_bindir}/nav --list-themes | grep -qx default
# The whole suite takes many minutes; these cover what differs here from the
# nfpm-built .rpm: openSUSE's own libraries, python-bidi 0.6 among them.
# From / and without pyproject.toml's pythonpath ("."), so they import the
# copy installed, not the source tree's.
python3 -m pytest -o addopts= -o pythonpath= -p no:cacheprovider \
    "$source"/tests/test_bidi.py "$source"/tests/test_bidi_editor.py \
    "$source"/tests/test_graphemes.py "$source"/tests/test_diff_window.py

%files
%license LICENSE
%doc README.md
%{_bindir}/nav
%{python3_sitelib}/navigator
%{python3_sitelib}/navkit
%{python3_sitelib}/navml
%{python3_sitelib}/navigator_fm-%{version}.dist-info
%{_datadir}/applications/org.navigatorfm.Navigator.desktop
%{_datadir}/metainfo/org.navigatorfm.Navigator.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg
%{_mandir}/man1/nav.1%{?ext_man}

%changelog
* Mon Dec 28 2026 Juris Krumgolds <juris.krumgolds@gmail.com>
- Update to 0.0.6

* Tue Dec 22 2026 Juris Krumgolds <juris.krumgolds@gmail.com>
- Update to 0.0.5

* Mon Dec 21 2026 Juris Krumgolds <juris.krumgolds@gmail.com>
- Package navigator-fm for the openSUSE Build Service, built from the
  GitHub repository with openSUSE's own Python libraries
