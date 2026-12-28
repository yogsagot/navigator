# navigator-fm for Fedora, built in COPR from this repository.
#
# Version and Release are placeholders: packaging/copr/srpm.sh writes them
# (the version from navigator/__init__.py, so it stays written in one place;
# Release 1 on a release tag, 0.TIMESTAMP.gitHASH on any other commit, below it,
# the timestamp the commit's UTC time) and makes Source0 from the commit with
# `git archive'.
#
# Unlike the nfpm-built .rpm, nothing is vendored: the dependencies are
# Fedora's, plus python3-bidi and python3-arabic-reshaper, which Fedora does
# not package and this COPR project builds beside it (python-bidi.spec,
# python-arabic-reshaper.spec).  The Requires come from the wheel's metadata.

Name:           navigator-fm
Version:        0
Release:        0%{?dist}
Summary:        A recreation of the DOS Navigator two-panel file manager for terminals
License:        MIT
URL:            https://navigatorfm.org/
Source0:        navigator-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pytest
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib

# Owns the icon's directories.
Requires:       hicolor-icon-theme

# SSH (SFTP) links and passwords in the desktop keyring.
Recommends:     python3-paramiko
Recommends:     python3-keyring
# Pictures other than PNG in the viewer; 7z and rar archives; audio and video
# details; SquashFS images and AppImages as archives.
Suggests:       python3-pillow
# Pages, title and author of PDFs in Ctrl+L.
Suggests:       python3-pypdf
Suggests:       7zip
Suggests:       ffmpeg-free
Suggests:       squashfs-tools

%description
Navigator recreates DOS Navigator, the orthodox file manager, for terminals:
two directory panels over an always-present console, the menu bar and the
function-key bar, overlapping windows, a viewer and an editor with syntax
highlighting, copy, move, link and erase with Undo, directories on SFTP
servers, inside archives and in the Trash, and DOS Navigator's own colour
schemes.  Its interface and Help are translated into more than sixty
languages.

%prep
%autosetup -n navigator-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l navigator navkit navml
install -Dpm0644 packaging/share/applications/org.navigatorfm.Navigator.desktop \
    -t %{buildroot}%{_datadir}/applications/
install -Dpm0644 packaging/share/metainfo/org.navigatorfm.Navigator.metainfo.xml \
    -t %{buildroot}%{_metainfodir}/
install -Dpm0644 packaging/share/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg \
    -t %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
install -Dpm0644 packaging/share/man/nav.1 -t %{buildroot}%{_mandir}/man1/

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/org.navigatorfm.Navigator.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/org.navigatorfm.Navigator.metainfo.xml
%pyproject_check_import -t
# The installed copy, run from outside the source tree: what proves its
# assets are found through importlib.resources rather than beside the
# checkout.
(cd / && %{py3_test_envvars} %{python3} -m navigator --version | grep -F "%{buildroot}")
(cd / && %{py3_test_envvars} %{python3} -m navigator --list-themes | grep -qx default)
# The whole suite takes many minutes; these cover what differs here from the
# nfpm-built .rpm: Fedora's own libraries, python-bidi through this project.
%pytest -o addopts="" -p no:cacheprovider \
    tests/test_bidi.py tests/test_bidi_editor.py tests/test_graphemes.py tests/test_diff_window.py

%files -f %{pyproject_files}
%doc README.md
%{_bindir}/nav
%{_datadir}/applications/org.navigatorfm.Navigator.desktop
%{_metainfodir}/org.navigatorfm.Navigator.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/org.navigatorfm.Navigator.svg
%{_mandir}/man1/nav.1*

%changelog
* Mon Dec 28 2026 Juris Krumgolds <juris.krumgolds@gmail.com> - 0.0.6-1
- Update to 0.0.6

* Tue Dec 22 2026 Juris Krumgolds <juris.krumgolds@gmail.com> - 0.0.5-1
- Update to 0.0.5

* Fri Dec 18 2026 Juris Krumgolds <juris.krumgolds@gmail.com> - 0.0.4-1
- First COPR package
